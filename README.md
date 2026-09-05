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

## PG17 source changes and CI

`main` is a documentation branch, not a PostgreSQL build branch. Open PG17
source changes against `sb/REL_17_STABLE`; keep frozen Neon imports and upstream
mirror branches unchanged. Native engine compatibility is tested separately in
`supabricks/neon`, using the exact gitlink selected by `supabricks/platform`.

Each new carried commit uses a `Postgres-Change: PC-NNNN` trailer identifying a
complete ledger entry. Multiple entries use separate trailer lines. Preserve
trailers when squashing commits. The inherited baseline is grandfathered as an
explicit immutable source pin; it is not relabeled as Supabricks-authored work.

The PG17 workflow reads `.github/postgres-ledger.json` from the source branch.
That file pins the docs commit and ledger checksum, inherited Neon baseline,
and official PostgreSQL release tag/commit. CI checks the official upstream
identity and audits new non-merge commits after excluding those two inherited
histories. Merge resolutions still require review; this metadata audit is not
a substitute for inspecting the source diff or running compatibility tests.
When merging a new upstream minor, advance the official upstream pin too,
preserving upstream commits rather than adding Supabricks trailers to them.

Update the ledger first, then pin its reviewed commit from the source PR.
The completed rationale inventory distinguishes actual integration groups from
the alternatives/proposals in the original notes. Its verification cases are
requirements, not blanket claims of test coverage. New behavioral work must
add focused evidence for the affected groups before landing.
