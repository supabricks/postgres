# supabricks/postgres

PostgreSQL, carrying the patch series that Supabricks computes need. Forked from
[postgres/postgres](https://github.com/postgres/postgres); the initial series is
inherited from [neondatabase/postgres](https://github.com/neondatabase/postgres).

| Branch | What it is | Commit here? |
|---|---|---|
| `REL_16/17/18_STABLE` | upstream PostgreSQL stable branches (read-only mirror) | no |
| `REL_16/17/18_STABLE_neon` | frozen imports of Neon's branches, tagged `neon-baseline/*` (for diffing) | no |
| `sb/REL_16/17/18_STABLE` | **ours**: the Neon tip plus Supabricks commits; upstream minors merged in as they ship | yes |
| `main` | this README and the patch ledger only | docs |

Baselines at inception (2026-08-28):

| Major | Neon tip | PostgreSQL minor on the Neon branch | Upstream stable today |
|---|---|---|---|
| 16 | `59027122a97c` | 16.12 | see `REL_16_STABLE` |
| 17 | `56692dfb6802` | 17.8 | 17.11 |
| 18 | `a616eefea763` | 18.2 | 18.6 |

Every carried patch is recorded in [docs/postgres-changes.md](docs/postgres-changes.md)
(the PC- ledger). The neon repo's `vendor/postgres-v*` submodules point at tags
cut from the `sb/*` branches.

License: the PostgreSQL License (see COPYRIGHT on any source branch).
