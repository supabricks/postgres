# Postgres Change Ledger (PC-)

Every divergence of `sb/REL_*_STABLE` from upstream PostgreSQL has an entry
here. Commits carry `Postgres-Change: PC-NNNN` trailers. Upstream-first: what
upstream will take goes upstream; we carry only what it won't, with the reason
recorded here.

**Upstream baseline (inception 2026-08-28):** PostgreSQL 16.12 / 17.8 / 18.2 (`REL_16_12`-style tags on `postgres/postgres`).
**Inherited series:** neondatabase/postgres `REL_16_STABLE_neon@59027122a97c`, `REL_17_STABLE_neon@56692dfb6802`, `REL_18_STABLE_neon@a616eefea763` — measured against the same upstream minor: PG 18 = 154 files, +7,578/−632 (core `src/backend`+`src/include`: 127 files, +4,493/−495); PG 17 = 146 files, +6,418/−818.

## Entry template

```markdown
## PC-NNNN: Title
*Category: hook | behavior | subsystem | build | test-only | reference | temporary(expiry: YYYY-MM-DD)*
*Origin: inherited-from-neon(core_changes.md §N) | ours · Upstream status: upstreamable | submitted(<link>) | blocked(<why>) | never(<justification>)*
*Owner:*

**What**: files/areas touched.
**Why**: the problem this solves.
**Exit plan** (mandatory): how this divergence dies — upstreamed, obsoleted, or moved into an extension.
**Verification**: tests that catch regression.
```

## Inherited inventory and verification boundary

