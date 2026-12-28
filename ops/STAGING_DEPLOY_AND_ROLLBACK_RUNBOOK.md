# Usayd Academy — Staging Deploy & Rollback Runbook

**Updated:** `2026-12-27T16:34Z`  
**Verified live staging revisions:** `mykholy/usayd-api` `main` & staging @ `a863e26350b9cebe1d0ce8b0319ef90600c9208f` (`26` MySQL migrations Ran, OpenAPI `0.11.0`, `61` operations, scheduler registered), `mykholy/usayd-web` `main` & staging @ `a83bb5d4fe7d758adda92b07d85c77c6b2e92bf3` (first-party `/sanctum/csrf-cookie` + `/api/v1/[...path]` proxy & `LiveCatalogStrip` live; `verify-staging.mjs` `8/8` PASS).  
**Scope:** Staging operator guide (`usayd-api-staging.mavvix.com` and `usayd-web-staging.mavvix.com`). **No production authorization implied.** Never commit or paste credential values, tokens, private keys, or personal email addresses into this document or Jira.

> **URGENT SECURITY NOTICE:** Previously shared AWS IAM keys (`usayd-staging-s3`, `usayd-production-s3`) and LiveKit API key/secret must be **rotated immediately** before relying on them. Store replacements exclusively in Forge secret store; never place production AWS credentials on staging.

---

## 1. Laravel Forge Auto-Deploy Flow

As confirmed by the owner (`2026-12-07`), both staging sites use automatic deployment on push/merge to `main` (observed rollout window: **~2–5 minutes**):

1. Merge reviewed PR with green CI to `main` (`mykholy/usayd-api` or `mykholy/usayd-web`).
2. Record the exact merged `main` full commit SHA and UTC timestamp. Do **not** trigger a duplicate manual deploy while auto-deploy is running.
3. Wait ~2–5 minutes, then verify the **deployed revision identity** via the `X-Usayd-Revision` header on `/api/v1/health` (API) and `/` (Web) — an HTTP `200` alone can come from the previous release and does **not** prove the deployed SHA.
4. Run credential-free contract smoke (no tokens, no mutations, no cookies):
   - API health: `curl -si https://usayd-api-staging.mavvix.com/api/v1/health`
   - Web same-origin proxy: `curl -si https://usayd-web-staging.mavvix.com/sanctum/csrf-cookie` (`204`, `Cache-Control: no-store`, 2 `Set-Cookie` headers) and `curl -s https://usayd-web-staging.mavvix.com/api/v1/public/markets` (`200`, `EG` market)
   - Web routes: `node scripts/verify-staging.mjs --expected-sha <FULL_40_CHAR_MAIN_SHA>`
   - *(Note: if Cloudflare returns HTTP `403` to Python `urllib`, diagnose the Cloudflare edge event in the dashboard without bypassing WAF — see `USYD-77`.)*
