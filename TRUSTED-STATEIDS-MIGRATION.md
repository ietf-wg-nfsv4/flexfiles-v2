# Trusted stateid consumer migration

Prepared on 2026-12-23 by agent 12 at the author's request.

The original baseline is commit
`a3dbc868a867aaf5ae82d991c1c97831e56e497b`. The control extraction
was reviewed at commit `983d2f32b5cc` in the trusted-stateids repo.
This record describes the subsequent adapted consumer binding.

## Specification ownership

`draft-haynes-nfsv4-trusted-stateids` owns TRUST_STATEID (89),
REVOKE_STATEID (90), BULK_REVOKE_STATEID (91), their argument/result
XDR, generic errors, issuer scope, authenticated control authority,
feature negotiation, lifetime, ordering, and recovery rules.

The layout imports that specification normatively. Its local operation
anchors are pointers, not alternative operation definitions. Assemble
the control enum/dispatch amendments alongside the layout amendments.
The standalone control draft does not depend on this layout.

The consumer retains device coupling selection, file-info carriage,
encoding eligibility, physical/logical mapping, compact writer tags,
CHUNK admission, proxy/repair identity handling, and chunk-lock escrow.

## Intentional semantic changes

- The data token in ffv2fi_stateid is independent of the common
  layout-control stateid and of another identity's grant. Existing
  fields carry it; no argument or result structure changes.
- Explicit EXCHANGE_ID feature negotiation precedes the old root
  probe and selects the current semantic contract. An older peer's
  identical INVAL probe response does not establish support.
- Principal comparison is defined by the control specification.
  Renewal cannot replace a principal, client tag, or mode.
- Writer tags follow the issuer-wide target-client binding while
  grants or unsettled custody remain live. One client can have
  concurrent principal grants without serializing ordinary acquisition.
- Terminal data-token expiry is separate from metadata-client lease
  expiry. A fresh token does not inherit private successor ownership.
  Retirement triggers settlement; needed predecessors and provenance
  survive until demotion, commit, or authorized repair completes.
- Grant-ownership metadata shares the payload/owner-association
  durability floor. Same-principal or same-tag matching cannot
  reconstruct that association after a crash.
- Successful revocation drains admitted I/O and preserves held locks
  in escrow. Adopted/named custody retains its identity. An ordinary
  retired lock enters unassigned held custody until current-epoch
  INSTALL names it without unlocking it.
- ENUMERATE inventories unassigned custody with the reserved zero
  result value, only for feature-aware control clients. Zero remains
  invalid as an installation, release, callback, or adoption identity.
  Unaware callers do not receive an incomplete inventory.
- Per-grant authorization failures use LAYOUTERROR and bounded retries
  without forcing another identity's common coverage to be returned.
  The reply is notification-only, not a repaired-trust or layout reply.
- Translating proxies preserve user credentials but use independent
  backend filehandle/token/tag pairs. First-leg and proxy-control
  tokens are not relayed into the backend grant scope.

## Unavailable positions

The author explicitly selected an unavailable-device flag to preserve
k-of-n grants. FFV2_DS_FLAGS_UNAVAILABLE uses proposed bit 0x20.
Positions remain in the original k+m array; clients do not reindex
shards, change encoding parameters, or count absent members as success.
Every stripe needs a subset satisfying the encoding's reconstruction
criterion and at least k usable positions.

Ordinary concurrent RW grants share participating mirror/stripe
coverage and each stripe's active member set. Whole-mirror omission
is also a membership change. Old writers are fenced/drained, pending
cohorts settled, and stale reads excluded before such a change.
Repair access to an excluded target does not promote it to ordinary
membership. Existing write phases complete on every active member.

The feature is gated by negotiated client awareness. Unavailable
entries carry anonymous stateids and no I/O authorization. Empty
filehandles are allowed only for unavailable entries. Usable paths
still require successful registration before grant.

## Compatibility and validation scope

The operation numbers and argument ordering remain unchanged. The
same bytes no longer imply the older layout-stateid/principal-change
contract; earlier implementations need the feature and binding updates.
The prototype implementation-status text is historical and does not
claim implementation of these new semantics.

Source comparison checks the unchanged existing declarations and
constants, relocation of the six control types, unchanged non-control
dispatch arms, and sole ownership of operations 89-91. The only new
consumer constant is UNAVAILABLE. The control extension compiles
against RFC 7863; the four-draft allocation ledger checks layout,
control, proxy, and delta namespaces, including EXCHANGE_ID flags.
These checks are not an implementation or interoperability test.

Proxy and delta companion sources were inspected for their imported
fields and allocation space. Their implementations must use this
binding's data tokens wherever the older prose called them layout
stateids. This change does not update those implementations or claim
that an older proxy/delta implementation negotiates the new contract.

No draft was posted and no remote branch was pushed.
