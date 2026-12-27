# Usayd Academy — Staging Deploy & Rollback Runbook

**Updated:** `2026-12-27`  
**Verified repository baseline:** `mykholy/usayd-api` `main` @ `7e2d5f1` (`22` reversible MySQL migrations, OpenAPI `0.5.0`), `mykholy/usayd-web` `main` @ `5d0fced`.  
**Scope:** Staging operator guide (`usayd-api-staging.mavvix.com` and `usayd-web-staging.mavvix.com`). **No production authorization implied.** Never commit or paste credential values, tokens, private keys, or personal email addresses into this document or Jira.

---

## 1. Laravel Forge Auto-Deploy Flow

As confirmed by the owner (`2026-12-07`), both staging sites use automatic deployment on push/merge to `main` (typical build & rollout window: **~5 minutes**):

1. Merge reviewed PR with green CI to `main` (`mykholy/usayd-api` or `mykholy/usayd-web`).
2. Record the exact merged `main` full commit SHA and UTC timestamp. Do **not** trigger a duplicate manual deploy while auto-deploy is running.
3. Wait ~5 minutes, then verify the **deployed revision identity** (`USAYD_RELEASE_REVISION` / Forge deployment log — an HTTP `200` alone can come from the previous release and does **not** prove the deployed SHA).
4. Run credential-free contract smoke (no tokens, no mutations, no cookies):
   - API: `python3 scripts/verify_staging_contract_readonly.py https://usayd-api-staging.mavvix.com`
   - Health: `python3 scripts/verify_release_health.py https://usayd-api-staging.mavvix.com`
   - Web: `node scripts/verify-staging.mjs --expected-sha <FULL_40_CHAR_MAIN_SHA>`
   - *(Note: if Cloudflare returns HTTP `403` to `urllib`, diagnose the Cloudflare edge event in the dashboard without bypassing WAF — see `USYD-77`.)*