5. Record expected SHA, observed SHA, UTC timestamp, exit status, and checkpoint counts in [`USYD-77`](https://mykholy.atlassian.net/browse/USYD-77) / [`USYD-814`](https://mykholy.atlassian.net/browse/USYD-814).

---

## 2. Required Staging Environment Variable **Names** (Values in Forge Secret Store Only)

> **Never** print, commit, or echo actual values. Set values strictly in Laravel Forge environment settings / secret manager.

| Variable Name | Site | Target Value / Rule (Non-Secret) | Purpose |
|---|---|---|---|
| `NEXT_PUBLIC_API_BASE_URL` | **Web (`3538212`)** | `https://usayd-web-staging.mavvix.com` *(rebuild Web after change)* | Directs browser requests through the live first-party proxy (`PR #44`) — set **before** switching `SESSION_DOMAIN=null`. |
| `USAYD_API_UPSTREAM_ORIGIN` | **Web (`3538212`)** | `https://usayd-api-staging.mavvix.com` | Fixed upstream origin read server-side by `/sanctum/csrf-cookie` & `/api/v1/[...path]`. |
| `SESSION_DOMAIN` | **API (`3538206`)** | **`null`** *(set **after** Web proxy & `NEXT_PUBLIC_API_BASE_URL` confirmed)* | Removes `.mavvix.com` cookie scope observed on `2026-12-27` so cookies are strictly **host-only**. |
| `SANCTUM_STATEFUL_DOMAINS` | **API (`3538206`)** | `usayd-web-staging.mavvix.com` | Restricts cookie-authenticated SPA requests to approved first-party host (`config/sanctum.php`). |
| `CORS_ALLOWED_ORIGINS` | **API (`3538206`)** | `https://usayd-web-staging.mavvix.com` | Blocks foreign-origin credentialed requests (`config/cors.php`). |
| `USAYD_RELEASE_REVISION` | **API (`3538206`)** | Exact deployed 40-char Git SHA (auto-derived if unset) | Exposes active `X-Usayd-Revision` header for `USYD-77` / `USYD-119`. |
| `AWS_PRIVATE_BUCKET` | **API (`3538206`)** | `usayd-academy` *(NOT `AWS_BUCKET`!)* | Exact variable read by `config/filesystems.php` line 63 for `s3_private` disk (`USYD-71`). |
| `AWS_PRIVATE_PREFIX` | **API (`3538206`)** | `staging/` *(already wired on line 64 as `'root'`)* | Isolates staging S3 objects from `production/` prefix (`USYD-71`); no double-prefixing with `OwnedStoragePath`. |
| `AWS_DEFAULT_REGION` | **API (`3538206`)** | `eu-central-1` | Region required by `VerifyStagingStorage`. |
| `PAYMENTS_SANDBOX_ENABLED` | **API (`3538206`)** | `false` *(default OFF; staging-only `true` after `USYD-812`)* | Keeps live charging OFF. |
| `PAYMENTS_WEBHOOK_SECRET` | **API (`3538206`)** | *(Secret — Forge only)* | Verifies HMAC-SHA256 signatures on sandbox payment webhooks. |
| `LIVEKIT_URL` | **API (`3538206`)** | `wss://usayd-academy-z4t3b5dc.livekit.cloud` | LiveKit Cloud endpoint (recording stays **OFF**; public use gated on `USYD-811`). |
| `LIVEKIT_API_KEY` | **API (`3538206`)** | *(Rotated Secret — Forge only)* | LiveKit server API key for short-lived join tokens (`USYD-811`). |
| `LIVEKIT_API_SECRET` | **API (`3538206`)** | *(Rotated Secret — Forge only)* | LiveKit server API secret for HS256 token signing (`USYD-811`). |

> Also preserve existing `APP_KEY` (never regenerate on an existing environment — signed links & encrypted sessions depend on it), `APP_ENV=staging`, `APP_DEBUG=false`, `DB_*`, `REDIS_*`, `QUEUE_CONNECTION=redis`, `CACHE_STORE=redis`, `SESSION_SECURE_COOKIE=true`, `SESSION_HTTP_ONLY=true`, `SESSION_SAME_SITE=lax`.

---

## 3. Copy-Paste Forge Operator Commands

### 3.1 Migrations (26 Verified + Pending `000030`/`000031` Status Confirmation)
Take a verified backup first (Section 4), then for future releases run:
```bash
php artisan migrate --force --isolated=1
php artisan migrate:status
```
- Verify migrations include `2026_12_28_000030_add_classroom_evaluation_and_session_events.php` and `2026_12_28_000031_add_active_slot_unique_index_to_bookings_table.php` (pending operator `migrate:status` confirmation on target environment).
- A nonzero exit (including migration lock contention) **stops** the release — resolve contention rather than bypassing `--isolated=1`.
- **Never** run `migrate:fresh`, `db:wipe`, or automatic destructive rollback against staging or production.

### 3.2 Pilot Catalogue Seed & Laravel Scheduler (OpenAPI `0.15.0` Live)
```bash
# Already executed idempotently on staging (EG market, 3 programs, 3 EGP plans):
php artisan usayd:seed-pilot-catalog

# Verify registered scheduled tasks (expects 3 tasks with withoutOverlapping + onOneServer):
php artisan schedule:list
#   */5 * * * *  usayd:send-lesson-reminders --minutes=60
#   * * * * *    usayd:outbox-worker --once --limit=100
#   0 0 * * *    sanctum:prune-expired --hours=24

# Add Forge Scheduled Job (every minute, site user: forge):
* * * * * cd /home/forge/usayd-api-staging.mavvix.com && php artisan schedule:run >> /dev/null 2>&1

# Run one dry/controlled trigger to confirm scheduler logs cleanly:
php artisan schedule:run
```

### 3.3 Storage Verification Probe (`USYD-71`)
```bash
# Listing-only check (already PASS on staging):
php artisan usayd:verify-staging-storage

# Full synthetic staging object write + read + SSE encryption check + cleanup (safe; never touches production/):
php artisan usayd:verify-staging-storage --object-roundtrip
```
> Expect: `PASS: synthetic staging object write, read, encryption and cleanup request.` Bucket-level public-access block, lifecycle/retention, and object-level cross-prefix IAM deny must be verified separately by the AWS bucket administrator.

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
Reload after changing code or env. Note: The sample template above defines program `usayd-staging-worker`, while the provisioned server program on `shobeklobek` is verified as `worker-1278621`:
```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl restart worker-1278621:*
# Or for template installations:
# sudo supervisorctl restart usayd-staging-worker:*
php artisan queue:restart
# Foreground startup/connectivity smoke check (note: an empty queue processes zero jobs; this is a connectivity check, NOT proof of supervised job processing):
php artisan queue:work redis --once --queue=default --sleep=1 --tries=1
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
- **Urgent credential rotation:** Rotate previously shared AWS IAM keys (`usayd-staging-s3`, `usayd-production-s3`) and LiveKit Cloud API key/secret; store replacements exclusively in Forge secret store.
- `USYD-77`: Add Forge scheduler cron (`* * * * * php artisan schedule:run`), verify Supervisor Redis queue worker, run live staging DB backup & isolated restore drill, diagnose Cloudflare Python `urllib` `403`.
- `USYD-814`: Set `NEXT_PUBLIC_API_BASE_URL=https://usayd-web-staging.mavvix.com` on Web (`3538212`, rebuild), **then** set `SESSION_DOMAIN=null` on API (`3538206`), and verify host-only cookies + login/logout in a real browser.
- `USYD-71`: Confirm `AWS_PRIVATE_BUCKET=usayd-academy` and `AWS_PRIVATE_PREFIX=staging/`, run `php artisan usayd:verify-staging-storage --object-roundtrip`, verify bucket public-access block, encryption, lifecycle/retention, and cross-prefix object-level IAM deny policies.
- `USYD-809..813` & `USYD-65`: Owner legal/academic/LiveKit/commercial/safeguarding/media approvals (see `ops/OWNER_DECISION_REGISTER_CONSOLIDATED.md`).

---

## 8. Verified Owner Forge Server Evidence (`2026-12-27` / `2026-12-28T00:46Z`)

- **Host / Runtime:** `shobeklobek` · PHP `8.4.29` · Laravel `13.49.0` · API SHA `a863e26350b9cebe1d0ce8b0319ef90600c9208f` · Web SHA `a83bb5d4fe7d758adda92b07d85c77c6b2e92bf3` · `26/26` migrations Ran · MySQL + Redis connected.
- **Scheduler:** `php artisan schedule:list` confirms 3 tasks (`usayd:send-lesson-reminders --minutes=60` every 5 min, `usayd:outbox-worker --once=1 --limit=100` every min, `sanctum:prune-expired --hours=24` daily). Outbox execution observed `2026-12-27T18:58:02Z` (`847.19 ms`). *Remaining:* confirm persistent Forge-managed cron (no duplicate user crontab).
- **Redis & Supervisor (`2026-12-27T19:01:44Z`, shared server):** Redis `7.4.2` active (`PING: PONG`, uptime `97688s`, `16.58 MB`, no `maxmemory`, `noeviction`). Supervisor `worker-1278621` `RUNNING` (PID `190312`, `--queue=default --sleep=3 --tries=3 --timeout=90`, `0` failed jobs). *Safety rule:* Never flush/restart shared Redis or unrelated workers.
- **S3 Roundtrip (`USYD-71`):** `php artisan usayd:verify-staging-storage --object-roundtrip` → **PASS** (staging listing permitted, production/root denied, synthetic object write/read/encryption/cleanup PASS; no production objects accessed). *Remaining:* object-level cross-prefix deny, bucket public-access block, lifecycle/retention, key rotation.
- **Host-Only Cookies (`USYD-814`):** Live response `2026-12-28T00:43:37Z` on `/sanctum/csrf-cookie` → `HTTP/2 204`, `Cache-Control: no-store`; `XSRF-TOKEN` (`Secure`, `SameSite=Lax`, `Path=/`, **no `Domain`**) and `usayd_staging_session` (`Secure`, `HttpOnly`, `SameSite=Lax`, `Path=/`, **no `Domain`**). Real Chromium browser auth E2E **PASS** (`register 201`, `me 200`, reload `200`, cross-role admin `403/403`, CSRF-rotated relogin `200` → `logout 200` → `me 401`, `0` 5xx).

