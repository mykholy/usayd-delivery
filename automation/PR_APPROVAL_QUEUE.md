# Verified API PR state — 2026-12-01

Scope: API PRs #18–40; merged and open status distinguished; #32–37 remain open. No independent human approval claimed. Mobile PRs not re-reviewed by this workflow.

| PR | State | Merge commit / head |
|---|---|---|
| [#18](https://github.com/mykholy/usayd-api/pull/18) USYD-T0032: enforce signed storage path ownership | Merged | `a405d88ab368375fa5f19abab2c82bfd86e6866a` |
| [#19](https://github.com/mykholy/usayd-api/pull/19) USYD-T0028: atomic identity and independent token families | Merged | `09f47074391866cc6cbc0a6653af86ede574ac8a` |
| [#20](https://github.com/mykholy/usayd-api/pull/20) USYD-T0030: thin feature flag controller and fail-safe targeting | Merged | `d19760803a20c0eb53796c741e2ce22072651e95` |
| [#21](https://github.com/mykholy/usayd-api/pull/21) USYD-T0026: secure queue metrics and truthful readiness | Merged | `97004f69715bb69236b0edb68ec046a9b2411966` |
| [#22](https://github.com/mykholy/usayd-api/pull/22) USYD-T0023: thin health controller and isolated readiness probes | Merged | `d53c2998151007cfc1752716306375b6ad53152c` |
| [#23](https://github.com/mykholy/usayd-api/pull/23) USYD-T0031: outbox relay consistency and atomic acknowledgment | Merged | `6650a31e23c75e39dd53442c3f2f8d780bfb460d` |
| [#24](https://github.com/mykholy/usayd-api/pull/24) USYD-T0025: atomic database idempotency and replay-safe responses | Merged | `9fe063506b51c5377a07f2fa94f2c8c50cb9bd8c` |
| [#25](https://github.com/mykholy/usayd-api/pull/25) USYD-T0022: enforce domain and application dependency boundaries | Merged | `421634aceaaed846a7628bee5530fb4c42a0fcd9` |
| [#26](https://github.com/mykholy/usayd-api/pull/26) USYD-T0032: harden private storage download content and caching | Merged | `cc36798780f57777b2319b152719e030e77172dd` |
| [#27](https://github.com/mykholy/usayd-api/pull/27) USYD-T0033: fail-closed API CI and real Redis integration | Merged | `4c36578dd25f2925623b81403d3f2f03f70d9d18` |
| [#28](https://github.com/mykholy/usayd-api/pull/28) USYD-T0032: fail-closed upload safety boundary and retention record | Merged | `4b2dac06d8f04460c558818f1bc25ffd31edfffa` |
| [#29](https://github.com/mykholy/usayd-api/pull/29) USYD-T0032: resolve private S3 adapter and verify storage integration | Merged | `8c88d7108eb212e764c3909c809a3b1a5d78cbd7` |
| [#30](https://github.com/mykholy/usayd-api/pull/30) USYD-T0034: staging release readiness and reversible migration protocol | Merged | `4dc2c69bcb4bcf8eebe2f849c9d77350cbe414f7` |

PR #30 exact-head API CI 45883983912 SUCCESS (178 tests, 1689 assertions, 10 readiness fixtures, 13 contract fixtures, 16 routes); automated review 45883983873 SUCCESS; both CodeRabbit threads resolved. No actual AWS deployment claimed.

PR #31: [Supply-chain security](https://github.com/mykholy/usayd-api/pull/31) — merged `c4e2a5b45b318dd22a1597a6e5f376e8d9dd1232`; all three exact-head checks passed; 82 commits scanned, zero unignored findings, 117-component SBOM published. USYD-79 In Review pending activation/enforcement verification.

PR #38: [Versioned OpenAPI publication](https://github.com/mykholy/usayd-api/pull/38) — merged `a7f430be28fe9edad0f5b7eb8c51787ad0b7be8f`; all three exact-head checks passed. 178 PHPUnit/1689 assertions, 11 compatibility fixtures, 16 operations, SHA256 verified, candidate artifact 15152959071. USYD-80 In Review pending consumer validation and approved release artifact.

Dependabot activation verified: #32–37 open update proposals; all three checks green at observed heads. No major upgrades merged.

PR #39: [Operational bootstrap](https://github.com/mykholy/usayd-api/pull/39) — merged `607751653902f53d4f751047589a4bee73e0e2e6`; all three checks passed; 178 PHPUnit/1689 assertions, 4 operational fixtures, platform and Artisan inventory verified. Cross-team docs and named approvers pending.

PR #40: [Offline consumer contract artifact verification](https://github.com/mykholy/usayd-api/pull/40) — MERGED `faeb0df3f37e5be1733d2e124c74b0195c13ed86`, exact tested head `454d4ba86aa1e17ffaf59e765c3eac86f63188dc`; API CI 46276940500, supply chain 46276940495, independent review 46276940561 all SUCCESS. USYD-743 (USYD-T0704) In Progress, planned-s87. Partial artifact intake only, not SDK/mock-server or real consumer parity. Jira comment 10128 records partial delivery; ticket not closed.
