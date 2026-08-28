# Postgres Change Ledger (PC-)

Every divergence of `sb/REL_*_STABLE` from upstream PostgreSQL has an entry
here. Commits carry `Postgres-Change: PC-NNNN` trailers. Upstream-first: what
upstream will take goes upstream; we carry only what it won't, with the reason
recorded here.

**Upstream baseline (inception 2026-08-28):** PostgreSQL 16.12 / 17.8 / 18.2 (`REL_16_2`-style tags on `postgres/postgres`).
**Inherited series:** neondatabase/postgres `REL_16_STABLE_neon@59027122a97c`, `REL_17_STABLE_neon@56692dfb6802`, `REL_18_STABLE_neon@a616eefea763` — measured against the same upstream minor: PG 18 = 154 files, +7,578/−632 (core `src/backend`+`src/include`: 127 files, +4,493/−495); PG 17 = 146 files, +6,418/−818.

## Entry template

```markdown
## PC-NNNN: Title
*Category: hook | behavior | subsystem | build | test-only | temporary(expiry: YYYY-MM-DD)*
*Origin: inherited-from-neon(core_changes.md §N) | ours · Upstream status: upstreamable | submitted(<link>) | blocked(<why>) | never(<justification>)*
*Owner:*

**What**: files/areas touched.
**Why**: the problem this solves.
**Exit plan** (mandatory): how this divergence dies — upstreamed, obsoleted, or moved into an extension.
**Verification**: tests that catch regression.
```

## Inherited from Neon (`docs/core_changes.md` in neondatabase/neon @ 8f60b04)

Each group below is one PC- entry to be completed (rationale, exit plan, tests)
before the first Supabricks-authored patch lands. Numbering is stable; never reuse.

## PC-0001: Prefetching
*Origin: inherited-from-neon(core_changes.md §1) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0002: Add t_cid to heap WAL records
*Origin: inherited-from-neon(core_changes.md §2) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0003: Mark index builds that use buffer manager without logging explicitly
*Origin: inherited-from-neon(core_changes.md §3) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0004: Track last-written page LSN
*Origin: inherited-from-neon(core_changes.md §4) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0005: Allow startup without reading checkpoint record
*Origin: inherited-from-neon(core_changes.md §5) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0006: Disable sequence caching
*Origin: inherited-from-neon(core_changes.md §6) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0007: Make smgr interface available to extensions
*Origin: inherited-from-neon(core_changes.md §7) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0008: Added relpersistence argument to smgropen()
*Origin: inherited-from-neon(core_changes.md §8) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0009: Alternatives
*Origin: inherited-from-neon(core_changes.md §9) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0010: Use smgr and dbsize_hook for size calculations
*Origin: inherited-from-neon(core_changes.md §10) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0011: Don't replay change in XLogReadBufferForRedo that are not for the target page we're replaying
*Origin: inherited-from-neon(core_changes.md §11) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0012: Add predefined_sysidentifier flag to initdb
*Origin: inherited-from-neon(core_changes.md §12) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0013: pg_waldump flags to ignore errors
*Origin: inherited-from-neon(core_changes.md §13) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0014: Backpressure if pageserver doesn't ingest WAL fast enough
*Origin: inherited-from-neon(core_changes.md §14) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0015: SLRU on-demand download
*Origin: inherited-from-neon(core_changes.md §15) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0016: WAL-log an all-zeros page as one large hole
*Origin: inherited-from-neon(core_changes.md §16) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0017: Shut down walproposer after checkpointer
*Origin: inherited-from-neon(core_changes.md §17) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0018: EXPLAIN changes for prefetch and LFC
*Origin: inherited-from-neon(core_changes.md §18) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0019: On-demand download of extensions
*Origin: inherited-from-neon(core_changes.md §19) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0020: Publication superuser checks
*Origin: inherited-from-neon(core_changes.md §20) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0021: WAL log replication slots
*Origin: inherited-from-neon(core_changes.md §21) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0022: WAL-log replication snapshots
*Origin: inherited-from-neon(core_changes.md §22) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0023: WAL-log relmapper files
*Origin: inherited-from-neon(core_changes.md §23) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0024: XLogWaitForReplayOf()
*Origin: inherited-from-neon(core_changes.md §24) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0025: Disable ring buffer buffer manager strategies
*Origin: inherited-from-neon(core_changes.md §25) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0026: Disable marking page as dirty when hint bits are set.
*Origin: inherited-from-neon(core_changes.md §26) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

## PC-0027: Prewarming
*Origin: inherited-from-neon(core_changes.md §27) · Upstream status: TODO · Owner: TODO*

**What / Why / Exit plan / Verification**: TODO — copy from Neon's entry, keep its "How to get rid of this".