The stable PC-0001–0027 identifiers came from headings in
[Neon’s source notes](https://github.com/supabricks/neon/blob/d348114f6afc35bbe10e044003128674a6b2b79b/docs/core_changes.md).
Those headings include a design alternative and three explicitly uncommitted
proposals. They are marked `reference`, not presented as carried core patches.
This is a rationale inventory, not a claim that every heading applies unchanged
to all three majors. Before changing a group, inspect its selected source branch
and add the specific regression evidence to the entry. Historical upstream
proposals are not assertions about current upstream acceptance.

The verification fields below describe required cases. They do not claim those
cases all ran. E01’s PG17.8 core regressions and native engine smoke cover only
the explicitly noted subset; replica, recovery, logical decoding, privileges and
other storage cases still need their focused checks. Preserve this distinction
when extending the inherited integration. No behavioral PostgreSQL patch is
introduced by the source-CI work in PC-0028.

## PC-0001: Prefetching
*Category: behavior · Origin: inherited-from-neon(core_changes.md §1) · Upstream status: upstreamable · Owner: Supabricks Postgres maintainers*

**What**: Storage-aware prefetch calls in scan paths.

**Why**: Remote page reads cannot rely on local filesystem readahead.

**Exit plan**: Replace custom calls with upstream streaming-read/asynchronous-I/O APIs after measuring storage behavior.

**Verification**: Sequential scans after cache eviction; compare correctness and remote request counts. Performance coverage is not established by core regression tests.

## PC-0002: Add t_cid to heap WAL records
*Category: behavior · Origin: inherited-from-neon(core_changes.md §2) · Upstream status: blocked (requires WAL compatibility design) · Owner: Supabricks Postgres maintainers*

**What**: Heap WAL records carry tuple command IDs.

**Why**: Pages can be reconstructed while the modifying transaction is still active, so ordinary replica command-ID reconstruction is insufficient.

**Exit plan**: Upstream an adequate representation or move the extra information to a compatible auxiliary record; preserve in-flight visibility first.

**Verification**: Reconstruct inserted, updated and deleted tuples before transaction completion; test command-counter visibility. Vanilla WAL compatibility is not assumed.

## PC-0003: Mark index builds that use buffer manager without logging explicitly
*Category: hook · Origin: inherited-from-neon(core_changes.md §3) · Upstream status: upstreamable · Owner: Supabricks Postgres maintainers*

**What**: Explicit boundaries for index builds that temporarily use buffers without ordinary WAL logging.

**Why**: Evicting an unwritten remote-storage page can lose it before the completed index is logged.

**Exit plan**: Adopt upstream bulk-write/index-build interfaces or an extension mechanism that reliably identifies these phases.

**Verification**: Build GIN, GiST and SP-GiST indexes larger than shared_buffers and read after eviction/restart. E01 exercises GiST only.

## PC-0004: Track last-written page LSN
*Category: hook · Origin: inherited-from-neon(core_changes.md §4) · Upstream status: blocked (remaining storage consistency hooks) · Owner: Supabricks Postgres maintainers*

**What**: Track conservative last-written page/relation/database LSNs used for remote reads.

**Why**: Reads must wait for sufficient WAL ingestion without unnecessarily waiting for all recent WAL.

**Exit plan**: Use ordinary logged writes and extension tracking where possible; retire each exceptional core callback after proving equivalent ordering.

**Verification**: Eviction, database copy and bulk-build reads across ingestion delays. PG17.8 already removes redundant block hooks and moves the cache lock to the extension; EC-0003 adapts to that change.

## PC-0005: Allow startup without reading checkpoint record
*Category: behavior · Origin: inherited-from-neon(core_changes.md §5) · Upstream status: blocked (stateless startup protocol) · Owner: Supabricks Postgres maintainers*

**What**: Startup can consume a storage-generated basebackup and signal LSN without reading a normal checkpoint WAL record.

**Why**: The compute has reconstructed state but not the original local checkpoint segment.

**Exit plan**: Define an upstream-compatible restore/startup contract; any synthetic checkpoint alternative must prevent fabricated WAL entering durable storage.

**Verification**: Start and restart from storage basebackups at explicit LSNs, including branches. E01 exercises this through compute_ctl.

## PC-0006: Disable sequence caching
*Category: behavior · Origin: inherited-from-neon(core_changes.md §6) · Upstream status: blocked (sequence persistence semantics) · Owner: Supabricks Postgres maintainers*

**What**: Sequence prelogging is reduced to zero in the inherited sequence implementation.

**Why**: Eviction must not reintroduce old sequence state through remote reconstruction.

**Exit plan**: Qualify ordinary sequence gaps or extension-side logging without allowing values to move backward across restart/PITR.

**Verification**: Generate sequence values across buffer eviction, restart and historical branches; include rollback and CACHE settings.

## PC-0007: Make smgr interface available to extensions
*Category: hook · Origin: inherited-from-neon(core_changes.md §7) · Upstream status: upstreamable · Owner: Supabricks Postgres maintainers*

**What**: Expose storage-manager operations to an extension.

**Why**: The Neon extension supplies remote relation storage through this interface.

**Exit plan**: Adopt an upstream extensible storage-manager API and remove equivalent private hooks. The original notes cite a historical upstream proposal, not a current acceptance claim.

**Verification**: Run the complete storage/compute compatibility suite against the exact core/extension pair; ordinary core regression alone does not exercise this API.

## PC-0008: Added relpersistence argument to smgropen()
*Category: hook · Origin: inherited-from-neon(core_changes.md §8) · Upstream status: upstreamable · Owner: Supabricks Postgres maintainers*

**What**: Pass relation persistence into storage-manager operations.

**Why**: Permanent, unlogged and temporary relations require different storage behavior.

**Exit plan**: Fold the information into an upstream extension interface or another authoritative relation descriptor.

**Verification**: Exercise permanent/unlogged/temporary tables and index builds across compute restarts; verify each persistence contract.

## PC-0009: Alternatives
*Category: reference · Origin: inherited-from-neon(core_changes.md §9) · Upstream status: not applicable (design alternative) · Owner: Supabricks Postgres maintainers*

**What**: This inherited heading is an alternative to PC-0008, not a separate carried patch.

**Why**: The original notes discuss WAL-logging or prohibiting UNLOGGED tables as alternatives to persistence-aware storage.

**Exit plan**: Keep this stable identifier as a design reference; do not count it as an implemented feature.

**Verification**: Any future implementation needs explicit UNLOGGED behavior tests before changing the product contract.

## PC-0010: Use smgr and dbsize_hook for size calculations
*Category: hook · Origin: inherited-from-neon(core_changes.md §10) · Upstream status: upstreamable · Owner: Supabricks Postgres maintainers*

**What**: Relation/database size functions query storage hooks rather than only scanning local files.

**Why**: Remote relation pages are absent from the compute data directory.

**Exit plan**: Adopt storage-manager-aware upstream size calculations.

**Verification**: Compare reported relation and database sizes before/after eviction, truncation and restart with authoritative storage sizes.

## PC-0011: Don't replay change in XLogReadBufferForRedo that are not for the target page we're replaying
*Category: behavior · Origin: inherited-from-neon(core_changes.md §11) · Upstream status: upstreamable · Owner: Supabricks Postgres maintainers*

**What**: WAL redo tolerates BLK_DONE for non-target pages during single-page reconstruction.

**Why**: The pageserver reconstructs one requested page without replaying unrelated blocks.

**Exit plan**: Upstream compatible redo handling or replace this optimization with a fully validated alternative.

**Verification**: Reconstruct pages from multi-block WAL records, including GIN splits and full-page images; compare contents with a reference replay.

## PC-0012: Add predefined_sysidentifier flag to initdb
*Category: build · Origin: inherited-from-neon(core_changes.md §12) · Upstream status: blocked (disaster-recovery utility) · Owner: Supabricks Postgres maintainers*

**What**: initdb accepts a predefined system identifier.

**Why**: Recovery from WAL beginning at initialization may need a matching reconstructed bootstrap state.

**Exit plan**: Isolate this in recovery tooling or a separate recovery build if the ordinary compute no longer needs it.

**Verification**: Recreate bootstrap state with the specified identifier and replay matching WAL; reject mismatched identifiers.

## PC-0013: pg_waldump flags to ignore errors
*Category: build · Origin: inherited-from-neon(core_changes.md §13) · Upstream status: blocked (diagnostic utility) · Owner: Supabricks Postgres maintainers*

**What**: pg_waldump can tolerate initial errors in partially populated WAL segments.

**Why**: A branch or initial timeline can begin partway through a segment.

**Exit plan**: Keep an isolated diagnostic tool or upstream a suitable inspection mode.

**Verification**: Inspect partially populated segments and malformed records; tolerant mode must not silently change normal strict behavior.

## PC-0014: Backpressure if pageserver doesn't ingest WAL fast enough
*Category: hook · Origin: inherited-from-neon(core_changes.md §14) · Upstream status: upstreamable · Owner: Supabricks Postgres maintainers*

**What**: An interrupt-processing callback permits storage ingestion backpressure.

**Why**: Compute must react when the pageserver cannot ingest WAL at the producer rate.

**Exit plan**: Adopt a suitable upstream interrupt hook or extension mechanism.

**Verification**: Throttle ingestion while issuing writes; check bounded backpressure, cancellation, shutdown and recovery once ingestion resumes.

## PC-0015: SLRU on-demand download
*Category: hook · Origin: inherited-from-neon(core_changes.md §15) · Upstream status: blocked (on-demand non-relation storage) · Owner: Supabricks Postgres maintainers*

**What**: SLRU cache segments can be downloaded when first accessed.

**Why**: Downloading all historical SLRUs during startup can be prohibitively large.

**Exit plan**: Use an upstream non-relation storage hook or another validated filesystem interface. The PG17.8 fork has an independent download hook with materialization in the extension.

**Verification**: Exercise cold SLRU reads, concurrent materialization and restart. E01 requires positive lazy-download metrics; broader replica coverage remains separate.

## PC-0016: WAL-log an all-zeros page as one large hole
*Category: behavior · Origin: inherited-from-neon(core_changes.md §16) · Upstream status: blocked (WAL format compatibility) · Owner: Supabricks Postgres maintainers*

**What**: All-zero full-page images can use a whole-page hole representation.

**Why**: Relation extension otherwise emits large runs of zero bytes into WAL.

**Exit plan**: Replace this with a representation accepted by ordinary PostgreSQL, such as validated full-page-image compression.

**Verification**: Extend relations with zero pages and reconstruct them through storage; explicitly test WAL compatibility before claiming vanilla replay support.

## PC-0017: Shut down walproposer after checkpointer
*Category: behavior · Origin: inherited-from-neon(core_changes.md §17) · Upstream status: upstreamable · Owner: Supabricks Postgres maintainers*

**What**: The walproposer remains alive until the shutdown checkpoint is complete.

**Why**: Shutdown WAL must reach safekeepers before its sender exits.

**Exit plan**: Adopt explicit upstream background-worker shutdown ordering.

**Verification**: Gracefully terminate compute and recover the final acknowledged state from storage. E01 covers a normal graceful restart; failure races need broader tests.

## PC-0018: EXPLAIN changes for prefetch and LFC
*Category: hook · Origin: inherited-from-neon(core_changes.md §18) · Upstream status: upstreamable · Owner: Supabricks Postgres maintainers*

**What**: EXPLAIN can report prefetch and local-file-cache instrumentation.

**Why**: Remote storage behavior needs observable query instrumentation.

**Exit plan**: Adopt upstream extension instrumentation support; the original notes reference a historical proposal.

**Verification**: Check EXPLAIN formats and counters with cache hits/misses, including queries without the extension.

## PC-0019: On-demand download of extensions
*Category: hook · Origin: inherited-from-neon(core_changes.md §19) · Upstream status: blocked (extension delivery interface) · Owner: Supabricks Postgres maintainers*

**What**: Core loading paths can request missing extension files.

**Why**: A small compute image may not contain every optional extension in advance.

**Exit plan**: Prefer explicitly installed immutable extension bundles or a suitable upstream loading interface.

**Verification**: Exercise installed and missing extensions, version mismatch and offline startup. E01 does not qualify arbitrary extension downloads.

## PC-0020: Publication superuser checks
*Category: behavior · Origin: inherited-from-neon(core_changes.md §20) · Upstream status: upstreamable · Owner: Supabricks Postgres maintainers*

**What**: Publication privileges recognize the inherited neon_superuser role.

**Why**: A managed role needs publication management without unrestricted PostgreSQL superuser powers.

**Exit plan**: Replace the exception with upstream grantable publication privileges or a narrowly scoped alternative.

**Verification**: Test publication creation/deletion as authorized, ordinary and unauthorized roles; include privilege escalation cases.

## PC-0021: WAL log replication slots
*Category: behavior · Origin: inherited-from-neon(core_changes.md §21) · Upstream status: blocked (durable logical replication state) · Owner: Supabricks Postgres maintainers*

**What**: Replication slot state can be represented in WAL.

**Why**: Stateless compute restart must reconstruct logical replication state from durable storage.

**Exit plan**: Adopt upstream slot synchronization or an extension/background-worker state export with equivalent durability.

**Verification**: Restart with active slots and verify confirmed/restart LSNs, retention and logical client continuity.

## PC-0022: WAL-log replication snapshots
*Category: behavior · Origin: inherited-from-neon(core_changes.md §22) · Upstream status: blocked (durable decoding state) · Owner: Supabricks Postgres maintainers*

**What**: Replication snapshot state can be recorded for remote reconstruction.

**Why**: Logical decoding snapshots must survive loss of local compute files.

**Exit plan**: Move persistence to a validated background worker or upstream mechanism without losing required ordering.

**Verification**: Decode across compute restart with active snapshots and concurrent transactions; compare output and replay boundaries.

## PC-0023: WAL-log relmapper files
*Category: behavior · Origin: inherited-from-neon(core_changes.md §23) · Upstream status: blocked (durable catalog mapping state) · Owner: Supabricks Postgres maintainers*

**What**: Mapping-file changes are logged for remote reconstruction.

**Why**: Catalog rewrites and mapping metadata cannot rely solely on local compute files.

**Exit plan**: Use an upstream-compatible persistence mechanism or an ordered extension/background-worker export.

**Verification**: Exercise catalog rewrite/VACUUM FULL and restart while checking mapping and logical-decoding consistency.

## PC-0024: XLogWaitForReplayOf()
*Category: hook · Origin: inherited-from-neon(core_changes.md §24) · Upstream status: blocked (replica replay coordination) · Owner: Supabricks Postgres maintainers*

**What**: XLogWaitForReplayOf waits until recovery has replayed a requested LSN; it returns immediately outside recovery.

**Why**: Consumers must not proceed while a replica is behind the requested state.

**Exit plan**: Use an upstream replay-wait API or extension synchronization with equivalent cancellation and recovery-exit behavior.

**Verification**: Test an already-replayed LSN, delayed replay, recovery completion and interruption. This description is checked against PG17.8 xlogrecovery.c; the original notes contain no rationale.

## PC-0025: Disable ring buffer buffer manager strategies
*Category: reference · Origin: inherited-from-neon(core_changes.md §25) · Upstream status: not applicable (proposal in original notes) · Owner: Supabricks Postgres maintainers*

**What**: The source notes propose disabling ring-buffer strategies; they do not establish this as a committed patch.

**Why**: Remote reads make unnecessary eviction more expensive.

**Exit plan**: Retain the proposal as a reference; prefer a measured upstream-compatible buffer strategy before implementation.

**Verification**: Measure bulk scan/COPY/VACUUM cache behavior and memory bounds before adopting a change.

## PC-0026: Disable marking page as dirty when hint bits are set.
*Category: reference · Origin: inherited-from-neon(core_changes.md §26) · Upstream status: not applicable (proposal in original notes) · Owner: Supabricks Postgres maintainers*

**What**: The source notes propose avoiding dirtying pages solely for hint bits.

**Why**: Hint-bit updates can increase full-page-image WAL volume.

**Exit plan**: Retain the proposal; evaluate correctness and a compatible WAL representation before implementation.

**Verification**: Visibility, checksums, recovery and WAL volume must be tested before any such behavior change.

## PC-0027: Prewarming
*Category: reference · Origin: inherited-from-neon(core_changes.md §27) · Upstream status: not applicable (proposal in original notes) · Owner: Supabricks Postgres maintainers*

**What**: The source notes propose preserving buffer-cache knowledge for prewarming.

**Why**: Cold remote reads can dominate compute wake-up time.

**Exit plan**: Prefer extension-level or product-level prewarming if measurements justify it; this entry is not evidence of an implemented core patch.

**Verification**: Measure wake latency, cache validity and memory/network budgets before adoption.

## PC-0028: Public PG17 source CI and pinned ledger audit
*Category: build · Origin: ours · Upstream status: never (Supabricks repository infrastructure) · Owner: Supabricks Postgres maintainers*

**What**: target the public source workflow at `sb/REL_17_STABLE`, build PG17
with its native dependencies and run core regressions. Audit new fork commits
against an exact, checksum-pinned revision of this ledger from the docs branch.
The source branch remains separate from docs-only `main`.

**Why**: the inherited workflow targets `REL_17_STABLE_neon`, so Supabricks
source PRs do not run it. An unpinned docs checkout can silently change the
rationale against which a source commit is reviewed.

**Exit plan**: retain repository CI while this fork is maintained; replace it
with an equivalent shared workflow if that becomes simpler. No core behavior
or WAL format changes are involved.

**Verification**: source CI runs PostgreSQL regression tests and the ledger
audit. Audit tests reject missing/unknown trailers and incomplete entries.
The native Neon workflow remains the separate storage/extension compatibility
gate; core regression alone is insufficient to qualify a new engine pair.