5. Record expected SHA, observed SHA, UTC timestamp, exit status, and checkpoint counts in [`USYD-77`](https://mykholy.atlassian.net/browse/USYD-77) / [`USYD-814`](https://mykholy.atlassian.net/browse/USYD-814).

---

## 2. Required Staging Environment Variable **Names** (Values in Forge Secret Store Only)

> **Never** print, commit, or echo actual values. Set values strictly in Laravel Forge environment settings / secret manager.

| Variable Name | Target Value / Rule (Non-Secret) | Purpose |
|---|---|---|
| `SESSION_DOMAIN` | **`null`** | **Critical fix:** removes broad `.mavvix.com` cookie scope observed on `2026-12-24` so cookies are strictly **host-only**. |
| `SANCTUM_STATEFUL_DOMAINS` | Exact staging Web host only (no wildcard) | Restricts cookie-authenticated SPA requests to approved first-party host. |
| `CORS_ALLOWED_ORIGINS` | Exact HTTPS staging Web origin only | Blocks foreign-origin credentialed requests. |
| `USAYD_RELEASE_REVISION` | Exact deployed 40-char Git SHA | Exposes active revision identity for `USYD-77` / `USYD-119` deploy verification. |
| `AWS_PRIVATE_PREFIX` | `staging/` | Isolates staging S3 objects from `production/` prefix (`USYD-71`). |
| `PAYMENTS_SANDBOX_ENABLED` | `true` *(staging sandbox only, after `USYD-812` approval)* | Keeps live charging OFF; current `main` @ `7e2d5f1` returns `checkout_enabled: false`. |
| `PAYMENTS_WEBHOOK_SECRET` | *(Secret — Forge only)* | Verifies HMAC signatures on sandbox payment webhooks once wired. |
| `LIVEKIT_URL` | *(Config — approved vendor region, `USYD-811`)* | LiveKit endpoint URL (keep classroom video disabled until DPA/PoC sign-off). |
| `LIVEKIT_API_KEY` | *(Secret — Forge only)* | LiveKit server API key for short-lived join tokens (`USYD-811`). |
| `LIVEKIT_API_SECRET` | *(Secret — Forge only)* | LiveKit server API secret for token signing (`USYD-811`). |

> Also preserve existing `APP_KEY` (never regenerate on an existing environment — signed links & encrypted sessions depend on it), `APP_ENV=staging`, `APP_DEBUG=false`, `DB_*`, `REDIS_*`, `QUEUE_CONNECTION=redis`, `CACHE_STORE=redis`, `SESSION_SECURE_COOKIE=true`.

---

## 3. Copy-Paste Forge Operator Commands

### 3.1 Migrations (Single Authorized Operator Step)
Take a verified backup first (Section 4), then run:
```bash
php artisan migrate --force --isolated=1
php artisan migrate:status
```
- A nonzero exit (including migration lock contention) **stops** the release — resolve contention rather than bypassing `--isolated=1`.
- **Never** run `migrate:fresh`, `db:wipe`, or automatic destructive rollback against staging or production.

### 3.2 Pilot Catalogue Seed & Lesson Reminder Scheduler
```bash
# Pilot catalog seeder (availability gate: confirm command is merged on main before running)
php artisan usayd:seed-pilot-catalog

# Lesson reminders scheduler entry (Forge Scheduler cron — every 5 minutes, confirm merged on main)
* * * * * cd /home/forge/usayd-api-staging.mavvix.com && php artisan schedule:run >> /dev/null 2>&1
# Target artisan command inside app/Console/Kernel or routes/console.php:
#   php artisan usayd:send-lesson-reminders
```
> **Honesty note (`main` @ `7e2d5f1`):** As of `2026-12-27`, `usayd-api/app/Console/Commands/` contains `ConcurrencyWorkerCommand`, `OutboxReplayCommand`, `OutboxWorkerCommand`, `QueueDeadLetterReviewCommand`, `TokenRefreshWorkerCommand`, and `VerifyStagingStorage`. `usayd:seed-pilot-catalog` and `usayd:send-lesson-reminders` are **target commands** pending merge; verify `php artisan list usayd` before adding the cron entry.

### 3.3 Storage Verification Probe (`USYD-71`)
```bash
php artisan usayd:verify-staging-storage
```

### 3.4 Queue Worker Supervisor Config (`redis`)
Save as `/etc/supervisor/conf.d/usayd-staging-worker.conf` on the Forge server (replace `<SITE_PATH>`):
```ini
[program:usayd-staging-worker]
process_name=%(program_name)s_%(process_num)02d
command=php <SITE_PATH>/artisan queue:work redis --sleep=3 --tries=3 --max-time=3600 --backoff=5,30,60
autostart=true
autorestart=true
stopasgroup=true
killasgroup=true
user=forge
numprocs=2
redirect_stderr=true
stdout_logfile=<SITE_PATH>/storage/logs/worker.log
stopwaitsecs=60
```
Reload after changing code or env:
```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl restart usayd-staging-worker:*
php artisan queue:restart
```

---

## 4. Backup & Isolated Restore Commands (`mysqldump`)

### Create Encrypted-Ready Logical Backup
```bash
set -euo pipefail
BACKUP_DIR="${BACKUP_DIR:-$HOME/usayd-backups}"; mkdir -p "${BACKUP_DIR}"; chmod 700 "${BACKUP_DIR}"
BACKUP_FILE="${BACKUP_DIR}/usayd_staging_$(date -u +%Y%m%dT%H%M%SZ).sql"
if ! mysqldump --single-transaction --routines --triggers --set-gtid-purged=OFF \
  --databases "${DB_DATABASE}" > "${BACKUP_FILE}"; then
  rm -f "${BACKUP_FILE}"; echo "mysqldump failed; no backup produced" >&2; exit 1
fi
[ -s "${BACKUP_FILE}" ] || { echo "empty backup" >&2; exit 1; }
sha256sum "${BACKUP_FILE}"
```
Copy the backup to approved encrypted private backup storage with configured retention. Keep the local copy until the restore verification below succeeds, then delete it.

### Verify Restore into a Separate Disposable Database (Never Overwrite Live DB)
```bash
set -euo pipefail
RESTORE_DB="${DB_DATABASE}_restore_verify"
mysql -e "DROP DATABASE IF EXISTS \`${RESTORE_DB}\`; CREATE DATABASE \`${RESTORE_DB}\` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
# Only rewrite the DB identifiers emitted by mysqldump (CREATE DATABASE / USE lines), never row data.
sed -E "s/^(CREATE DATABASE .*\`)${DB_DATABASE}(\`)/\1${RESTORE_DB}\2/; s/^USE \`${DB_DATABASE}\`;/USE \`${RESTORE_DB}\`;/" "${BACKUP_FILE}" | mysql
for DB in "${DB_DATABASE}" "${RESTORE_DB}"; do
  echo "== ${DB}"
  mysql -N -e "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='${DB}'; SELECT COUNT(*) FROM information_schema.triggers WHERE trigger_schema='${DB}';"
done
# Compare per-table row counts above (operator must confirm they match) BEFORE cleanup.
read -r -p "Counts match? Type yes to drop restore DB and delete local backup: " OK
if [ "${OK}" = "yes" ]; then
  mysql -e "DROP DATABASE IF EXISTS \`${RESTORE_DB}\`;"
  rm -f "${BACKUP_FILE}"
fi
```

---

## 5. Safe Application Rollback Protocol

1. **Freeze traffic / stop rollout** if health, contract smoke, error rates, or queue metrics fail.
2. **Revert application artifact/code first** to the prior known-good SHA in Forge (e.g., revert merge commit or deploy previous release tag), **not** the database.
3. **Restart workers & clear stale config/route caches** against the compatible schema:
   ```bash
   php artisan config:clear && php artisan route:clear && php artisan config:cache
   php artisan queue:restart
   sudo supervisorctl restart usayd-staging-worker:*
   ```
4. **Re-run read-only smoke checks** (`verify_release_health.py` and `verify_staging_contract_readonly.py`).
5. **Prefer forward-fix** when the new schema uses expand/backfill/contract (backwards-compatible additive migrations).
6. **NEVER run destructive reverse migrations (`migrate:rollback` / `migrate:reset` / `migrate:fresh`)** on shared staging or production without:
   - Verified pre-change backup + isolated restore proof,
   - Confirmed data-preserving `down()` behavior, and
   - Explicit written owner/incident-command approval.

---

## 6. Backup & Restore Rehearsal Evidence (Phase H — **LOCAL DISPOSABLE MYSQL REHEARSAL**)

> **Important scope disclaimer:** The table below documents a **local disposable MySQL rehearsal** executed on this VM against `usayd_api_testing` → `usayd_api_restore_verify`. It is **NOT** live staging or production backup/PITR proof. Live staging backup/restore proof remains required under **`USYD-77`**.

| Metric | Recorded Value |
|---|---|
| Rehearsal environment | Local disposable MySQL `8.0.46` (`127.0.0.1:3306`, `usayd_api_testing` → `usayd_api_restore_verify`) |
| Start UTC | `2026-12-27T12:53:26Z` |
| End UTC | `2026-12-27T12:53:36Z` |
| Dump elapsed / Total elapsed | `2.191s` / `10.154s` |
| Dump file size | `37,937` bytes |
| Dump SHA256 | `faa7d6c9a17aaf227f80a9c363494eec8e6ddb9e63aba04a4b5942b2b06c3963` |
| Table count (source → restored) | **`24` → `24`** (`100%` match) |
| Trigger count (source → restored) | **`2` → `2`** (`audit_events_prevent_delete`, `audit_events_prevent_update` — `100%` match) |
| Routine count (source → restored) | **`0` → `0`** (`100%` match) |
| Row count (source → restored) | **`22` → `22`** (`migrations`: `22`; all other `23` tables: `0` — `100%` match) |
| Cleanup verified | Disposable DB `usayd_api_restore_verify` **dropped**; `/tmp/usayd_local_backup.sql` **deleted** |

---

## 7. Remaining Staging / Production Gates (Cannot Be Closed by This Runbook)
- `USYD-77`: Live staging deployed SHA verification, Cloudflare `urllib` `403` edge-event diagnosis, real staging DB/S3 restore drill.
- `USYD-814`: Operator-applied `SESSION_DOMAIN=null` + first-party ingress routing + live HTTPS host-only cookie browser verification.
- `USYD-71`: AWS S3 cross-prefix deny IAM policy, bucket public-access block, `RealS3IntegrationTest` CI bucket, DPO/retention sign-off.
- `USYD-809..813` & `USYD-65`: Owner legal/academic/LiveKit/commercial/safeguarding/media approvals.
