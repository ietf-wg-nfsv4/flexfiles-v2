---
title: Parallel NFS (pNFS) Flexible File Layout Version 2
abbrev: Flex File Layout v2
docname: draft-haynes-nfsv4-flexfiles-v2-latest
category: std
date: {DATE}
consensus: true
ipr: trust200902
area: Web and Internet Transport
workgroup: Network File System Version 4
keyword: Internet-Draft
stand_alone: true
pi:
- toc
- sortrefs
- symrefs
- docmapping
- comments
venue:
  group: Network File System Version 4
  type: Working Group
  mail: nfsv4@ietf.org
  arch: https://mailarchive.ietf.org/arch/browse/nfsv4/
  github: ietf-wg-nfsv4/flexfiles-v2
author:
- ins: T. Haynes
  name: Thomas Haynes
  email: loghyr@gmail.com
  org: Hammerspace
normative:
  I-D.haynes-nfsv4-flexfiles-v2-chunks:
    title: Chunk Substrate and Operations for the Flexible File Version 2 Layout
      Type
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-flexfiles-v2-chunks-00
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-flexfiles-v2-chunks-00
    display: CHUNKS
  I-D.haynes-nfsv4-flexfiles-v2-encoding-registry:
    title: Encoding Framework and Registry
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-flexfiles-v2-encoding-registry-00
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-flexfiles-v2-encoding-registry-00
    display: ENCODINGS
  I-D.haynes-nfsv4-flexfiles-v2-linux-md-raid:
    title: Linux md RAID Encoding
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-flexfiles-v2-linux-md-raid-00
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-flexfiles-v2-linux-md-raid-00
    display: LINUX-MD
  I-D.haynes-nfsv4-flexfiles-v2-mojette:
    title: Mojette Transform Encodings
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-flexfiles-v2-mojette-00
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-flexfiles-v2-mojette-00
    display: MOJETTE
  I-D.haynes-nfsv4-flexfiles-v2-passthrough:
    title: PASSTHROUGH Encoding
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-flexfiles-v2-passthrough-00
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-flexfiles-v2-passthrough-00
    display: PASSTHROUGH
  I-D.haynes-nfsv4-flexfiles-v2-replicated:
    title: REPLICATED Encoding
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-flexfiles-v2-replicated-00
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-flexfiles-v2-replicated-00
    display: REPLICATED
  I-D.haynes-nfsv4-flexfiles-v2-rs-vandermonde:
    title: Reed-Solomon Vandermonde Encoding
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-flexfiles-v2-rs-vandermonde-00
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-flexfiles-v2-rs-vandermonde-00
    display: RS
  I-D.haynes-nfsv4-flexfiles-v2-xor-parity:
    title: XOR Parity Encoding
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-flexfiles-v2-xor-parity-00
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-flexfiles-v2-xor-parity-00
    display: XOR
  I-D.haynes-nfsv4-trusted-stateids:
    title: pNFS Trusted Stateid Control Protocol
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-trusted-stateids-00
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-trusted-stateids-00
  RFC1813: null
  RFC4121: null
  RFC4506: null
  RFC5531: null
  RFC5662: null
  RFC7530: null
  RFC7861: null
  RFC7862: null
  RFC7863: null
  RFC8178: null
  RFC8434: null
  RFC8881: null
  RFC9289: null
informative:
  DCACHE:
    title: dCache -- a distributed storage system
    author:
    - org: dCache collaboration (DESY, Fermilab, NDGF)
    target: https://dcache.org/
    date: false
  I-D.haynes-nfsv4-flexfiles-v2-proxy-server:
    title: Proxy-Driven Server for Flexible Files Version 2
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-flexfiles-v2-proxy-server-05
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-flexfiles-v2-proxy-server-05
  I-D.haynes-nfsv4-flexfiles-v2-requirements:
    title: Requirements and Rationale for the Flexible File Version 2 Layout
      Type
    author:
    - ins: T. Haynes
      name: Thomas Haynes
    seriesinfo:
      Internet-Draft: draft-haynes-nfsv4-flexfiles-v2-requirements-00
    date: '2026-12-24'
    target: https://datatracker.ietf.org/doc/html/draft-haynes-nfsv4-flexfiles-v2-requirements-00
    display: REQUIREMENTS
  POSIX:
    title: IEEE Standard for Information Technology--Portable Operating System
      Interface (POSIX) Base Specifications, Issue 8
    author:
    - org: IEEE
    - org: The Open Group
    seriesinfo:
      IEEE: Std 1003.1-2024
    date: 2024
    target: https://standards.ieee.org/ieee/1003.1/7700/
  RFC4519: null
  RFC8435: null
submissiontype: IETF

--- abstract

This document specifies the Flexible File Version 2 Layout Type, device addressing, coupling, and layout lifecycle.
It is part of a family of specifications extending Parallel NFS
(pNFS), which separates metadata management from data access.

The consistency goal of the flexible file v2 layout is RAID
consistency across the shards that make up an encoded stripe, not
POSIX write ordering across arbitrary application writes.

--- note_Note_to_Readers

This is an individual submission and does not reflect Working Group
consensus. Source and discussion information appear above.

--- middle

# Introduction

In Parallel NFS (pNFS) (see {{Section 12 of RFC8881}}), the metadata
server returns layout type structures that describe where file data is
located.  There are different layout types for different storage systems
and methods of arranging data on storage devices.  {{RFC8435}} defined
the Flexible File Version 1 Layout Type used with file-based data
servers that are accessed using the NFS protocols: NFSv3 {{RFC1813}},
NFSv4.0 {{RFC7530}}, NFSv4.1 {{RFC8881}}, and NFSv4.2 {{RFC7862}}.

The consistency goal of the flexible file v2 layout is RAID
consistency across the shards that make up an encoded stripe, not
POSIX write ordering across arbitrary application writes.

A metadata server that supports the Flexible File Version 2 Layout
Type MUST be an NFSv4.2 server.  The imported trusted stateid control protocol and the
CB_CHUNK_REPAIR callback in {{Section 12.1 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} use NFSv4.2 operations and have no representation in NFSv4.1 or earlier minor
versions.  Storage devices can speak NFSv3, NFSv4.1, or NFSv4.2, but
some encoding types and coupling configurations narrow that choice;
see {{sec-ff_device_addr4}} for the exact rules.

To provide a global state model equivalent to that of the files
layout type, a back-end control protocol might be implemented between
the metadata server and NFSv4.1+ storage devices.  An implementation
can either define its own proprietary mechanism or it could define a
control protocol in a Standards Track document.  The requirements for
a control protocol are specified in {{RFC8881}} and clarified in
{{RFC8434}}.

This document binds the NFS control protocol in
{{I-D.haynes-nfsv4-trusted-stateids}} to the layout
({{sec-tight-coupling-control}}). It registers independent data
authorization stateids so that storage devices can validate I/O.
It also retains the control protocol of the flexible file v1
layout, in which no stateid is passed.  There the storage
devices are configured such that the metadata server has full
access rights to the data file system, and the metadata server
uses synthetic ids to control client access to individual data
files ({{sec-Fencing-Clients}}).  Which of the two applies to a
given storage device is not a free choice;
{{sec-ff_device_addr4}} states the rule.

In traditional mirroring of data, the server is responsible for
replicating, validating, and repairing copies of the data file.  With
client-side mirroring, the metadata server provides a layout that
presents the available mirrors to the client.  The client then picks
a mirror to read from and ensures that all writes go to all mirrors.
The client only considers the write transaction to have succeeded if
all mirrors are successfully updated.  In case of error, the client
can use the LAYOUTERROR operation to inform the metadata server,
which is then responsible for the repairing of the mirrored copies of
the file.

This client side mirroring provides for replication of data but does
not provide for integrity of data.  In the event of an error, a user
would be able to repair the file by silvering the mirror contents.
I.e., they would pick one of the mirror instances and replicate it to
the other instance locations.

However, lacking integrity checks, silent corruptions are not able to
be detected and the choice of what constitutes the good copy is
difficult.  This document defines the Flexible File Version 2 Layout
Type, an independent layout type that adds error-detection integrity
(checksum) for erasure coding.  It does not modify the Flexible File
Version 1 Layout Type ({{RFC8435}}); the two coexist.  Data blocks are
transformed into a header and a chunk.  The chunk protocol in {{Section 11 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} introduces operations that
allow the client to roll back writes to the data file.

Using the process detailed in {{RFC8178}}, the revisions in this
document become an extension of NFSv4.2 {{RFC7862}}.  They are built on
top of the external data representation (XDR) {{RFC4506}} generated
from {{RFC7863}}.

This document defines `LAYOUT4_FLEX_FILES_V2`, a new and independent
layout type that coexists with the Flexible File Version 1 Layout Type
(`LAYOUT4_FLEX_FILES`, {{RFC8435}}).  The two layout types are
wire-format-incompatible: a flexible file v1 layout receiver
cannot parse flexible file v2 layout bytes, and a flexible file
v2 layout receiver cannot parse flexible file v1 layout bytes.
Semantically, however, the flexible file v2 layout is a superset
of the flexible file v1 layout: any flexible file v1 layout has
a natural flexible file v2 layout representation using a single
FFV2_ENCODING_PASSTHROUGH mirror (see
{{sec-ffv2-passthrough-binding}}), with the flexible file v1 layout's
data servers mapped into ffv2_stripes4 and the flexible file v1
layout's layout-level ffl_stripe_unit mapped into per-mirror
ffv2m_striping_unit_size and ffv2m_striping.  The reverse does
not hold: flexible file v2 layouts that use any CHUNK-based
encoding (any FFV2_ENCODING_* value other than
FFV2_ENCODING_PASSTHROUGH) have no flexible file v1 layout
representation, because the flexible file v1 layout has neither
the chunk envelope (chunk_guard4, per-chunk checksum) nor the
per-mirror encoding choice that those encodings require.  A
server MAY support both layout types simultaneously; a client
selects the desired layout type in its LAYOUTGET request.

# Requirements Language

{::boilerplate bcp14-tagged}

#  Definitions

block:

:  the application's view of file data.  A block is a unit of file
content as observed by an NFS client at the POSIX layer or by the
local file system.  A chunk's payload, after any decoding the client
performs, is presented to the application as one or more blocks.

shard:

:  the encoding's view.  A shard is a single piece of an encoded stripe
produced by an erasure-coding (or replication) transformation.  A
stripe of k data shards plus m parity shards is the unit an encoding
encodes and decodes.  The word "shard" only has meaning while the
encoding is reasoning about a stripe; once a shard is at rest on a data
server it is, by virtue of having been transmitted, the payload of a
chunk.

chunk:

:  the protocol's unit of file data on the wire, carrying an
envelope that distinguishes it from a block: a compare-and-swap
guard (chunk_guard4 -- atomicity, see {{Section 10.2 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}), a
checksum (per-chunk integrity), a provenance identifier
(chunk_owner4, see {{Section 10.3 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}), a lifecycle state
(PENDING / FINALIZED / COMMITTED via the chunk state machine,
see {{Section 6.6 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}), and per-chunk locking that
survives stateid revocation through lock escrow.  A chunk is the
addressable unit named in the CHUNK operations defined in this
document and durably persisted by a data server.  A chunk's
payload may be a block (mirrored layout) or a shard
(erasure-coded layout); the wire protocol does not distinguish.
The chunk size MAY differ from the size of the block or shard it
carries.  See {{Section 6.2 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} for the
load-bearing role each envelope property plays in the protocol's
consistency story.

The three terms describe the same data at three different layers and
should be used accordingly.  The encoding transforms blocks into shards;
the wire protocol transmits shards as chunk payloads; the data server
persists chunks.  On read the path reverses.

A protocol-internal note: the chunk state machine
({{Section 6.6 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}) and several CHUNK operations
refer to the per-chunk-offset state records as "blocks" (PENDING /
FINALIZED / COMMITTED / errored).  This is a finer-grained use of
the word, internal to the data server's chunk metadata, and should
not be confused with the application-layer "block" defined above.
Where ambiguity matters, this document writes "chunk-state block"
or relies on context (operation names, state names) to disambiguate.

client-side erasure coding:

:  Erasure coding in which the encode and decode transforms are
   performed on the pNFS client, and encoded shards are written
   directly to the data servers (rather than being computed at
   a server-side coordinator).  This is the deployment shape
   Flexible File Version 2 Layout Type is designed for; the
   chunk substrate and CHUNK operations that make it safe are
   specified in {{Section 6 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} and {{Section 11 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}.
   Contrast: server-side erasure coding, where a coordinator
   holds the entire stripe and produces parity, is out of scope
   for this document.

client-side mirroring:

:  a feature in which the client, not the server, is responsible for
updating all of the mirrored copies of a layout segment.

compare-and-swap (CAS):

:  an atomic primitive from concurrent programming in which an
update is conditional on a prior observed value: the operation
succeeds only if the current value matches an expected prior value,
and otherwise fails so the caller can retry.  In the chunk protocol, the
chunk_guard4 mechanism (see {{Section 10.2 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}) implements CAS at
the chunk level; the "expected prior value" is the chunk_guard4 the
writer observed at read time, and the "fail" outcome is
NFS4ERR_CHUNK_GUARDED.

control communication requirements:

:  the specification for information on layouts, stateids, file metadata,
and file data that must be communicated between the metadata server and
the storage devices.  There is a separate set of requirements for each
layout type.

control protocol:

:  the particular mechanism that an implementation of a layout type would
use to meet the control communication requirement for that layout type.
This need not be a protocol as normally understood.  In some cases,
the same protocol may be used as a control protocol and storage protocol.

(file) data:

:  that part of the file system object that contains the data to be read
or written.  It is the contents of the object rather than the attributes
of the object.

data block:

:  A block (as defined above) in the client's cache for a file.

data file:

:  The data portion of the file, stored on the data server.

data server:

:  a pNFS server that provides the file's data when the file system
object is accessed over a file-based protocol.

erasure coding:

:  A data protection scheme where a stripe of data is encoded into
shards (k data shards and m parity shards) so that the original
content can be reconstructed from any sufficient subset of the
shards.  Shards are transmitted as the payload of CHUNK operations
and stored on different data servers.

escrow (lock escrow, metadata-server escrow):

:  a state in which a chunk lock is held by the metadata server on
behalf of an as-yet-unselected future owner.  Escrow preserves
the lock-continuity invariant across two survivability
scenarios: (a) client failure while holding chunk locks
(client-revocation case: the locks are transferred to the
metadata server rather than dropped), and (b)
metadata-server-instance change (restart / HA failover: a new
incarnation reclaims the escrows the departing incarnation
installed).  The escrowed lock is marked on the wire by the
reserved cg_client_id value CHUNK_GUARD_CLIENT_ID_MDS (see
{{Section 10.2.4 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}) and named by an escrow_id4
({{Section 10.4 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}).  A repair actor adopts an escrow via
CHUNK_LOCK with CHUNK_LOCK_FLAGS_ADOPT driven by
CB_CHUNK_REPAIR; a new metadata-server incarnation reclaims
outstanding escrows via CHUNK_ESCROW_TAKEOVER.  A
"metadata-server escrow owner" is the metadata server acting
in this placeholder role; "in escrow" describes a lock in this
state.  The full model is {{Section 6.5 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}.

fencing:

:  the process by which the metadata server prevents the storage devices
from processing I/O from a specific client to a specific file.

file layout type:

:  a layout type in which the storage devices are accessed via the NFS
protocol (see {{Section 5.12.4 of RFC8881}}).

gid:

:  the group id, a numeric value that identifies to which group a file
belongs.

layout:

:  the information a client uses to access file data on a storage device.
This information includes specification of the protocol (layout type)
and the identity of the storage devices to be used.

layout iomode:

:  a grant of either read-only or read/write I/O to the client.

layout segment:

:  a sub-division of a layout.  That sub-division might be by the layout
iomode (see Sections 3.3.20 and 12.2.9 of {{RFC8881}}), a striping pattern
(see {{Section 13.3 of RFC8881}}), or requested byte range.

layout stateid:

:  a 128-bit quantity returned by a server that uniquely defines the
layout state provided by the server for a specific layout that describes
a layout type and file (see {{Section 12.5.2 of RFC8881}}).  Further,
{{Section 12.5.3 of RFC8881}} describes differences in handling between
layout stateids and other stateid types.

data authorization stateid:

:  the stateid carried in ffv2fi_stateid for data operations on its
paired filehandle. Trusted coupling uses an independently registered
stateid from {{I-D.haynes-nfsv4-trusted-stateids}}. Another backend
protocol supplies its own data stateid. For trusted coupling, the
value is distinct from the common layout stateid.

layout type:

:  a specification of both the storage protocol used to access the data
and the aggregation scheme used to lay out the file data on the underlying
storage devices.

loose coupling:

:  an arrangement in which there is no control protocol beyond the
storage protocol used to access the data, so the storage device
holds no metadata-server-registered stateid for a client and
authorizes client access by the synthetic uid and gid values on the
data file ({{sec-Fencing-Clients}}).

(file) metadata:

:  the part of the file system object that contains various descriptive
data relevant to the file object, as opposed to the file data itself.
This could include the time of last modification, access time, EOF
position, etc.

metadata server:

:  the pNFS server that provides metadata information for a file system
object.  It is also responsible for generating, recalling, and revoking
layouts for file system objects, for performing directory operations,
and for performing I/O operations to regular files when the clients
direct these to the metadata server itself.

mirror:

:  a copy of a layout segment.  Note that if one copy of the mirror is
updated, then all copies must be updated.

non-systematic encoding:

:  An erasure coding scheme in which the encoded shards do not contain
verbatim copies of the original data.  Every read requires decoding,
even when no shards are lost.  The Mojette non-systematic transform is
an example.

proxy server:

:  a peer of the metadata server, defined in
{{I-D.haynes-nfsv4-flexfiles-v2-proxy-server}} (hereafter "the
proxy server document"), that admits client I/O on the metadata
server's behalf -- either as a translator for clients that
cannot speak the file's native encoding, or as a proxy-mediated
data path during whole-file move and repair operations.  A
proxy server may have additional roles.  This document cites
the proxy server document only when referencing a specific rule
or section within it; other mentions of "proxy server" or "the
proxy server document" in this document refer to the same reference
without repeating the citation.

recalling a layout:

:  a graceful recall, via a callback, of a specific layout by the metadata
server to the client.  Graceful here means that the client would have
the opportunity to flush any WRITEs, etc., before returning the layout
to the metadata server.

replication of data:

:  Data replication is making and storing multiple copies of data in
different locations.

resilvering:

:  the act of rebuilding a mirrored copy of a layout segment from a
known good copy of the layout segment.  Note that this can also be done
to create a new mirrored copy of the layout segment.

revoking a layout:

:  an invalidation of a specific layout by the metadata server.
Once revocation occurs, the metadata server will not accept as valid any
reference to the revoked layout, and a storage device will not accept
any client access based on the layout.

rsize:

:  the data transfer buffer size used for READs.

stateid:

:  a 128-bit quantity returned by a server that uniquely defines the set
of locking-related state provided by the server.  Stateids may designate
state related to open files, byte range locks, delegations, or layouts.

storage device:

:  the target to which clients may direct I/O requests when they hold
an appropriate layout.  See {{Section 2.1 of RFC8434}} for further
discussion of the difference between a data server and a storage device.

storage protocol:

:  the protocol used by clients to do I/O operations to the storage
device.  Each layout type specifies the set of storage protocols.

systematic encoding:

:  An erasure coding scheme in which the first k of the k + m encoded
shards are identical to the original k data blocks.  A healthy read
(no failures) requires no decoding -- the data shards are read directly.
Decoding is triggered only when data shards are missing.  Reed-Solomon
Vandermonde and Mojette systematic are examples.

tight coupling:

:  an arrangement in which a control protocol designed for control
communication exists between the metadata server and the storage
device, by which the metadata server conveys its authorization
decision for a client.  It may be either a proprietary protocol
adapted specifically to a particular metadata server or a protocol
based on a Standards Track document, and it may be carried in
operations of the storage protocol or out of band.  The specific
tight coupling binding defined by this document uses the
TRUST_STATEID family in {{I-D.haynes-nfsv4-trusted-stateids}} and is
referred to as trusted stateid tight coupling (see
{{sec-tight-coupling-control}}).

trusted stateid tight coupling:

:  the binding in {{sec-tight-coupling-control}} to the protocol in
{{I-D.haynes-nfsv4-trusted-stateids}}. Tight coupling also includes
other backend protocols; it does not by itself imply a TRUST_STATEID
registration or a trust table.

uid:

:  the user id, a numeric value that identifies which user owns a file.

write hole:

:  A write hole is a data corruption scenario where either two clients
are trying to write to the same chunk or one client is overwriting an
existing chunk of data.

wsize:

:  the data transfer buffer size used for WRITEs.

## Naming the layout type (reviewer note)
{:removeInRFC="true"}

The layout type defined by this document is referred to by several
forms in the surrounding prose.  This note fixes the vocabulary so
the reader (and the sweep in the source) can keep them straight.
It follows the register RFC 8435 established for its own layout
type: a formal title-case name for headings and IANA registrations,
a lowercase running-text form, and separate XDR / struct-prefix
identifiers.  The parallel is exact -- everywhere RFC 8435 says
"flexible file layout" this document says "flexible file v2
layout", and everywhere RFC 8435 says "Flexible File Layout Type"
this document says "Flexible File Version 2 Layout Type".

Formal name (headings, IANA registrations, the abstract):
"Flexible File Version 2 Layout Type".  This is the form to
use when naming the layout type as such -- for example, the
Section 5 heading, the IANA registry title, and the sentence
that introduces the layout type in the abstract.  A short
formal variant "Flexible File Version 2 Layout" drops "Type"
when "Type" would be redundant with the surrounding noun
(as in the IANA-registered creation-hint name).

Running-text form (body prose): "flexible file v2 layout".
This is the form for sentences that mention the layout in
passing rather than naming it as an object of definition --
"the flexible file v2 layout supports multipathing to multiple
storage devices", "the flexible file v2 layout does not use
lou_body".  It parallels RFC 8435's lowercase "flexible file
layout" and is preferred over the title-case form for
sentences where the emphasis is on the mechanism, not the
name.  Do NOT write "flexible file v2 layout version 2" -- the
"v2" already carries the version, and appending "version 2"
is a rendering hazard.

Short form (narrow tables and reviewer-aid appendix material
where cell width or repetition would otherwise dominate):
"FFv2", with "FFv1" reserved for the predecessor defined by
{{RFC8435}}.  The short forms are NOT appropriate in body
prose, headings, IANA registrations, or the abstract; body
prose that would otherwise repeat the layout name uses the
running-text form above.  Their scoped use is in tables where
"flexible file v2 layout" would break the column layout (e.g.,
the four-variant wire-path comparison table in the
Implementation Status appendix).

XDR identifier: `LAYOUT4_FLEX_FILES_V2`.  This is the name
assigned to the layout type by the layout-type registry
({{RFC8434}}) and is the constant a receiver compares against
when dispatching on layout type.  It parallels
`LAYOUT4_FLEX_FILES` for the predecessor layout type
({{RFC8435}}).  Use the XDR identifier whenever the sentence
is about the value that appears on the wire; use the
"Flexible File Version 2 Layout Type" formal name whenever
the sentence is about the layout type as a specification.

Struct-name prefix: `ffv2_` (as in `ffv2_layout4`,
`ffv2_mirror4`, `ffv2_stripes4`).  This parallels RFC 8435's
`ff_` prefix (as in `ff_layout4`, `ff_device_addr4`).  The
per-struct field prefix follows the RFC 8435 pattern of
struct-initials plus underscore: `ffv2l_` for
`ffv2_layout4`, `ffv2m_` for `ffv2_mirror4`, `ffv2ds_` for
`ffv2_data_server4`, and so on.

Every field prefix carries the full `ffv2` stem; a bare `f`
plus struct initials is not used, so that a reader scanning
an XDR block can tell at a glance which specification a field
belongs to.

Where two struct names would reduce to the same initials, the
prefix takes one letter from each word of the struct name so
that the prefixes stay distinct: `ffv2l_` for `ffv2_layout4`
but `ffv2lu_` for `ffv2_layoutupdate4`, `ffv2lh_` for
`ffv2_layouthint4`, and `ffv2lr_` for `ffv2_layoutreturn4`.
This matters most for `ffv2_layout4` and `ffv2_layoutupdate4`,
which both carry a field named for flags: `ffv2l_flags` is the
`ffv2_flags4` bitmask on the layout, while `ffv2lu_flags` is
the `ffv2_layoutstats_flags4` bitmask on a layout-statistics
report.  The two are different types with different registries,
and an implementation that conflates them will encode the wrong
bitmask.

Document title and file abbreviation: the front-matter title is
"Parallel NFS (pNFS) Flexible File Layout Version 2" and the
`abbrev` used in the running header is "Flex File Layout v2".
These are document-metadata conventions and do not participate
in the body-prose vocabulary; the running text follows the
forms above, not the front-matter forms.

#  Coupling of Storage Devices

A metadata server and a storage device are either loosely
coupled or tightly coupled.  {{RFC8434}} describes the general
problems facing pNFS implementations.  This document details how
the new flexible file v2 layout addresses these issues.

Encoding support and coupling are independent. A mirror using
CHUNK operations requires an NFSv4.2 storage device implementing
those operations, regardless of its coupling model. NFSv3 storage
devices can serve only PASSTHROUGH mirrors. Loose coupling uses
synthetic credentials and anonymous data stateids; tight coupling
uses the selected stateid control protocol. Neither an erasure
encoding nor CHUNK support alone requires tight coupling.

A tight coupling control protocol provides:

1. management of both security and LAYOUTCOMMITs; and

2. a global stateid model and management of these stateids.

This document binds the TRUST_STATEID control protocol in
{{I-D.haynes-nfsv4-trusted-stateids}} to the layout ({{sec-tight-coupling-control}}), carried in NFSv4.2
operations; that section also covers a deployment whose metadata
server and storage devices have a back-end control protocol of
their own.

Under loose coupling there is no control protocol beyond the
storage protocol itself, so there is no global stateid model and
no way to prevent clients from using layouts inappropriately.  To
enable client use in that environment, this document specifies how
security, state, and locking are managed.

The state and locking rules for this layout type are specified in
{{sec-state-locking}}. Anonymous stateids and client-side lock
enforcement follow {{sec-locking-loose}}. Storage-device state
enforcement and mandatory byte range locking follow
{{sec-locking-tight}}.

##  LAYOUTCOMMIT

Regardless of the coupling model, the metadata server has the
responsibility, upon receiving a LAYOUTCOMMIT (see {{Section 18.42 of
RFC8881}}) to ensure that the semantics of pNFS are respected (see
{{Section 3.1 of RFC8434}}).  These do include a requirement that data
written to a data storage device be stable before the occurrence of
the LAYOUTCOMMIT.

It is the responsibility of the client to make sure the data file is
stable before the metadata server begins to query the storage devices
about the changes to the file.  If any WRITE to a storage device did not
result with stable_how equal to FILE_SYNC, a LAYOUTCOMMIT to the metadata
server MUST be preceded by a COMMIT to the storage devices written to.
Note that if the client has not done a COMMIT to the storage device, then
the LAYOUTCOMMIT might not be synchronized to the last WRITE operation
to the storage device.

##  Fencing Clients from the Storage Device {#sec-Fencing-Clients}

With loosely coupled storage devices, the metadata server uses synthetic
uids (user ids) and gids (group ids) for the data file, where the uid
owner of the data file is allowed read/write access and the gid owner
is allowed read-only access.  As part of the layout (see ffv2ds_user
and ffv2ds_group in {{sec-ffv2_layout}}), the client is provided
with the user and group to be used in the Remote Procedure Call
(RPC) {{RFC5531}} credentials needed to access the data file.
Fencing off of clients is achieved by the metadata server changing
the synthetic uid and/or gid owners of the data file on the storage
device to implicitly revoke the outstanding RPC credentials.  A
client presenting the wrong credential for the desired access will
get an NFS4ERR_ACCESS error.

With this loosely coupled model, the metadata server is not able to fence
off a single client; it is forced to fence off all clients.  However,
as the other clients react to the fencing, returning their layouts and
trying to get new ones, the metadata server can hand out a new uid and
gid to allow access.  Trusted stateid tight coupling does not
have this limitation ({{sec-layout-revocation}}).

For a loosely coupled chunked data file, a synthetic-credential
fence MUST replace both the synthetic owner and group with fresh
values in one SETATTR. Those values MUST NOT re-enable credentials
of any still-possible obsolete request. The data server MUST
serialize the fence with all CHUNK admission for that file and
retire every old file-generation context, including readers and
writers. It MUST advance a persistent file fencing generation
atomically with the change, so the new value remains distinguishable
across restart. A change to either synthetic owner/group field in
this configured profile MUST satisfy these whole-file fencing
requirements. The data server MUST reject a partial rotation with
NFS4ERR_INVAL before changing owner/group or custody state. Before returning success for that change, it MUST prevent
new operations using the invalidated credentials and complete or
terminate all CHUNK operations already admitted under them. This is
the chunk-file drain barrier; it is an additional requirement of the
CHUNK protocol, not a consequence of ordinary NFS SETATTR alone.
The fencing change MUST use an authenticated metadata-server control
context authorized for the file. That control clientid MUST be
bound to the current issuer incarnation and an unexpired escrow
epoch by successful CHUNK_ESCROW_TAKEOVER, including its renewal
form. After issuer authorization and before any owner/group or
custody effect, the data server MUST reject an unbound, stale, or
expired context with NFS4ERR_STALE_MDS_EPOCH. This profile adds that
error to SETATTR for the chunk-file fencing change. The fence and
an epoch advance MUST serialize so an obsolete context cannot
complete a fencing change after successful takeover.
Before replying, the data server MUST atomically transfer affected client-held locks into durable,
issuer-owned unassigned custody, without an unlocked interval. It
MUST retain the originating private-owner associations, required
predecessors, and the completed file fencing generation. Existing
named escrow custody retains its identity. These records MUST
survive to the durability floor of the held locks and retained data.
CHUNK_ESCROW_ENUMERATE exposes the unassigned ranges after recovery;
CHUNK_ESCROW_INSTALL names them under the current authorized issuer
incarnation before adoption. This transition does not itself grant
access to a replacement client or settle a private generation.

The metadata server MUST establish that barrier on every affected
storage device before transferring custody or allowing conflicting
access. Rotating shared synthetic credentials fences all clients
using them. The metadata server MUST NOT distribute replacement
credentials for conflicting access until required settlement is
complete. A device that cannot be fenced and drained MUST remain
excluded until those requirements can be met before reintroduction.
Fencing does not release chunk locks, discard private generations,
or choose a transaction outcome. The metadata server uses the CHUNK
escrow and repair operations to preserve custody and settle retained
state after the barrier.

It is RECOMMENDED to implement common access control methods at the
storage device file system to allow only the metadata server root
(super user) access to the storage device and to set the owner of all
directories holding data files to the root user.  This approach provides
a practical model to enforce access control and fence off cooperative
clients, but it cannot protect against malicious clients; hence, it
provides a level of security equivalent to AUTH_SYS.  It is RECOMMENDED
that the communication between the metadata server and storage device
be secure from eavesdroppers and man-in-the-middle protocol tampering.
The security measure could be physical security (e.g., the servers
are co-located in a physically secure area), encrypted communications,
or some other technique.

With tightly coupled storage devices, the metadata server
and the storage device agree on the authorization decision
for each client access: a client allowed by the metadata
server to read or write a file is allowed the same access
at the storage device, and a client denied at the metadata
server is denied at the storage device.  How the storage
device reaches that decision is not constrained by this
specification.  Some storage devices replicate the user,
group, mode bits, and ACL of the metadata file onto a
POSIX-shaped local representation of the data file and let
their native filesystem enforce the decision; others (such
as storage devices backed by an object store, a
control-protocol-driven backend, or a backend with no
exposed file namespace) consult the control protocol
directly without ever materializing a POSIX file
representation.  Both approaches are conformant; the
specification's requirement is the authorization-outcome
parity, not the mechanism that produces it.

The client authenticates with the storage device and
receives the same authorization outcome it would have
received via the metadata server.  In the case of tight
coupling, fencing is the responsibility of the control
protocol, which prevents a client's access to a file by
invalidating the stateid the storage device holds for it.
Under trusted stateid tight coupling that is REVOKE_STATEID
or BULK_REVOKE_STATEID, and the client receives
NFS4ERR_BAD_STATEID.  {{sec-layout-revocation}} gives that
mechanism, the synthetic-id mechanism, and the combination of
the two for a file whose layout has both PASSTHROUGH and
chunked mirrors.  A deployment with a back-end control
protocol of its own achieves the same effect through that
protocol, which this document does not specify, including
which error a fenced client receives.

The client need not know the model used between the metadata server and
the storage device.  It need only react consistently to any errors in
interacting with the storage device.  It SHOULD both return the layout
and error to the metadata server and ask for a new layout.  At that point,
the metadata server can either hand out a new layout, hand out no layout
(forcing the I/O through it), or deny the client further access to
the file.

###  Implementation Notes for Synthetic uids/gids

The selection method for the synthetic uids and gids to be used for
fencing in loosely coupled storage devices is strictly an implementation
issue.  That is, an administrator might restrict a range of such ids
available to the Lightweight Directory Access Protocol (LDAP) 'uid' field
{{RFC4519}}.  The administrator might also be able to choose an id that
would never be used to grant access.  Then, when the metadata server had
a request to access a file, a SETATTR would be sent to the storage device
to set the owner and group of the data file.  The user and group might
be selected in a round-robin fashion from the range of available ids.

Those ids would be sent back as ffv2ds_user and ffv2ds_group to the
client, who would present them as the RPC credentials to the storage
device.  When the client is done accessing the file and the metadata
server knows that no other client is accessing the file, it can
reset the owner and group to restrict access to the data file.

When the metadata server wants to fence off a client, it changes the
synthetic uid and/or gid to the restricted ids.  Note that using a
restricted id ensures that there is a change of owner and at least one
id available that never gets allowed access.

Under an AUTH_SYS security model, synthetic uids and gids of 0 SHOULD be
avoided.  These typically either grant super access to files on a storage
device or are mapped to an anonymous id.  In the first case, even if the
data file is fenced, the client might still be able to access the file.
In the second case, multiple ids might be mapped to the anonymous ids.

###  Example of using Synthetic uids/gids

The user loghyr creates a file "ompha.c" on the metadata server, which
then creates a corresponding data file on the storage device.

The metadata server entry may look like:

~~~ shell
-rw-r--r--    1 loghyr  staff    1697 Dec  4 11:31 ompha.c
~~~
{: #fig-meta-ompha title="Metadata's view of ompha.c"}

On the storage device, the file may be assigned some unpredictable
synthetic uid/gid to deny access:

~~~ shell
-rw-r-----    1 19452   28418    1697 Dec  4 11:31 data_ompha.c
~~~
{: #fig-data-ompha title="Data's view of ompha.c"}

When the file is opened on a client and accessed, the user will try to
get a layout for the data file.  Since the layout knows nothing about
the user (and does not care), it does not matter whether the user loghyr
or garbo opens the file.  The client has to present an uid of 19452
to get write permission.  If it presents any other value for the uid,
then it must give a gid of 28418 to get read access.

Further, if the metadata server decides to fence the file, it SHOULD
change the uid and/or gid such that these values neither match earlier
values for that file nor match a predictable change based on an earlier
fencing.

~~~ shell
-rw-r-----    1 19453   28419    1697 Dec  4 11:31 data_ompha.c
~~~
{: #fig-fenced-ompha title="Fenced Data's view of ompha.c"}

The set of synthetic gids on the storage device SHOULD be selected such
that there is no mapping in any of the name services used by the storage
device, i.e., each group SHOULD have no members.

If the layout segment has an iomode of LAYOUTIOMODE4_READ, then the
metadata server SHOULD return a synthetic uid that is not set on the
storage device.  Only the synthetic gid would be valid.

The client is thus solely responsible for enforcing file permissions
in a loosely coupled model.  To allow loghyr write access, it will send
an RPC to the storage device with a credential of 1066:1067.  To allow
garbo read access, it will send an RPC to the storage device with a
credential of 1067:1067.  The value of the uid does not matter as long
as it is not the synthetic uid granted when getting the layout.

While pushing the enforcement of permission checking onto the client
may seem to weaken security, the client may already be responsible
for enforcing permissions before modifications are sent to a server.
With cached writes, the client is always responsible for tracking who is
modifying a file and making sure to not coalesce requests from multiple
users into one request.

##  State and Locking Models {#sec-state-locking}

The coupling model in effect for a given metadata-server /
storage-device pair is determined by the metadata server, not
agreed between the two.  For trusted stateid tight coupling the
metadata server establishes the storage device's support over
the NFS protocol, by the capability probe in
{{sec-tight-coupling-probe}}.  For any other tight coupling
control protocol the metadata server uses out-of-band signals,
as it does when deploying loose coupling where
{{sec-ff_device_addr4}} permits it.  Those signals are
administrative configuration, the choice and capabilities of the
control protocol between the metadata server and the storage
device, the storage device's data-path protocol version, and the
storage device's backend architecture.  At the NFS protocol level, the
metadata server's expectations of the storage device follow
these classifications:

-  Storage devices implementing the NFSv3 protocol on the
   data path are treated as loosely coupled.  A flexible
   file v2 layout cannot name an NFSv4.0 storage device:
   {{sec-ff_device_addr4}} requires ffv2dv_minorversion to
   be 1 or 2 when ffv2dv_version is 4, so the flexible file
   v1 layout's NFSv4.0 case does not arise here.

-  NFSv4.1+ storage devices that do not return the
   EXCHGID4_FLAG_USE_PNFS_DS flag in EXCHANGE_ID indicate
   that they are to be treated as loosely coupled.  From
   the locking viewpoint, they are treated in the same way
   as NFSv3 storage devices.

-  NFSv4.1+ storage devices that identify themselves with
   the EXCHGID4_FLAG_USE_PNFS_DS flag set in EXCHANGE_ID
   can potentially be tightly coupled.  Where they are, they
   implement the global stateid model described in
   {{RFC8881}}, through the trusted stateid binding in this document
   when the probe in {{sec-tight-coupling-probe}} confirms
   it, or through a back-end control protocol.  A storage
   device for which neither applies is treated as loosely
   coupled ({{sec-tight-coupling-compat}}).

The flag establishes only that the storage device can
potentially be tightly coupled.  Tight coupling additionally
requires a control protocol between the metadata server and the
storage device, which the metadata server establishes as
described above.

Some storage devices cannot operate under the loosely
coupled model at all.  The loose coupling model in this
specification relies on the storage device authorizing
client access against synthetic uid and gid values
({{sec-Fencing-Clients}}), which presupposes that the data
file has a local representation on the storage device
against which POSIX-style ownership checks can be applied.
Storage devices whose backend has no exposed file namespace
-- for example, object-store-backed data servers, or data
servers driven entirely through a control protocol against
a non-POSIX backend -- do not have that local representation
and MUST operate in the tightly coupled model with a
control protocol that conveys the authorization decision
directly.  A metadata server deploying with such a storage
device cannot fall back to loose coupling.

###  Loosely Coupled Locking Model {#sec-locking-loose}

When locking-related operations are requested, they are primarily dealt
with by the metadata server, which generates the appropriate stateids.
When an NFSv4 version is used as the data access protocol, the metadata
server may make stateid-related requests of the storage devices.  However,
it is not required to do so, and the resulting stateids are known only
to the metadata server and the storage device.

Given this basic structure, locking-related operations are handled
as follows:

-  OPENs are dealt with by the metadata server.  Stateids are
   selected by the metadata server and associated with the client
   ID describing the client's connection to the metadata server.
   The metadata server may need to interact with the storage device to
   locate the file to be opened, but no locking-related functionality
   need be used on the storage device.

-  OPEN_DOWNGRADE and CLOSE only require local execution on the
   metadata server.

-  Advisory byte range locks can be implemented locally on the
   metadata server.  As in the case of OPENs, the stateids associated
   with byte range locks are assigned by the metadata server and only
   used on the metadata server.

-  Delegations are assigned by the metadata server that initiates
   recalls when conflicting OPENs are processed.  No storage device
   involvement is required.

-  TEST_STATEID and FREE_STATEID are processed locally on the
   metadata server, without storage device involvement.

For NFSv4 I/O to a loosely coupled storage device, the client uses
the anonymous stateid.  Thus, the storage device has no information about the openowner
and lockowner responsible for issuing a particular I/O operation.
As a result:

-  Mandatory byte range locking cannot be supported because the
   storage device has no way of distinguishing I/O done on behalf of
   the lock owner from those done by others.

-  Enforcement of share reservations is the responsibility of the
   client.  Even though I/O is done using the anonymous stateid, the
   client MUST ensure that it has a valid stateid associated with the
   openowner.

In the event that a stateid is revoked, the metadata server is responsible
for preventing client access, since it has no way of being sure that
the client is aware that the stateid in question has been revoked.

As the client never receives a stateid generated by a storage device,
there is no client lease on the storage device and no prospect of lease
expiration, even when access is via NFSv4 protocols.  Clients will
have leases on the metadata server.  In dealing with lease expiration,
the metadata server may need to use fencing to prevent revoked stateids
from being relied upon by a client unaware of the fact that they have
been revoked.

###  Tightly Coupled Locking Model {#sec-locking-tight}

Tight coupling uses a control protocol between the metadata server
and storage devices. The metadata server manages OPEN/share state,
byte range locks, and delegation recalls. A backend protocol that
accepts OPEN, lock, or delegation stateids on data I/O MUST convey
the applicable associations and changes:

- OPEN state binds the authorized file, client, and openowner to
  access and share-deny modes.
- OPEN_DOWNGRADE and CLOSE update or retire the affected
  association without withdrawing unrelated grants.
- An advisory lock stateid accepted on data I/O identifies its
  corresponding OPEN state.
- Mandatory locks identify the client, openowner, lockowner,
  range, and lock type at every storage device that can receive
  I/O.
- A delegation stateid accepted on data I/O identifies its
  filehandle and delegation type; recall can invalidate that
  association.
- TEST_STATEID is handled by the metadata server. FREE_STATEID
  retires the corresponding storage-device association when one
  exists.

The backend protocol MUST synchronize storage-device state loss or
lease expiry. Metadata-server revocation or lease expiry MUST
withdraw affected authorization or fence access.

This document binds the control protocol in
{{I-D.haynes-nfsv4-trusted-stateids}} to the flexible file v2 layout
in {{sec-tight-coupling-control}}. A deployment can instead use an
established backend protocol under FFV2_COUPLING_TIGHTLY_COUPLED.

Clients MUST retain valid metadata-server OPEN authorization for
data I/O and enforce share reservations locally. Before completing
a metadata-server state change that storage devices cannot
enforce, the metadata server MUST prevent any conflicting data
access. For trusted grants, it MUST revoke and drain the affected
authorization under {{sec-tight-coupling-revocation}}. The metadata
server MUST NOT grant a layout if it cannot maintain the required
OPEN/share, locking, or delegation semantics. Per-grant withdrawal
does not by itself retire unrelated identities' grants or common
layout-control state.

The trusted stateid protocol registers data authorization, not
openowner, lockowner, byte-range, or delegation associations.
Deployments requiring those associations at storage devices MUST
provide them through an additional backend protocol. The metadata
server retains OPEN/share coordination and delegation recall duties.
Under {{Section 12.5.1 of RFC8881}}, it MUST NOT grant layouts
concurrently with mandatory byte-range locks unless the storage
protocol enforces those locks. It recalls and fences conflicting
layouts before granting a mandatory lock that cannot be enforced.

Chunk locks in {{Section 11.6 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} are separate from NFSv4 byte-range
locks. Their continuity through withdrawal is specified in
{{sec-tight-coupling-revocation}}.

##  Trusted Stateid Control Binding {#sec-tight-coupling-control}

{{I-D.haynes-nfsv4-trusted-stateids}} defines TRUST_STATEID (89),
REVOKE_STATEID (90), BULK_REVOKE_STATEID (91), their XDR and errors,
issuer authentication, lifetime, ordering, and recovery rules.
This document defines their flexible file v2 binding. It does not
redefine those operations. The control specification has no
normative dependency on this layout.

FFV2_COUPLING_TRUSTED_STATEID selects this binding for the
corresponding device-version entry. When both tight coupling bits
are set, this binding governs that entry; an additional backend
protocol cannot bypass its admission or revocation rules. A metadata
server selects a different backend-only model by advertising an
entry without FFV2_COUPLING_TRUSTED_STATEID.

###  Capability Discovery {#sec-tight-coupling-probe}

The metadata server MUST negotiate EXCHGID4_FLAG_USE_TRUST_STATEID
and perform the exact capability probe defined by
{{I-D.haynes-nfsv4-trusted-stateids}} before advertising the trusted
coupling bit. An older implementation's INVAL probe response alone
is insufficient. Failed discovery does not authorize an automatic
fallback to synthetic credentials. A different model requires an
explicit deployment policy and an appropriate layout entry.

The pNFS client MUST negotiate the feature on NFSv4.2 sessions with
the metadata server and each trusted data server before using this
binding. Requesting LAYOUT4_FLEX_FILES_V2 with that metadata server
clientid asserts support for this binding. The metadata server MUST
NOT issue a trusted entry to a clientid lacking that negotiation.
Entries using another coupling model retain that model's rules.

The feature choice is scoped to each NFS client owner and clientid,
as defined by the control specification. NFSv4.2 support alone does
not select trusted-stateid coupling. Mounts sharing a clientid MUST
share the feature setting; concurrent contexts requiring different
settings need distinct client owners and clientids. This choice does not replace per-user
authorization: principals using the same clientid retain the
independent grants required by {{sec-v2-trusted-stateids}}.

###  Control Session {#sec-tight-coupling-control-session}

The control-purpose negotiation and mutual authentication
requirements in {{I-D.haynes-nfsv4-trusted-stateids}} apply to
imported trusted stateid and metadata-server escrow operations. The
control clientid negotiates EXCHGID4_FLAG_USE_PNFS_CONTROL with a
request for the data-server role. The three imported trusted
stateid operations additionally require
EXCHGID4_FLAG_USE_TRUST_STATEID. The purpose bit does not
authenticate the issuer. A separate ordinary data-client role MUST
use a different clientid and its sessions; it does not acquire
control authority.
Escrow operations retain their authorization and error-selection
rules in {{Section 15.4 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}.

The same authenticated metadata server connection can carry escrow
operations specified in {{Section 11 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}. Their own authority and
epoch checks apply;
escrow operations do not require a trusted client data grant.
A backend-only deployment retains its established control protocol.

###  Stateids, Identities, and Grant Scope {#sec-v2-trusted-stateids}

The metadata server MUST allocate independent trusted data stateids
for independently authorized identities and distribute them through
ffv2fi_stateid. Their other values MUST differ from the common
layout stateid and from other identities' live grants. The trusted
seqid is zero. The client uses the common layout stateid for layout
management and each file-info pair's stateid for data access.

The identity acquisition, immutable principal, and credential-use
rules of the control specification apply. The client MUST obtain
LAYOUTGET authorization under the identity performing data I/O.
Concurrent identities share common layout control state while holding
independent trusted grants. Overlapping identity-specific bodies MUST
preserve physical mapping, encoding, and stripe geometry; their
separate tokens are authorization variants. Layout sequencing and
recalls remain common to the owning client, file, and layout type.

Each registration authorizes the entire physical data file named by
its issuer-scoped filehandle in one iomode. It carries no byte-range
authorization. The metadata server MUST retain the grant's identity,
mode, physical file and device, logical coverage, trusted token, and
common layout association. Partial logical layouts do not narrow
that physical authorization. The metadata server MUST withdraw and
drain affected whole-file grants before relying on a partial return
for conflicting access, recalling surviving references as necessary.
A physical filehandle MUST NOT expose another logical file's data
under that grant without an additional specified authorization rule.

For CHUNK operations, tsa_client_id is the nonzero ffv2m_client_id
assigned to the target client. All that client's concurrent identity
grants use the same client tag while those grants remain live.
The tag identifies the client, not a principal or a new permission.
The metadata server MUST NOT reassign it until every grant using it
is withdrawn and drained and its unsettled private generations and
custody have been settled without ambiguous client ownership. Writer fields cwa_client_id and new guard
cg_client_id values are checked against this registered tag.
References to existing owners and prior CAS guards retain their
original provenance; they are not new writer-identity assertions.
Existing generation, cohort, and chunk-owner uniqueness rules remain
shared across the client's identities.

###  Flow at LAYOUTGET {#sec-tight-coupling-layoutget}

The metadata server independently authorizes the request's identity
and mode, allocates its trusted data stateids, and registers every
usable trusted entry before returning the layout. Registrations carry
that identity, iomode, client tag, and a valid lease-derived expiry.
The metadata server waits for successful acknowledgments within its
response budget. No returned usable path depends on pending control
work.

If registration fails, the metadata server can omit a complete mirror
or return an erasure-coded stripe with unavailable positions marked
under {{sec-unavailable-shards}}. It preserves all shard indices and
encoding parameters. Every returned stripe MUST meet that section's
read coverage or common active-write-set requirement. The unavailable
positions are not exposed for client data I/O under the control
specification's registration-before-grant rule.

If no permitted layout remains, the metadata server MUST return
NFS4ERR_LAYOUTTRYLATER. It withdraws unused registrations under the
control protocol's ordering and drain rules. DELAY can be retried
within the response budget; NOTSUPP or loss of negotiation makes a
path ineligible. Neither failure automatically selects synthetic
credentials or a different backend control model.

###  Principal and Proxy Binding {#sec-tight-coupling-principal}

The control specification defines exact GSS display-name comparison
and the AUTH_SYS trust model. A client MUST retain the authorizing
identity for background I/O, retries, and repair. Another user's
cached authorization or credentials cannot substitute for it.

A translating proxy MUST preserve the client's authenticated data
principal or AUTH_SYS uid/group context on the backend leg. Each leg
uses its own independently authorized filehandle, data stateid, and
client tag. The backend grants belong to the proxy's pNFS clientid
and retain the original user's authorizing identity. The proxy MUST
NOT forward a first-leg token or client tag into the backend scope,
or present its proxy-control stateid as a data stateid.

The metadata server MUST NOT register the proxy's service principal
as a substitute for the user's principal. AUTH_SYS retains its empty
principal binding and machine-trust limit. A proxy unable to preserve
the required user credentials cannot perform that client's data I/O.
The proxy extension's translated-path stateid plumbing uses these
independent data grants, not the common layout stateid.

A separately authorized repair actor obtains its own grant. Repair
permission does not transfer another identity's trusted stateid.
A metadata server acting as a CHUNK data client obtains its own
independently authorized grant and client tag. Control authority alone
does not supply that data grant. Backend management and escrow use
their authenticated authority and operation-specific checks; reserved
metadata server escrow identities do not become client writer tags.

###  Data Admission and Recovery {#sec-tight-coupling-trust-gap}

A trusted client CHUNK request on a data clientid that has not
negotiated the feature MUST fail with NFS4ERR_BAD_STATEID. The data
server MUST NOT return NFS4ERR_TRUST_REQUIRED on that session.
Before any client CHUNK operation accesses data or changes chunk
state, the data server MUST validate the issuer/filehandle context,
negotiated data session, live grant, principal, client tag, and mode.
READ grants permit CHUNK_READ, CHUNK_HEADER_READ, and CHUNK_ERROR;
other client CHUNK operations require RW authorization. Chunk-file
classification and operation restrictions in {{Section 7 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} still
apply. Registration itself neither creates a chunked file nor changes
its format, and the control operations accept ordinary regular files
as required by their defining specification.

This binding adds NFS4ERR_TRUST_REQUIRED to the top-level errors for
client CHUNK operations using trusted authorization. Its selection
follows the control specification: lost authorization in a marked
issuer context is distinguished from known invalid, expired, or
revoked state. The data server MUST return it before processing any
array member or causing any data or chunk-state side effect. Special
stateids do not select trusted authorization and result in
NFS4ERR_BAD_STATEID.

Client and metadata server recovery MUST follow the control
specification's "Recall, Return, and Authorization Failure" rules,
using this layout's common stateid, device, and logical byte range.
The report identifies the failed CHUNK operation in de_opnum.
Each retry budget applies to one trusted stateid and device.
Retries preserve the original identity. The metadata server restores only still-live
original grants from its records. LAYOUTERROR acknowledges a report;
it does not return a refreshed layout or confirm repaired trust.
Per-grant failures do not return common coverage held by other users.
Uncertain writes and chunk mutations retain the normal replay,
CAS, and fencing obligations before a token or path changes.

For a trusted PASSTHROUGH entry, ordinary READ/WRITE and COMMIT use
the control specification's data admission and recovery rules.
The explicit ffv2fi_stateid selects the registered grant. The
synthetic-credential and backend-only entries keep their existing
semantics and do not infer trusted recovery from a failed I/O.

###  Expiry and Renewal {#sec-tight-coupling-lease}

The control specification defines conservative expiry, renewal,
clock continuity, terminal retirement, and delayed-request ordering.
Renewal preserves the identity, client tag, and mode. Fresh access
after withdrawal or expiry uses a fresh trusted stateid distributed
through an independently authorized LAYOUTGET.

###  Withdrawal and Chunk Locks {#sec-tight-coupling-revocation}

The control specification's successful revocation is an admission
and I/O drain barrier. This binding additionally requires that the
data server preserve every affected held chunk lock through that
barrier. Before acknowledging withdrawal, it MUST transfer those
locks to metadata server escrow rather than release them. The
CHUNK_LOCK_FLAGS_ADOPT and escrow protocols then govern repair and
adoption. Expiry and scope withdrawal preserve the same lock
continuity before conflicting access is permitted.

A data server MUST retain the association between a held chunk lock
and the trusted grant under which it was acquired. Revoking one
grant transfers its locks, not another identity's locks merely
because both grants share a client tag. A replacement token does not
inherit old locks without the specified escrow/adoption transition.
Client-wide bulk withdrawal includes all that client's grants;
issuer-wide withdrawal includes every affected client grant.

If an ordinary lock has no prior escrow identity, retirement leaves
it in durable, issuer-owned unassigned custody. That custody remains
exclusive and cannot be adopted or released by a client. Existing
named/adopted custody retains its escrow_id4. An authorized
CHUNK_ESCROW_INSTALL names unassigned custody without unlocking it;
{{Section 11.16 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} inventories both forms.

Before acknowledging revocation, the data server MUST also preserve
any private PENDING/FINALIZED generations and required predecessors
belonging to the retiring grant, including writes without a lock.
Settlement follows {{Section 6.9 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} and
{{Section 6.12 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}; retirement does not authorize garbage
collection before that transition completes.

###  Storage Device Recovery {#sec-tight-coupling-ds-crash}

The control specification governs authorization loss, lifetime and
retirement history, recovery markers, and issuer-wide withdrawal.
Chunk state, CAS history, and escrow have their own persistence and
recovery rules in this document. Restoring an authorization does not
reconstruct or release a chunk lock, or acknowledge an uncertain
chunk mutation.

###  Metadata Server Recovery {#sec-tight-coupling-mds-crash}

Recover the control specification's complete grant and retirement
records or withdraw the old issuer scope before fresh grants.
The metadata server also recovers the writer-tag assignments and
chunk/escrow associations required here. Existing data grants cannot
be renewed under a different identity or changed writer tag.

###  Compatibility {#sec-tight-coupling-compat}

Earlier versions of this layout registered layout stateids directly,
allowed principal replacement, and used weaker revocation completion.
They do not implement this binding. The negotiated feature bit and
the advertised trusted coupling bit select the current semantics.
Operation numbers 89-91 and their argument wire order remain those
of {{I-D.haynes-nfsv4-trusted-stateids}}.

#  Device Addressing and Discovery

Data operations to a storage device require the client to know the
network address of the storage device.  The NFSv4.1+ GETDEVICEINFO
operation ({{Section 18.40 of RFC8881}}) is used by the client to
retrieve that information.

##  ffv2_device_addr4 {#sec-ff_device_addr4}

The ffv2_device_addr4 data structure (see {{fig-ff_device_addr4}})
is returned by the server as the layout type specific opaque field
da_addr_body in the device_addr4 structure by a successful GETDEVICEINFO
operation for LAYOUT_FLEX_FILES_V2.

ffv2_device_addr4 and ffv2_device_versions4 are the flexible
file v2 layout counterparts to ff_device_addr4 and
ff_device_versions4 in {{RFC8435}}.  The two structures are
similar in shape but carry a flexible-file-v2-specific enrichment:
the boolean ffdv_tightly_coupled from RFC 8435 has been widened
to the uint32_t bitfield ffv2dv_coupling, which lets a storage
device advertise more than one coupling capability at the same
time ({{sec-tight-coupling-control}}).  Because the field type
has changed, the flexible file v2 layout structs are named
distinctly to avoid confusion with the RFC 8435 originals.

~~~ xdr
   /// /*
   ///  * ffv2dv_coupling flags -- bitwise-OR of the values below.
   ///  *
   ///  * A zero value (no flags set) indicates the loose coupling
   ///  * synthetic-uid model of RFC 8435: the client presents an
   ///  * anonymous stateid and a synthetic uid issued by the
   ///  * metadata server, and the storage device validates access
   ///  * via that synthetic uid.  The constant
   ///  * FFV2_COUPLING_SYNTHETIC_UIDS is provided as a
   ///  * documentation aid.
   ///  *
   ///  * FFV2_COUPLING_TIGHTLY_COUPLED indicates that the storage
   ///  * device participates in tight coupling with the metadata
   ///  * server via a back-end control protocol between the
   ///  * metadata server and the data servers; the
   ///  * specific mechanism is deployment-configured and outside
   ///  * the scope of this document.
   ///  *
   ///  * FFV2_COUPLING_TRUSTED_STATEID indicates that the storage
   ///  * device implements the TRUST_STATEID, REVOKE_STATEID, and
   ///  * BULK_REVOKE_STATEID operations imported from the
   ///  * trusted stateid control specification.
   ///  *
   ///  * The two tight coupling flags are orthogonal: a storage
   ///  * device MAY set either, both, or neither.  See the Tight
   ///  * Coupling Control Protocol section for the semantics of
   ///  * each combination.
   ///  */
   /// const FFV2_COUPLING_SYNTHETIC_UIDS  = 0x00000000;
   /// const FFV2_COUPLING_TIGHTLY_COUPLED = 0x00000001;
   /// const FFV2_COUPLING_TRUSTED_STATEID = 0x00000002;
   ///
   /// struct ffv2_device_versions4 {
   ///         uint32_t        ffv2dv_version;
   ///         uint32_t        ffv2dv_minorversion;
   ///         uint32_t        ffv2dv_rsize;
   ///         uint32_t        ffv2dv_wsize;
   ///         uint32_t        ffv2dv_coupling;
   /// };
~~~
{: #fig-ff_device_versions4 title="ffv2_device_versions4"}

~~~ xdr
   /// struct ffv2_device_addr4 {
   ///         multipath_list4       ffv2da_netaddrs;
   ///         ffv2_device_versions4 ffv2da_versions<>;
   /// };
~~~
{: #fig-ff_device_addr4 title="ffv2_device_addr4"}

The ffv2da_netaddrs field is used to locate the storage device.  It
MUST be set by the server to a list holding one or more of the device
network addresses.

The ffv2da_versions array allows the metadata server to present choices
as to NFS version, minor version, and coupling capabilities to the
client.  The ffv2dv_version and ffv2dv_minorversion represent the NFS
protocol to be used to access the storage device.  This layout
specification defines the semantics for ffv2dv_versions 3 and 4.  If
ffv2dv_version equals 3, then the server MUST set ffv2dv_minorversion to
0 and ffv2dv_coupling to FFV2_COUPLING_SYNTHETIC_UIDS.  The client MUST
then access the storage device using the NFSv3 protocol {{RFC1813}}.
If ffv2dv_version equals 4, then the server MUST set ffv2dv_minorversion
to 1 or 2, and the client MUST access the storage device using NFSv4
with the specified minor version.

Two additional constraints narrow the valid set of
(ffv2dv_version, ffv2dv_minorversion, ffv2dv_coupling) tuples
for usable entries. Unavailable positions follow
{{sec-unavailable-shards}}:

-  When a mirror's encoding type uses CHUNK operations (that
   is, any FFV2_ENCODING_* value other than
   FFV2_ENCODING_PASSTHROUGH), the corresponding storage device
   MUST be advertised with ffv2dv_version = 4 and
   ffv2dv_minorversion = 2.  CHUNK operations are NFSv4.2 ops
   specified in {{Section 11 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}; NFSv3 and NFSv4.1 storage devices
   cannot serve a non-PASSTHROUGH mirror.

-  When ffv2dv_coupling has the FFV2_COUPLING_TRUSTED_STATEID
   flag set, the storage device MUST be advertised with
   ffv2dv_version = 4 and ffv2dv_minorversion = 2.  The
   TRUST_STATEID family of operations is defined as NFSv4.2;
   NFSv4.1 storage devices cannot participate in
   trusted stateid tight coupling.

A mirror using CHUNK operations requires ffv2dv_version = 4 and
ffv2dv_minorversion = 2, with support for the required operations.
It MAY use FFV2_COUPLING_SYNTHETIC_UIDS or either tight coupling
model. The selected coupling determines data authorization and
fencing; it does not select which encoding can run.
PASSTHROUGH itself may be advertised under any of the
following (ffv2dv_version, ffv2dv_minorversion) tuples:
(3, 0), (4, 1), or (4, 2); the first two of these tuples
are valid only for PASSTHROUGH under
FFV2_COUPLING_SYNTHETIC_UIDS, because they precede or lack
the NFSv4.2 features on which the CHUNK operations and the
TRUST_STATEID family depend.

Note that while the client might determine that it cannot use any of
the configured combinations of ffv2dv_version, ffv2dv_minorversion, and
ffv2dv_coupling, when it gets the device list from the metadata
server, there is no way to indicate to the metadata server as to
which device it is version incompatible.  However, if the client
waits until it retrieves the layout from the metadata server, it can
at that time clearly identify the storage device in question (see
{{sec-version-errors}}).

The ffv2dv_rsize and ffv2dv_wsize are used to communicate the maximum
rsize and wsize supported by the storage device.  As the storage
device can have a different rsize or wsize than the metadata server,
the ffv2dv_rsize and ffv2dv_wsize allow the metadata server to
communicate that information on behalf of the storage device.

ffv2dv_coupling informs the client which tight coupling
capabilities the storage device supports.  The two
tight coupling flags are orthogonal:

- FFV2_COUPLING_TIGHTLY_COUPLED asserts that the deployment
  has a back-end control protocol between the metadata server
  and the data servers (the RFC 8435 general tight coupling
  concept); this document does not specify what that protocol
  is or how it operates.  A dCache {{DCACHE}} deployment, for
  example, would set this flag based on its own metadata-server
  / pool control plane.

- FFV2_COUPLING_TRUSTED_STATEID asserts that the storage
  device implements the TRUST_STATEID, REVOKE_STATEID, and
  BULK_REVOKE_STATEID operations in
  {{I-D.haynes-nfsv4-trusted-stateids}}, with this document's binding
  ({{sec-tight-coupling-control}}). A storage
  device MUST NOT advertise this flag until the metadata
  server has confirmed the capability via the probe in
  {{sec-tight-coupling-probe}}.

A storage device MAY advertise either, both, or neither
flag. When both are set, the trusted binding governs the advertised
entry. Additional backend enforcement cannot replace its grant checks
or revocation barrier for an individual operation.  When neither is set (ffv2dv_coupling equals
FFV2_COUPLING_SYNTHETIC_UIDS), the storage device is loosely
coupled and the RFC 8435 synthetic-uid model applies (see
{{sec-Fencing-Clients}}).

If ffv2dv_coupling has no tight coupling flag set, then the
client MUST commit writes to the storage devices for the file
before sending a
LAYOUTCOMMIT to the metadata server.  That is, the writes MUST be
committed by the client to stable storage via issuing WRITEs with
stable_how = FILE_SYNC or by issuing a COMMIT after WRITEs with
stable_how != FILE_SYNC (see {{Section 3.3.7 of RFC1813}}).

##  Storage Device Multipathing

The flexible file v2 layout supports multipathing to multiple
storage device addresses.  Storage-device-level multipathing is used
for bandwidth scaling via trunking and for higher availability of use
in the event of a storage device failure.  Multipathing allows the
client to switch to another storage device address that may be that
of another storage device that is exporting the same data stripe
unit, without having to contact the metadata server for a new layout.

To support storage device multipathing, ffv2da_netaddrs contains an
array of one or more storage device network addresses.  This array
(data type multipath_list4) represents a list of storage devices
(each identified by a network address), with the possibility that
some storage device will appear in the list multiple times.

The client is free to use any of the network addresses as a
destination to send storage device requests.  If some network
addresses are less desirable paths to the data than others, then the
metadata server SHOULD NOT include those network addresses in
ffv2da_netaddrs.  If less desirable network addresses exist to provide
failover, the RECOMMENDED method to offer the addresses is to provide
them in a replacement device-ID-to-device-address mapping or a
replacement device ID.  When a client finds no response from the
storage device using all addresses available in ffv2da_netaddrs, it
SHOULD send a GETDEVICEINFO to attempt to replace the existing
device-ID-to-device-address mappings.  If the metadata server detects
that all network paths represented by ffv2da_netaddrs are unavailable,
the metadata server SHOULD send a CB_NOTIFY_DEVICEID (if the client
has indicated it wants device ID notifications for changed device
IDs) to change the device-ID-to-device-address mappings to the
available addresses.  If the device ID itself will be replaced, the
metadata server SHOULD recall all layouts with the device ID and thus
force the client to get new layouts and device ID mappings via
LAYOUTGET and GETDEVICEINFO.

Generally, if two network addresses appear in ffv2da_netaddrs, they
will designate the same storage device.  When the storage device is
accessed over NFSv4.1 or a higher minor version, the two storage
device addresses will support the implementation of client ID or
session trunking (the latter is RECOMMENDED) as defined in {{RFC8881}}.
The two storage device addresses will share the same server owner or
major ID of the server owner.  It is not always necessary for the two
storage device addresses to designate the same storage device with
trunking being used.  For example, the data could be read-only, and
the data consist of exact replicas.

#  Flexible File Version 2 Layout Type

The original layouttype4 introduced in {{RFC5662}} is extended as shown in
{{fig-orig-layout}}.  The layout_content4 and layout4 structures are
reused unchanged from {{RFC5662}}; the layouttype4 enum is extended
with the new LAYOUT4_FLEX_FILES_V2 value.  The full enum and
surrounding structures below are reproduced for reader
convenience; only the new constant LAYOUT4_FLEX_FILES_V2 is part
of the XDR extracted from this document (see
{{fig-orig-layout-extract}}).

~~~ xdr
       enum layouttype4 {
           LAYOUT4_NFSV4_1_FILES   = 1,
           LAYOUT4_OSD2_OBJECTS    = 2,
           LAYOUT4_BLOCK_VOLUME    = 3,
           LAYOUT4_FLEX_FILES      = 4,
           LAYOUT4_SCSI            = 5,
           LAYOUT4_FLEX_FILES_V2   = 6
       };

       struct layout_content4 {
           layouttype4             loc_type;
           opaque                  loc_body<>;
       };

       struct layout4 {
           offset4                 lo_offset;
           length4                 lo_length;
           layoutiomode4           lo_iomode;
           layout_content4         lo_content;
       };
~~~
{: #fig-orig-layout title="The original layout type (illustrative; reused from RFC 5662 with extension)"}

The extracted XDR contribution for this extension is the new
layouttype4 constant alone:

~~~ xdr
   /// const LAYOUT4_FLEX_FILES_V2 = 6;
~~~
{: #fig-orig-layout-extract title="New layouttype4 value (extracted)"}

This document defines structures associated with the layouttype4
value LAYOUT4_FLEX_FILES_V2.  {{RFC8881}} specifies the loc_body structure
as an XDR type "opaque".  The opaque layout is uninterpreted by the
generic pNFS client layers but is interpreted by the flexible file
layout type implementation.  This section defines the structure of
this otherwise opaque value, ffv2_layout4.

## ffv2_encoding_type4

~~~ xdr
   /// enum ffv2_encoding_type4 {
   ///     FFV2_ENCODING_PASSTHROUGH             = 1,
   ///     FFV2_ENCODING_MOJETTE_SYSTEMATIC      = 2,
   ///     FFV2_ENCODING_MOJETTE_NON_SYSTEMATIC  = 3,
   ///     FFV2_ENCODING_RS_VANDERMONDE          = 4,
   ///     FFV2_ENCODING_REPLICATED              = 5,
   ///     FFV2_ENCODING_XOR_PARITY              = 6,
   ///     FFV2_ENCODING_LINUX_MD_RAID           = 7
   /// };
~~~
{: #fig-ffv2_encoding_type4 title="The encoding type"}

The ffv2_encoding_type4 (see {{fig-ffv2_encoding_type4}}) encompasses
a new IANA registry for 'Flexible File Version 2 Layout Type Erasure Coding
Type Registry'.  I.e., instead of defining a new Layout Type for
each erasure coding, we define a new Erasure Encoding Type.  The
encoding types selected by this layout fall into two groups:

-  FFV2_ENCODING_PASSTHROUGH is the non-chunked, non-integrity
   on-ramp from flexible file v1 layout.  It uses NFSv3 WRITE / READ
   or NFSv4 READ / WRITE directly against each replica's data server.
   No CHUNK_WRITE, no CHUNK_READ, no per-chunk CRC.  See
   {{sec-ffv2-passthrough-binding}}.

-  Every other standards-track encoding (any FFV2_ENCODING_*
   value other than FFV2_ENCODING_PASSTHROUGH; see
   {{Section 6 of I-D.haynes-nfsv4-flexfiles-v2-encoding-registry}}) uses the chunk operations specified in {{Section 11 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}:
   in particular CHUNK_WRITE and CHUNK_READ, which carry the per-chunk checksum this
   version of the layout type relies on for end-to-end integrity.
   The encoding type selects how chunks are produced from
   application data; the wire and the storage device are the
   same in every case.  See the individual encoding specifications
   for the mathematical constructions of each encoding and for
   the wire-compatibility relationships among the Galois Field
   GF(2^8) family.

The 32-bit ffv2_encoding_type4 value space is partitioned by
intended scope -- Standards Track, Experimental, Vendor (open),
and Private / proprietary -- with different allocation policies
per range, so that vendors can assign encoding values without
consuming standards-track codepoints.  See
{{Section 6 of I-D.haynes-nfsv4-flexfiles-v2-encoding-registry}} and the accompanying prose in
{{iana-considerations}} for the range assignments and allocation
policies.

### Heterogeneous Mirror Sets {#sec-heterogeneous-mirrors}

A single flexible file v2 layout's `ffv2l_mirrors` array MAY carry mirror
entries of different encoding types.  The protocol does not
require the entries to agree -- one mirror can be
FFV2_ENCODING_PASSTHROUGH, another can be
FFV2_ENCODING_RS_VANDERMONDE, both describing the same file's
data range.  This combination is the structural primitive for
three operations that motivate keeping PASSTHROUGH in the
layout type's vocabulary:

Assimilate:
:  A file that exists today as a plain copy on
   storage outside flexible file v2 layout -- no chunk envelope, no per-chunk
   CRC -- enters the namespace as a PASSTHROUGH mirror against
   the source bytes as they are.  The metadata server then
   adds one or more encoded mirrors (MIRRORED, RS, Mojette) to
   the same layout and synchronizes them from the PASSTHROUGH
   source.  Clients can read the file via the PASSTHROUGH
   mirror immediately; the encoded mirrors become available as
   they are populated.  No "rewrite before serve" step is
   required.

Copy / migrate between encodings:
:  Changing a file from
   one encoding to another is "add a mirror in the target
   encoding to the same layout, let it sync from any healthy
   source mirror, retire the source mirror."  PASSTHROUGH is
   the special case where one endpoint of that migration is
   "no encoding."

Repair across encodings:
:  When an encoded mirror has a
   chunk whose CRC fails and whose parity cannot reconstruct,
   a PASSTHROUGH mirror in the same layout is an authoritative
   source: CHUNK_READ a peer encoded mirror or read the
   PASSTHROUGH byte range, then CHUNK_WRITE the repaired
   chunk.  The reverse is also true: a byte range on the
   PASSTHROUGH copy whose contents the metadata server suspects
   has drifted can be repaired by reconstructing from the
   verified-CRC chunks of an encoded peer.  Two encodings of
   the same file are two independent recovery paths.

The metadata server is responsible for keeping the entries in
a heterogeneous mirror set in sync; the protocol does not
require client awareness of which encoding produced which
mirror beyond what the layout already states.



The full description of each encoding type is deferred to its
own section.  The mapping between the enum values above and
those sections is:

| Value | Encoding type                        | Description                                              | Section                        |
|------:|--------------------------------------|----------------------------------------------------------|--------------------------------|
| 1     | FFV2_ENCODING_PASSTHROUGH            | On-ramp from the flexible file v1 layout; direct NFSv3/v4 I/O, no chunk envelope | {{sec-ffv2-passthrough-binding}}   |
| 2     | FFV2_ENCODING_MOJETTE_SYSTEMATIC     | Discrete Radon projections, systematic (data shards passed through) | {{Section 3 of I-D.haynes-nfsv4-flexfiles-v2-mojette}}       |
| 3     | FFV2_ENCODING_MOJETTE_NON_SYSTEMATIC | Discrete Radon projections, non-systematic (all shards transformed) | {{Section 3 of I-D.haynes-nfsv4-flexfiles-v2-mojette}}       |
| 4     | FFV2_ENCODING_RS_VANDERMONDE         | Reed-Solomon Vandermonde over GF(2^8); arbitrary (k, m)  | {{Section 3 of I-D.haynes-nfsv4-flexfiles-v2-rs-vandermonde}}            |
| 5     | FFV2_ENCODING_REPLICATED               | Chunked replication; N-way redundancy at N x storage      | {{sec-ffv2-replicated-binding}}      |
| 6     | FFV2_ENCODING_XOR_PARITY             | Single-parity RAID-5 shape; k + 1, m=1, pure XOR            | {{Section 3 of I-D.haynes-nfsv4-flexfiles-v2-xor-parity}}    |
| 7     | FFV2_ENCODING_LINUX_MD_RAID          | Linux md/raid6 P + Q double-parity; k + 2, m=2, GF(2^8)       | {{Section 3 of I-D.haynes-nfsv4-flexfiles-v2-linux-md-raid}} |
{: #tbl-encoding-type-sections title="Encoding type value to section mapping"}

### Encoding Binding Contract {#sec-encoding-binding-contract}

The data servers do not interpret erasure-coded data -- they store and
return opaque chunks.  The NFS wire protocol likewise does not depend
on the encoding mathematics.  However, a client that writes data using
one encoding type MUST be able to read it back, and a different
client implementation MUST be able to read data written by the first
client if both claim to support the same encoding type.

The registration contract is specified in {{Section 3.1 of I-D.haynes-nfsv4-flexfiles-v2-encoding-registry}}.

The rationale for this requirement is that erasure coding moves
computation from the server to the client.  If the client cannot
determine how data was encoded, it cannot decode it.  Unlike layout
types (where the server controls the storage format), encoding types
require client-side agreement on the mathematics.

##  ffv2_layout4 {#sec-ffv2_layout}

### ffv2_flags4 {#sec-ffv2_flags4}
~~~ xdr
   /// const FFV2_FLAGS_NO_LAYOUTCOMMIT  = FF_FLAGS_NO_LAYOUTCOMMIT;
   /// const FFV2_FLAGS_NO_IO_THRU_MDS   = FF_FLAGS_NO_IO_THRU_MDS;
   /// const FFV2_FLAGS_NO_READ_IO       = FF_FLAGS_NO_READ_IO;
   /// const FFV2_FLAGS_WRITE_ONE_MIRROR =
   ///     FF_FLAGS_WRITE_ONE_MIRROR;
   /// const FFV2_FLAGS_ONLY_ONE_WRITER  = 0x00000010;
   ///
   /// typedef uint32_t            ffv2_flags4;
~~~
{: #fig-ffv2_flags4 title="The ffv2_flags4" }

The ffv2_flags4 in {{fig-ffv2_flags4}}  is a bitmap that allows the
metadata server to inform the client of particular conditions that
may result from more or less tight coupling of the storage devices.

Each flag below describes both the semantics when set and the
normative requirement it places on the client.  When a flag is
not set, the client MUST follow the default behavior described
for its unset state.

FFV2_FLAGS_NO_LAYOUTCOMMIT:

:  When set, the client MAY omit the LAYOUTCOMMIT to the
metadata server.  When unset, the client MUST send LAYOUTCOMMIT
per {{Section 18.42. of RFC8881}}

FFV2_FLAGS_NO_IO_THRU_MDS:

:  When set, the client MUST NOT proxy I/O operations through
the metadata server, even after detecting a network disconnect
to a storage device. When unset, the client MAY retry failed I/O
through the metadata server only under the encoding-specific rules
in {{sec-io-error-retry-mirrored}} and
{{sec-io-error-retry-chunked}}. A clear flag does not establish
chunk translation or a route to a translating proxy server.

FFV2_FLAGS_NO_READ_IO:

:  When set, the client MUST NOT issue READ against layouts of
iomode LAYOUTIOMODE4_RW, and MUST instead request a separate
layout of iomode LAYOUTIOMODE4_READ for any read I/O.  When
unset, the client MAY issue READ against either iomode.

FFV2_FLAGS_WRITE_ONE_MIRROR:

:  When set, the client MAY update only one mirror of each
layout segment (see {{sec-CSM}}) and rely on the metadata server
(or a proxy server acting on its behalf) or a peer data server
to propagate the update to the remaining mirrors.  When unset,
the client MUST update all mirrors.

   The metadata server MUST NOT set FFV2_FLAGS_WRITE_ONE_MIRROR
   on a layout whose ffv2l_mirrors carry more than one distinct
   ffv2m_encoding_type_data value unless a propagation actor is
   available that speaks every encoding present in the layout.
   Cross-encoding propagation requires the actor to decode
   through the source mirror's encoding transform and re-encode
   for each target mirror's transform, which the metadata server
   itself cannot do for chunked encodings (it does not hold the
   encoded shards); a proxy server is the entity that performs
   cross-encoding translation.  On a
   mixed-encoding layout without a proxy server for the affected
   file, the metadata server MUST leave
   FFV2_FLAGS_WRITE_ONE_MIRROR unset and require the client to
   update all mirrors directly.

FFV2_FLAGS_ONLY_ONE_WRITER:

:  When set, the client is the exclusive writer for the layout
and MAY issue CHUNK_WRITE without setting cwa_guard, retaining
the ability to use CHUNK_ROLLBACK in the event of a write hole
caused by overwriting.  When unset, the client MUST set
cwa_guard on every CHUNK_WRITE so that chunk_guard4 CAS can
prevent collisions across concurrent writers.

## ffv2_file_info4

~~~ xdr
   /// struct ffv2_file_info4 {
   ///     stateid4                ffv2fi_stateid;
   ///     nfs_fh4                 ffv2fi_fh_vers;
   /// };
~~~
{: #fig-ffv2_file_info4 title="The ffv2_file_info4" }

Each ffv2_file_info4 entry associates ffv2fi_fh_vers with
ffv2fi_stateid, as shown in {{fig-ffv2_file_info4}}. Different
filehandles for a data server can therefore use different stateids.

For an unavailable entry, {{sec-unavailable-shards}} requires an
anonymous stateid. For a usable entry, the stateid value depends on
the coupling mode advertised for the corresponding
(ffv2dv_version, ffv2dv_minorversion, ffv2dv_coupling) tuple
(see {{sec-ff_device_addr4}}):

- If ffv2dv_coupling for this entry equals
  FFV2_COUPLING_SYNTHETIC_UIDS (loose coupling), ffv2fi_stateid
  MUST be the anonymous stateid; the client authenticates to
  the data server via the synthetic ffv2ds_user / ffv2ds_group
  ({{sec-Fencing-Clients}}) rather than by presenting a
  meaningful stateid.
- If ffv2dv_coupling for this entry has the
  FFV2_COUPLING_TRUSTED_STATEID flag set, ffv2fi_stateid MUST
  be the independently registered trusted stateid for the request's
  authorizing identity, filehandle, and iomode. The common layout
  stateid is used only for layout management. Data admission follows
  {{sec-tight-coupling-control}}.
- If ffv2dv_coupling for this entry has only
  FFV2_COUPLING_TIGHTLY_COUPLED set (a back-end control
  protocol other than trusted stateid, with no TRUST_STATEID
  support advertised), ffv2fi_stateid carries whatever
  stateid the deployment's back-end control protocol expects
  the client to present; this document does not further
  specify that value.

Because ffv2ds_file_info<> has one element per
(version, minorversion, coupling) tuple advertised on the
data server (parallel to ffv2da_versions<>), a single data
server that exposes both loose and tight combinations
carries multiple ffv2_file_info4 entries with different
stateid values.  The client selects one tuple to use for
I/O; it presents that tuple's stateid on subsequent CHUNK
operations.

## ffv2_ds_flags4 {#sec-ffv2_ds_flags4}

~~~ xdr
   /// const FFV2_DS_FLAGS_ACTIVE        = 0x00000001;
   /// const FFV2_DS_FLAGS_PARITY        = 0x00000004;
   /// const FFV2_DS_FLAGS_REPAIR        = 0x00000008;
   /// const FFV2_DS_FLAGS_PROXY         = 0x00000010;
   /// const FFV2_DS_FLAGS_UNAVAILABLE   = 0x00000020;
   /// typedef uint32_t            ffv2_ds_flags4;
~~~
{: #fig-ffv2_ds_flags4 title="The ffv2_ds_flags4" }

The ffv2_ds_flags4 (in {{fig-ffv2_ds_flags4}}) flags detail the
state of the data servers.  With erasure coding algorithms,
there are both Systematic and Non-Systematic approaches.  In
the Systematic approach, the bits for integrity are placed
amongst the resulting transformed chunk.  Such an
implementation would typically see FFV2_DS_FLAGS_ACTIVE data
servers with FFV2_DS_FLAGS_REPAIR entries added by the
metadata server when a failed ACTIVE has been replaced.

With the Non-Systematic approach, the data and integrity live
on different data servers.  Such an implementation would
typically see FFV2_DS_FLAGS_ACTIVE and FFV2_DS_FLAGS_PARITY
data servers, again with FFV2_DS_FLAGS_REPAIR entries appearing
as needed.

The FFV2_DS_FLAGS_REPAIR flag informs the client that the
indicated data server is a replacement for a previously failed
ACTIVE data server, whose content has been (or is being)
reconstructed from the surviving shards of the mirror set.
Its payload was placed there by a repair actor executing the
flow in {{Section 4.4 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} rather than directly by the
original writer.  The flag is the client's indication that
reads from this data server return erasure-decoded content
rather than content produced by the original write.

Clients that rely on write-provenance information (for example,
deployments that track which client wrote which generation)
SHOULD be aware of the REPAIR flag so they do not treat the
reconstructed payload as if it had been written directly by the
cg_client_id recorded in the chunk_guard4; the guard values
still match across the mirror set by construction, but the
physical write path differs.

Over the lifetime of a file, a single data server MAY transition
ACTIVE -> REPAIR (on replacement) or REPAIR -> ACTIVE (once the
metadata server has accepted the reconstructed content as
authoritative and the fail-over is complete); the metadata
server reflects the current flag set in the next layout it
returns.

The following paragraphs describe the mechanics of these
transitions.  The client is not the driver in either
direction; both are metadata-server-initiated changes that a
client observes only by refreshing its layout.

ACTIVE -> REPAIR:
:  Triggered when a client (or the metadata server itself,
   via scrub) reports a failure via LAYOUTERROR against a
   particular shard.  The metadata server picks a target for
   the reconstructed content -- either an existing
   FFV2_DS_FLAGS_REPAIR-flagged entry already in the layout,
   or a fresh data server drawn from an out-of-band
   deployment pool that the metadata server adds to the
   layout with FFV2_DS_FLAGS_REPAIR set -- and initiates the
   client-driven repair flow at {{Section 4.4 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}.
   Once the reconstructed shard is written and the
   metadata server has accepted it (via CHUNK_REPAIRED),
   the metadata server updates the affected layout to
   remove the failed entry and mark the target entry as
   FFV2_DS_FLAGS_REPAIR.  The metadata server SHOULD then
   issue CB_LAYOUTRECALL against any client that holds an
   outstanding layout for the affected file, so those
   clients refresh via a subsequent LAYOUTGET and observe
   the updated flag set.  Clients that never issued
   LAYOUTGET during the incident window observe the new
   layout on first fetch.

REPAIR -> ACTIVE:
:  Triggered when the metadata server confirms the
   reconstructed content has been durably committed and
   the replaced data server is not returning.  This is a
   metadata-server-internal state change; no client-visible
   operations are required for the transition itself.  The
   flag update is reflected in the next layout the metadata
   server hands out (either the layout returned to the next
   LAYOUTGET, or the layout delivered after a CB_LAYOUTRECALL
   that the metadata server MAY issue to accelerate the
   transition).

Both transitions preserve the mirror set's array indexing:
the shard formerly held by the failed entry lives at the
same array position in the layout, under the REPAIR-flagged
entry.  A client reads by array position; the flag informs
the client of the read's provenance (originally written vs
reconstructed) but does not change the shard-index
addressing.  A client MUST NOT infer that a REPAIR-flagged
entry serves a different shard than the ACTIVE entry it
replaced.

If the same payload identifier appears at the same shard
position across an ACTIVE entry (about to be retired) and a
REPAIR entry (being promoted) during a transition window,
the two entries are guaranteed to carry identical chunk
contents (the reconstructed content matches the original by
the erasure-coding correctness invariant, and the checksum
verifies).  There is no client-driven failover to a passive
data server; a client that observes a CHUNK_WRITE failure
against an ACTIVE MUST report the failure via LAYOUTERROR
and rely on the metadata-server-initiated repair flow above
to promote a replacement.

The FFV2_DS_FLAGS_PROXY flag identifies a data-server entry
that names a proxy server rather than a real storage device.
A client whose local encoding capabilities cannot cover the
file's mirror set receives a layout in which one or more
mirror entries have FFV2_DS_FLAGS_PROXY set on their
ffv2_data_server4; the client directs I/O for that mirror
to the proxy, which translates on behalf of the client.  The
proxy server protocol itself is specified in the proxy server
document; this document defines only the layout flag (this bit)
that lets the metadata server mark a data-server entry as
proxy-mediated.

### Unavailable Shard Positions {#sec-unavailable-shards}

FFV2_DS_FLAGS_UNAVAILABLE marks a shard position that the client
cannot use in this layout view. It takes precedence over ACTIVE,
PARITY, REPAIR, and PROXY for I/O selection. The client MUST NOT
send data I/O to it, query it for chunk state, or count it as a
successful participant. Its position and encoding role remain fixed.
The flag is selected only for clients that negotiated the trusted
stateid feature in {{sec-tight-coupling-probe}}; a metadata server
MUST NOT return it to other clients.

An erasure-coded stripe retains all k+m entries, including unavailable
positions, and its original encoding parameters. The metadata server
MUST return at least k usable positions per stripe that also satisfy
the encoding's reconstruction criterion. The client reconstructs reads from available positions and retains their original
shard indices. It MUST NOT compact the array or change the coding
matrix because a position is unavailable. PASSTHROUGH and REPLICATED
mirrors require their complete stripe coverage; an unusable such
mirror is omitted rather than shortened.

An unavailable entry's file-info stateids MUST be anonymous. A
filehandle not yet obtained can be empty only in such an entry.
These fields authorize no access. Other structural constraints,
including file-info/version-array alignment, remain applicable.
Device eligibility requirements apply to usable positions; unavailable
positions are not advertised as data access endpoints. Clients need
not resolve their device information before using available positions.
A later LAYOUTGET can make a position usable only after its data and
authorization satisfy the grant rules.

### Shared Write Membership {#sec-write-membership}

For overlapping write coverage, the metadata server MUST establish
one participating mirror/stripe configuration and one active member
set per stripe, shared by every concurrent ordinary RW grant.
Each set satisfies the reconstruction criterion and the metadata
server's durability policy, with at least k members.
Every member of that set is usable in each RW grant. A new identity
can join that set through independent successful registrations.
A registration failure does not let one writer choose a different
set locally. READ grants can use a sufficient subset of the active
set; they cannot use stale excluded positions.

Before changing participating mirrors, stripe coverage, or an active
member set, the metadata server MUST withdraw and drain old RW grants
across the affected coverage, settle or repair outstanding cohorts,
and exclude reads from stale removed mirrors or members. Omitting a
complete mirror is such a change, including for PASSTHROUGH or
REPLICATED data. Each coupling model's fencing mechanism applies.
It MUST apply the ordinary recall and whole-file grant barriers in
{{sec-tight-coupling-revocation}} and {{sec-v2-trusted-stateids}}.
An excluded position cannot rejoin until its contents are repaired
and the new membership and grants are established. These barriers
apply to membership changes, not to ordinary concurrent identity
grants using the same active set.

A selected repair actor can receive a separate grant for an excluded
repair target under {{Section 4.4 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}. That grant is used only
for the designated repair and does not promote the target into ordinary
membership. Chunk locks and escrow coordinate its access with live I/O.

The client encodes using the full unchanged k+m parameters but sends
write phases only to the active members advertised as usable. Every
such member MUST complete the existing cohort, CAS, finalization,
and durability steps before the client reports success. Positions outside the participating set count neither as successful
acknowledgments nor as CAS votes. This changes the participating set, not the completion rules
for its members. A new failure among active members follows normal
error recovery; the client cannot silently shrink the write set.
In the client chunk lifecycle, all participating data servers means
these advertised active sets. Revocation, drain, and repair still
cover any excluded member retaining old authorization or chunk state.

## ffv2_data_server4

~~~ xdr
   /// struct ffv2_data_server4 {
   ///     deviceid4               ffv2ds_deviceid;
   ///     uint32_t                ffv2ds_efficiency;
   ///     ffv2_file_info4         ffv2ds_file_info<>;
   ///     fattr4_owner            ffv2ds_user;
   ///     fattr4_owner_group      ffv2ds_group;
   ///     ffv2_ds_flags4          ffv2ds_flags;
   /// };
~~~
{: #fig-ffv2_data_server4 title="The ffv2_data_server4" }

The ffv2_data_server4 (in {{fig-ffv2_data_server4}}) describes a data
file and how to access it via the different NFS protocols.

- ffv2ds_deviceid is the opaque deviceid4 value used with
  GETDEVICEINFO to obtain the address and protocol capabilities
  specified in {{sec-ff_device_addr4}}. Its scope and lifetime
  follow the pNFS device-ID rules in {{Section 12.2.10 of RFC8881}}.
- ffv2ds_efficiency is the metadata-server-assigned mirror
  ranking used for read-mirror selection
  ({{sec-select-mirror}}).
- ffv2ds_file_info<> pairs a filehandle and a stateid for
  each (version, minorversion, coupling) tuple the layout
  advertises on this data server (see {{sec-ff_device_addr4}}
  and the discussion at ffv2_file_info4 above for the
  stateid-value rules per coupling mode).
- ffv2ds_user and ffv2ds_group are the synthetic uid/gid the
  client presents in the RPC credentials to the data server
  under loose coupling (see {{sec-Fencing-Clients}}).  They
  are present in every ffv2_data_server4 regardless of the
  coupling advertised on this data server, because the
  underlying file on the data server has a single uid/gid
  irrespective of which NFS protocol combination the client
  uses to reach it.  If ffv2dv_coupling for the tuple the
  client selects has any tight coupling flag set
  (FFV2_COUPLING_TIGHTLY_COUPLED or
  FFV2_COUPLING_TRUSTED_STATEID), the client MUST ignore
  ffv2ds_user and ffv2ds_group; the data server authorizes
  the write via the trusted stateid table or the back-end
  control protocol instead of via the synthetic uid.  If the
  client selects a tuple with ffv2dv_coupling =
  FFV2_COUPLING_SYNTHETIC_UIDS, the client MUST present
  ffv2ds_user and ffv2ds_group in the RPC credentials.
- ffv2ds_flags carries the ffv2_ds_flags4 state (ACTIVE,
  PARITY, REPAIR, PROXY; see {{sec-ffv2_ds_flags4}}).

## ffv2_data_protection4

~~~ xdr
   /// struct ffv2_data_protection4 {
   ///     uint32_t ffv2dp_data;    /* data shards (k) */
   ///     uint32_t ffv2dp_parity;  /* parity shards (m) */
   /// };
~~~
{: #fig-ffv2_data_protection4 title="The ffv2_data_protection4" }

The ffv2_data_protection4 (in {{fig-ffv2_data_protection4}}) describes
the data protection geometry as a pair of counts, ffv2dp_data and
ffv2dp_parity. Their interpretation depends on the encoding type,
as specified below. For erasure coding they are the data shard count
k and parity shard count m. The structure is used in both layout
hints and layout responses; it does not specify a mirror's stripe
count.

| Encoding | ffv2dp_data | ffv2dp_parity | Copies or Shards | Description |
|---
| PASSTHROUGH (3-way) | 1 | 2 | 3 copies | 3 unencoded mirror copies |
| REPLICATED (3-way) | 3 | 0 | 3 copies | 3 chunked mirror copies |
| RS Vandermonde 4+2 | 4 | 2 | 6 shards | Tolerates 2 shard losses |
| Mojette-sys 8+2 | 8 | 2 | 10 shards | Tolerates 2 shard losses |
{: #fig-protection-examples title="Example data protection configurations" }

A single structure serves mirroring and erasure coding. The encoding
type ({{fig-ffv2_encoding_type4}}) determines the meaning of the counts;
ffv2m_stripes separately describes placement within a mirror.

For an erasure-coded stripe, the number of shard positions is
ffv2dp_data + ffv2dp_parity. Its storage overhead is
ffv2dp_parity / ffv2dp_data (e.g., 50% for 4+2, 25% for 8+2).
For REPLICATED, N copies require N times the payload storage.

## ffv2_encoding_type_data4

~~~ xdr
   /// union ffv2_encoding_type_data4 switch
   ///         (ffv2_encoding_type4 ffv2etd_encoding) {
   ///     case FFV2_ENCODING_PASSTHROUGH:
   ///         ffv2_data_protection4   ffv2etd_protection;
   ///     case FFV2_ENCODING_REPLICATED:
   ///         ffv2_data_protection4   ffv2etd_protection;
   ///     default:
   ///         ffv2_data_protection4   ffv2etd_protection;
   /// };
~~~
{: #fig-ffv2_coding_type_data4 title="The ffv2_encoding_type_data4" }

The ffv2_encoding_type_data4 (in {{fig-ffv2_coding_type_data4}})
describes the data protection geometry for the layout.  All
encoding types carry an ffv2_data_protection4
({{fig-ffv2_data_protection4}}) specifying the number of data and
parity shards.  The encoding type enum determines how the shards
are encoded; the protection structure determines how many shards
there are.

Although every arm of the union currently carries the same
type, the union form is intentional.  Future revisions of this
specification may assign distinct arm types to specific coding
types; using a union now avoids an incompatible change to the
XDR at that time.

The (data, parity) tuple is interpreted per encoding type:

-  FFV2_ENCODING_PASSTHROUGH preserves the flexible file v1 layout-style notation
   for backward compatibility: ffv2dp_data is 1 and ffv2dp_parity is
   the number of additional copies (e.g., ffv2dp_parity=2 for
   3-way mirroring).  The "1" data carrier is the file as
   stored; the ffv2dp_parity additional copies are the flexible file v1 layout
   mirror replicas.

-  FFV2_ENCODING_REPLICATED uses the N + 0 notation: ffv2dp_data is
   the number of replicas (e.g., ffv2dp_data=3 for 3-way
   mirroring) and ffv2dp_parity MUST be 0.  Every replica is a
   full, independent data carrier; mirroring carries no
   parity reconstruction.
   This count describes replica multiplicity, not the number of
   stripes or data servers within an individual mirror; see
   {{sec-ffv2-replicated-binding}}.

-  Erasure encoding types (FFV2_ENCODING_RS_VANDERMONDE,
   FFV2_ENCODING_MOJETTE_SYSTEMATIC,
   FFV2_ENCODING_MOJETTE_NON_SYSTEMATIC, and any future types
   subsequently registered in the encoding registry in {{Section 6 of I-D.haynes-nfsv4-flexfiles-v2-encoding-registry}}) use ffv2dp_data >= 2 and ffv2dp_parity >= 1.

## ffv2_stripes4

~~~ xdr
   /// enum ffv2_striping4 {
   ///     FFV2_STRIPING_NONE = 0,
   ///     FFV2_STRIPING_SPARSE = 1,
   ///     FFV2_STRIPING_DENSE = 2
   /// };
   ///
   /// struct ffv2_stripes4 {
   ///         ffv2_data_server4       ffv2s_data_servers<>;
   /// };
~~~
{: #fig-ffv2_stripes4 title="The ffv2_stripes4 structure"}

Each stripe contains a set of data servers in ffv2s_data_servers.
If the stripe is part of a ffv2_encoding_type_data4 of
FFV2_ENCODING_PASSTHROUGH or FFV2_ENCODING_REPLICATED, then the
length of ffv2s_data_servers MUST be 1: under both encoding
types each stripe's data lives on a single data server, with
replica multiplicity expressed in ffv2l_mirrors rather than in
ffv2s_data_servers.

ffv2_stripes4 has no direct counterpart in {{RFC8435}}.  In
the flexible file v1 layout, a mirror's data servers are
listed directly on the mirror (via ffm_data_servers<> on
ff_mirror4).  The flexible file v2 layout introduces this
intermediate stripes level so a single mirror MAY carry
multiple stripe groups, and pushes the striping-mode metadata
(ffv2m_striping, ffv2m_striping_unit_size) down onto the mirror
(see {{sec-ffv2-mirror4}}) rather than onto the layout as
{{RFC8435}} does with the layout-level ffl_stripe_unit.  The ffv2_striping4 values FFV2_STRIPING_NONE, FFV2_STRIPING_SPARSE,
and FFV2_STRIPING_DENSE and their logical-to-physical offset
mappings are defined in {{sec-striping}}. Each mirror selects its
own striping mode and stripe-unit size.

## ffv2_mirror4 {#sec-ffv2-mirror4}

~~~ xdr
   /// struct ffv2_mirror4 {
   ///         ffv2_encoding_type_data4  ffv2m_encoding_type_data;
   ///         ffv2_striping4            ffv2m_striping;
   ///         uint32_t                  ffv2m_striping_unit_size;
   ///         uint32_t                  ffv2m_client_id;
   ///         checksum_algorithm4       ffv2m_checksum_algorithm;
   ///         ffv2_stripes4             ffv2m_stripes<>;
   /// };
~~~
{: #fig-ffv2_mirror4 title="The ffv2_mirror4" }

The ffv2_mirror4 (in {{fig-ffv2_mirror4}}) is the flexible
file v2 layout counterpart to ff_mirror4 in {{RFC8435}}.  The
flexible file v2 layout is a semantic superset of the flexible
file v1 layout: any ff_mirror4 can be re-expressed as an
ffv2_mirror4 by setting
ffv2m_encoding_type_data = FFV2_ENCODING_PASSTHROUGH,
ffv2m_striping and ffv2m_striping_unit_size to the flexible
file v1 layout's layout-level values, ffv2m_checksum_algorithm
to CHECKSUM_ALG_NONE, and wrapping the flexible file v1
layout's ffm_data_servers<> in a single-element
ffv2m_stripes<>.  The reverse does not hold: ffv2_mirror4
instances whose ffv2m_encoding_type_data is anything other than
FFV2_ENCODING_PASSTHROUGH have no ff_mirror4 representation.

Relative to ff_mirror4, ffv2_mirror4 adds the following
per-mirror fields:

- ffv2m_encoding_type_data: per-mirror encoding type choice
  (see {{fig-ffv2_encoding_type4}}).  This enables a single
  layout to carry mirrors under different encodings
  (e.g., a PASSTHROUGH mirror alongside a Reed-Solomon
  mirror over the same file; see {{fig-example_mixing}}) --
  the transition-window and per-mirror-optimization patterns
  that motivated the flexible file v2 layout.
- ffv2m_striping and ffv2m_striping_unit_size: pull the
  striping-mode decision from the layout level down to the
  mirror level.  The flexible file v1 layout's
  ffl_stripe_unit is layout-wide; in the flexible file v2
  layout different mirrors of the same file MAY use different
  striping configurations.
- ffv2m_client_id: writer identity for chunk_guard4 CAS (see
  {{Section 10.2 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}).  No flexible file v1 layout
  counterpart; introduced for the CHUNK operation set that
  the flexible file v2 layout adds.
- ffv2m_checksum_algorithm: per-mirror integrity-checksum
  algorithm.  No flexible file v1 layout counterpart;
  introduced for the per-chunk checksum integrity the
  flexible file v2 layout adds.
- ffv2m_stripes<>: replaces the flexible file v1 layout's
  flat ffm_data_servers<>
  with an array of ffv2_stripes4 (see {{fig-ffv2_stripes4}}),
  allowing a single mirror to carry multiple stripe groups.

The ffv2m_checksum_algorithm field names the checksum
algorithm the client MUST use when computing
cwa_checksums on CHUNK_WRITE and cwra_checksums on
CHUNK_WRITE_REPAIR, and the algorithm the client MUST
expect in cr_checksum on CHUNK_READ responses, for chunks
in this mirror.  The metadata server picks the algorithm
at LAYOUTGET time; the value is one of the registered
checksum_algorithm4 codes (see {{Section 10.7 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}).
Different mirrors of the same file MAY name different
checksum algorithms, supporting transition cases where one
mirror is being migrated to a stronger algorithm while
others retain the previous algorithm.

A client that does not implement the algorithm named in
ffv2m_checksum_algorithm MUST return the layout with
NFS4ERR_LAYOUT_CHECKSUM_NOT_SUPPORTED; the metadata
server may then issue a new layout naming a different
algorithm the client supports, or deny the layout request.

The ffv2m_client_id is a metadata-server-assigned 32-bit writer
identity. A client uses it in new chunk_guard4 values and the compact
writer fields of CHUNK operations. It does not derive the value by
folding the 64-bit NFSv4 clientid4.

For trusted coupling, this value is the client tag registered by
{{sec-v2-trusted-stateids}}. It is unique to one target client in the
issuer's live grant namespace, across files and authorizing identities.
READ grants also retain that binding. A metadata server can recover
assignments after restart or withdraw and drain old grants before
reassigning them. Reclaim does not silently change a live grant's tag.

For loose coupling, the metadata server assigns distinct writer
identifiers to concurrent writers of a file. Clients MUST use their
assigned identifiers, but the anonymous stateid does not provide an
authenticated writer binding. The data server checks synthetic
credentials, file permissions, owner/guard consistency, and the
originating context specified in {{Section 6.9 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}.
A writer identifier is not an authorization credential. The metadata
server MUST NOT reassign an identifier while its private generations
or custody remain unsettled.

For backend-only coupling, the backend protocol supplies equivalent
writer-identity validation. Its allocation scope can be per file or
layout, provided concurrent writers on the same file remain distinct.
The numeric value does not select a contention winner; chunk CAS and
rollback rules in {{Section 10.2 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} govern convergence.

The ffv2m_encoding_type_data is which encoding type is used
by the mirror.

The ffv2m_striping selects the striping method used by the
mirror.  The three permissible values are FFV2_STRIPING_NONE
(the mirror is not striped), FFV2_STRIPING_SPARSE (stripe units
are mapped to the same physical offset on every data server,
leaving holes), and FFV2_STRIPING_DENSE (stripe units are
packed contiguously on each data server without holes).  See
{{sec-striping}} for the mapping math for each option.

The ffv2m_striping_unit_size is the stripe unit size used
by the mirror.  The minimum stripe unit size is 64 bytes.  If
the value of ffv2m_striping is FFV2_STRIPING_NONE, then the value
of ffv2m_striping_unit_size MUST be 1.

The ffv2m_stripes is the array of stripes for the mirror; the
length of the array is the stripe count.  If there is no
striping or the ffv2m_encoding_type_data is FFV2_ENCODING_PASSTHROUGH,
then the length of ffv2m_stripes MUST be 1.  Under
FFV2_ENCODING_REPLICATED the file MAY be striped within each
replica; the constraint that ffv2s_data_servers length is 1
still applies, but ffv2m_stripes can carry multiple stripes.

## ffv2_layout4

~~~ xdr
   /// struct ffv2_layout4 {
   ///     ffv2_mirror4            ffv2l_mirrors<>;
   ///     ffv2_flags4             ffv2l_flags;
   ///     uint32_t                ffv2l_stats_collect_hint;
   /// };
~~~
{: #fig-ffv2_layout4 title="The ffv2_layout4" }

The ffv2_layout4 (in {{fig-ffv2_layout4}}) describes the Flexible
File Layout Version 2.

The ffv2l_mirrors field is the array of mirrored storage devices that
provide the storage for the current stripe; see {{fig-parallel-filesystem}}.

The ffv2l_stats_collect_hint field provides a hint to the client on
how often the server wants it to report LAYOUTSTATS for a file.
The time is in seconds.

~~~
                +-----------+
                |           |
                |           |
                |   File    |
                |           |
                |           |
                +-----+-----+
                      |
     +-------------+-----+----------------+
     |                   |                |
+----+-----+       +-----+----+       +---+----------+
| Mirror 1 |       | Mirror 2 |       | Mirror 3     |
| MIRRORED |       | MIRRORED |       | REED_SOLOMON |
+----+-----+       +-----+----+       +---+----------+
     |                   |                |
     |                   |                |
+-----------+      +-----------+      +-----------+
|+-----------+     | Stripe 1  |      |+-----------+
+| Stripe N  |     +-----------+      +| Stripe N  |
 +-----------+           |             +-----------+
     |                   |                |
     |                   |                |
+-----------+      +-----------+      +-----------+
| Storage   |      | Storage   |      |+-----------+
| Device    |      | Device    |      ||+-----------+
+-----------+      +-----------+      +||  Storage  |
                                       +|  Devices  |
                                        +-----------+
~~~
{: #fig-parallel-filesystem title="The Relationship between Metadata Server and Data Servers"}

As shown in {{fig-parallel-filesystem}} if the ffv2m_encoding_type_data
is FFV2_ENCODING_PASSTHROUGH or FFV2_ENCODING_REPLICATED, then each
of the stripes MUST only have 1 storage device.  I.e., the length
of ffv2s_data_servers MUST be 1.  The erasure-coding encoding types
distribute shards across multiple storage devices and so carry
multiple entries in ffv2s_data_servers.

The abstraction here is that for FFV2_ENCODING_PASSTHROUGH and
FFV2_ENCODING_REPLICATED, each stripe describes exactly one data
server.  And for the erasure-coded encoding types, each of the
stripes describes a set of data servers to which the shards are
distributed.  Further, the payload length can be different per
stripe.

## ffv2_layouthint4 {#sec-ffv2-layouthint}

~~~ xdr
   /// struct ffv2_layouthint4 {
   ///     ffv2_encoding_type4       ffv2lh_supported_types<>;
   ///     ffv2_data_protection4   ffv2lh_preferred_protection;
   ///     uint32_t                ffv2lh_stripe_unit;
   ///     uint64_t                ffv2lh_expected_file_size;
   /// };
~~~
{: #fig-ffv2_layouthint4 title="The ffv2_layouthint4" }

The ffv2_layouthint4 (in {{fig-ffv2_layouthint4}}) describes the
layout_hint (see {{Section 5.12.4 of RFC8881}}) that the client can
provide to the metadata server.

The client provides four hints.  All four are advisory; the
metadata server MAY honor any subset and MAY override any of
them per administrative policy.

ffv2lh_supported_types

:  An ordered list of encoding types the client supports,
with the most preferred type first.  The server SHOULD select a type
from this list but MAY choose any type it supports.  If the server
does not support any of the listed types, it returns
NFS4ERR_ENCODING_NOT_SUPPORTED, and the client can retry
with a different list to discover the overlapping set.

ffv2lh_preferred_protection

:  The client's preferred data protection geometry as a
(ffv2dp_data, ffv2dp_parity) pair.  The server SHOULD honor this hint but
MAY override it based on server-side policy.  A server that manages
data protection via administrative policy (e.g., per-directory or
per-export objectives) will typically ignore this hint and return the
geometry dictated by policy.

ffv2lh_stripe_unit

:  The client's preferred stripe unit size in bytes.  A value of
zero means "no hint" -- the metadata server selects a stripe unit
from policy or from file history.  When the value is non-zero,
the metadata server SHOULD use it as the per-mirror stripe unit
when policy permits.  The metadata server MAY round to a
server-supported alignment.  The metadata server MAY return
NFS4ERR_INVAL when a non-zero value is below an
implementation-defined floor or above an implementation-defined
ceiling.  The hint SHOULD be a power of two.

ffv2lh_expected_file_size

:  The client's hint at the file's eventual size in bytes.  A
value of zero means "no hint."  When the value is non-zero, the
metadata server MAY use it to decide whether to issue a striped
layout (typically for files large enough that striping pays for
itself) versus a non-striped layout (typically for files
expected to remain small).  The hint applies to the layout
being requested and has no retroactive effect on layouts
already issued.  The hint is never required to be accurate; a
file is free to grow beyond its hint without protocol penalty,
and the metadata server is free to ignore the hint.

The stripe_unit and expected_file_size hints are most useful at
the LAYOUTGET that follows file creation, when the file is at
size zero and the metadata server has no usage history to drive
its own striping decision.  On a LAYOUTGET against an
already-grown file, the metadata server SHOULD ignore both
hints and use the file's actual size and access history.

For example, a client that prefers Mojette systematic with 8+2
protection, 1 MiB stripe units, and is creating a file expected
to grow to 16 GiB would send:

~~~
ffv2lh_supported_types = { FFV2_ENCODING_PASSTHROUGH,
                         FFV2_ENCODING_REPLICATED,
                         FFV2_ENCODING_MOJETTE_SYSTEMATIC,
                         FFV2_ENCODING_RS_VANDERMONDE }
ffv2lh_preferred_protection = { ffv2dp_data = 8, ffv2dp_parity = 2 }
ffv2lh_stripe_unit          = 1048576
ffv2lh_expected_file_size   = 17179869184
~~~

A server with a policy of RS 4+2 for this directory would ignore
both encoding hints and return a layout with
FFV2_ENCODING_RS_VANDERMONDE and (ffv2dp_data=4, ffv2dp_parity=2).  A
server without erasure coding might return FFV2_ENCODING_REPLICATED
with (ffv2dp_data=3, ffv2dp_parity=0) for 3-way mirroring with
per-chunk integrity, or FFV2_ENCODING_PASSTHROUGH with
(ffv2dp_data=1, ffv2dp_parity=2) for 3-way flexible file v1 layout-compatible
mirroring without per-chunk integrity.

A server may also use ffv2lh_expected_file_size as a striping
gate: a deployment that wants to avoid the runway and bookkeeping
overhead of striping small files (which dominate file-count even
when they do not dominate byte count) can use a single-mirror
non-striped layout for any LAYOUTGET whose hint is below a
configured threshold, and a striped layout above it.  Without
the hint the metadata server must either always stripe, never
stripe, or rely on observing the file's growth -- which is
exactly the friction the hint exists to remove.

### Encoding Negotiation {#sec-encoding-negotiation}

Because the encoding type registry is expected to grow over time
(new erasure encoding types are added, older ones fall out of favor,
vendors register private codes; see {{iana-considerations}}),
neither clients nor metadata servers are required to implement
every registered encoding.  The protocol negotiates encoding
capabilities via ffv2_layouthint4:

Client-side advertisement:
:  A client that wishes to influence encoding selection SHOULD
   send the set of encodings it actually implements in
   ffv2lh_supported_types.  A client MUST NOT claim support for
   an encoding it cannot encode or decode: a false advertisement
   produces silent data unavailability when the resulting layout
   is issued.

Metadata-server selection at file creation:
:  When the LAYOUTGET is against a newly-created file (the file
   has no committed data yet), the metadata server has real
   discretion.  It SHOULD select an encoding from the client's
   ffv2lh_supported_types list when the server's policy permits.
   The server MAY override the hint when its policy dictates a
   specific encoding (for example, per-export objectives); in that
   case the server issues a layout with the policy-dictated
   encoding and the client MUST either honor it or fail its I/O
   with NFS4ERR_ENCODING_NOT_SUPPORTED.

Metadata-server selection for an existing file:
:  When the LAYOUTGET is against a file that already has
   committed data on the data servers, the file's encoding is
   fixed by the bytes already written; the metadata server does
   not choose an encoding at layout-issue time.  Re-encoding an
   existing file is a separate operation (see the
   heterogeneous mirror set primitive in
   {{sec-heterogeneous-mirrors}} and the migration paths in the
   proxy server document), not a consequence of a LAYOUTGET hint.  In this case
   ffv2lh_supported_types is not a selection input; it is an
   admissibility check.  The metadata server issues a layout
   with the file's actual encoding and evaluates whether the
   client can consume it:

   - If the file's encoding is in the client's
     ffv2lh_supported_types list, the metadata server issues
     the layout normally.
   - If it is not, the metadata server takes one of the
     fallback actions enumerated in "Fallback when no overlap
     exists" below (return NFS4ERR_ENCODING_NOT_SUPPORTED,
     route I/O through the metadata server, or route through
     a translating proxy server).

Fallback when no overlap exists:
:  If the server's policy cannot be satisfied by any encoding the
   client supports, the metadata server has three options:

   1.  Return NFS4ERR_ENCODING_NOT_SUPPORTED on the LAYOUTGET.
       The client MAY retry with a different (possibly empty)
       ffv2lh_supported_types list to learn the server's encoding
       repertoire through the errors returned.

   2.  Route ordinary NFS I/O through the metadata server. For
       a chunked encoding, this option requires an established
       translating proxy route for the affected file and range
       under {{sec-io-error-retry-chunked}}; the metadata server
       does not acquire that capability by clearing
       FFV2_FLAGS_NO_IO_THRU_MDS. Without that route, this option
       is unavailable. When available, it serializes the client's
       I/O through the metadata-server endpoint.

   3.  Route the client through a translating proxy that
       understands both the file's native encoding and an encoding
       the client does support.  The metadata server issues a layout with
       the proxy's data-server entry carrying
       FFV2_DS_FLAGS_PROXY and a coding_type the client does
       support (typically FFV2_ENCODING_REPLICATED for a minimal
       NFSv4.2 client, or FFV2_ENCODING_PASSTHROUGH / a flat
       NFSv3 view for an NFSv3 client).  The proxy encodes
       and decodes on the fly
       against the real data servers.  This preserves parallel I/O
       for the encoding-ignorant client that the metadata-server I/O
       fallback loses.  The proxy registration, directive, and
       credential-forwarding rules are defined in the proxy server
       document; this document defines only the layout flag
       (FFV2_DS_FLAGS_PROXY in
       {{sec-ffv2_ds_flags4}}) that makes the proxy visible to
       the client.

   Options (1), (2), and (3) are not mutually exclusive: a
   given deployment MAY implement any combination.  A
   deployment that supports (3) covers all the clients that
   (1) and (2) would cover and additionally preserves parallel
   I/O for encoding-ignorant clients.

Runtime encoding change:
:  If a metadata server changes its encoding policy after layouts
   have been issued (for example, a deployment upgrade that
   retires an older encoding), the metadata server MUST recall the
   affected layouts via CB_LAYOUTRECALL and may re-issue new
   layouts with the new encoding.  Clients that do not support the
   new encoding LAYOUTRETURN with NFS4ERR_ENCODING_NOT_SUPPORTED,
   and the server either grants a layout using a mutually-supported encoding or the client falls back to I/O via the
   metadata server.

Encoding negotiation does not require a separate capability bit at
EXCHANGE_ID. Authorization feature negotiation in
{{sec-tight-coupling-probe}} is independent of encoding selection.  ffv2_layouthint4 already provides
per-request negotiation; adding a session-level
capability set would duplicate it and would complicate encoding
upgrades without additional value, because a client that
genuinely upgrades its encoding set at runtime can simply update
the ffv2lh_supported_types on its next LAYOUTGET.

Note: In {{fig-ffv2_layout4}} ffv2_encoding_type_data4 is an enumerated
union with the payload of each arm being defined by the protection
type. ffv2m_client_id tells the client which id to use when interacting
with the data servers.

The ffv2_layout4 structure (see {{fig-ffv2_layout4}}) specifies a layout
in that portion of the data file described in the current layout
segment.  It is either a single instance or a set of mirrored copies
of that portion of the data file.  When mirroring is in effect, it
protects against loss of data in layout segments.

While not explicitly shown in {{fig-ffv2_layout4}}, each layout4
element returned in the logr_layout array of LAYOUTGET4res (see
{{Section 18.43.2 of RFC8881}}) describes a layout segment.  Hence,
each ffv2_layout4 also describes a layout segment.  It is possible
that the file is concatenated from more than one layout segment.
Each layout segment MAY represent different striping parameters.

The ffv2m_striping_unit_size field (inside each ffv2_mirror4) is
the stripe unit size in use for that mirror.  The stripe width
W is given by the number of elements in ffv2s_data_servers
within each ffv2_stripes4 (the count of data servers over which
each stripe is spread).  If ffv2m_striping is FFV2_STRIPING_NONE
the mirror is unstriped and ffv2m_striping_unit_size MUST be 1
(matching the FFV2_STRIPING_NONE rule in {{sec-ffv2-mirror4}}
and {{sec-striping}}); when ffv2m_striping is
FFV2_STRIPING_SPARSE or FFV2_STRIPING_DENSE the field carries
the stripe unit size in bytes with a minimum of 64.  The
mapping scheme (sparse or dense) is selected per mirror by
ffv2m_striping and is detailed in {{sec-striping}}.

Stripe unit size and stripe count MAY differ between mirrors in
the same layout segment. The stripe count is the length of
ffv2m_stripes; the protection counts do not determine it. Mirrors
of different encoding types (see {{sec-heterogeneous-mirrors}})
need not have matching protection structures. Each mirror is
self-consistent internally; cross-mirror coherence is at the byte
level (every mirror represents the same file bytes), not at the
stripe-geometry level.

The ffv2l_mirrors field represents an array of state information for
each mirrored copy of the current layout segment.  Each element is
described by a ffv2_mirror4 type.

ffv2ds_deviceid provides the deviceid of the storage device holding
the data file.

ffv2ds_file_info is an array of ffv2_file_info4 structures, each
pairing a filehandle (ffv2fi_fh_vers) with a stateid (ffv2fi_stateid).
There MUST be exactly as many elements in ffv2ds_file_info as there
are in ffv2da_versions.  Each element of the array corresponds to a
particular combination of ffv2dv_version, ffv2dv_minorversion, and
ffv2dv_coupling provided for the device.  The array allows for
server implementations that have different filehandles and stateids
for different combinations of version, minor version, and coupling
strength.  See {{sec-version-errors}} for how to handle versioning
issues between the client and storage devices.

For trusted coupling, ffv2fi_stateid provides the independently
registered data authorization stateid in {{sec-tight-coupling-control}}.
A backend-only entry carries the data stateid of its selected backend
protocol; it does not require TRUST_STATEID.

For loose coupling and an NFSv4 storage device, including one
serving chunked encodings over NFSv4.2, the client MUST use the
anonymous stateid to perform I/O on the storage device,
because the metadata server stateid has no meaning to a storage
device that is not participating in the control protocol.  In
this case the metadata server MUST set ffv2fi_stateid to the
anonymous stateid.

For an NFSv3 storage device (ffv2dv_version = 3), the tight coupling
model does not apply: {{sec-ff_device_addr4}} requires
ffv2dv_coupling to equal FFV2_COUPLING_SYNTHETIC_UIDS whenever
ffv2dv_version equals 3, because NFSv3 has no wire encoding for
stateids.  The corresponding
ffv2fi_stateid element in the ffv2ds_file_info array MUST therefore
be the anonymous stateid and is unused; an NFSv3 data server uses
the synthetic-uid fencing model (see {{sec-Fencing-Clients}})
rather than a stateid-based trust table.

This specification of the ffv2fi_stateid restricts both models for
NFSv4.x storage protocols:

loosely couple

:  the stateid has to be an anonymous stateid

tightly couple

:  the stateid follows the selected trusted or backend control model

By pairing each ffv2fi_fh_vers with its own ffv2fi_stateid inside
ffv2_file_info4, the flexible file v2 layout addresses a limitation
in the flexible file v1 layout where a single stateid was shared
across all filehandles.

Whether the ffv2fi_stateid values across an ffv2_file_info4 array
are distinct depends on each entry's coupling mode per the rules
above.  Loose-coupling and NFSv3 entries MUST carry the anonymous
stateid; those entries are therefore byte-identical by mandate.
Trusted entries carry independently registered stateids. The metadata
server can use the same token across corresponding filehandle versions
only when issuer, identity, client tag, mode, and authorization match.
Backend-only entries follow their backend protocol.

The client MUST treat each (ffv2fi_fh_vers, ffv2fi_stateid) pair as
an opaque, independent authorization unit.  The client MUST NOT
compare ffv2fi_stateid values across entries in the array and MUST
NOT infer any relationship between two entries whose stateid values
are byte-identical.  When the client selects an entry to use for
I/O, it presents that entry's stateid with that entry's filehandle;
other entries in the array are unused for that I/O.

For loosely coupled storage devices, ffv2ds_user and ffv2ds_group
provide the synthetic user and group to be used in the RPC credentials
that the client presents to the storage device to access the data
files.  For tightly coupled storage devices, the user and group on
the storage device will be the same as on the metadata server; that
is, if ffv2dv_coupling has any tight coupling flag set (see
{{sec-ff_device_addr4}}), then the client MUST ignore both
ffv2ds_user and ffv2ds_group.

The allowed values for both ffv2ds_user and ffv2ds_group are specified
as owner and owner_group, respectively, in {{Section 5.9 of RFC8881}}.
For NFSv3 compatibility, user and group strings that consist of
decimal numeric values with no leading zeros can be given a special
interpretation by clients and servers that choose to provide such
support.  The receiver may treat such a user or group string as
representing the same user as would be represented by an NFSv3 uid
or gid having the corresponding numeric value.  Note that if using
Kerberos for security, the expectation is that these values will
be a name@domain string.

ffv2ds_efficiency describes the metadata server's evaluation as to
the effectiveness of each mirror.  Note that this is per layout and
not per device as the metric may change due to perceived load,
availability to the metadata server, etc.  Higher values denote
higher perceived utility.  The way the client can select the best
mirror to access is discussed in {{sec-select-mirror}}.

###  Error Codes from LAYOUTGET

{{RFC8881}} provides little guidance as to how the client is to
proceed with a LAYOUTGET that returns an error of either
NFS4ERR_LAYOUTTRYLATER, NFS4ERR_LAYOUTUNAVAILABLE, and NFS4ERR_DELAY.
Within the context of this document:

NFS4ERR_LAYOUTUNAVAILABLE:
:  there is no layout available and the I/O is to go to the metadata
server.  Note that it is possible to have had a layout before a
recall and not after.

NFS4ERR_LAYOUTTRYLATER:
:  there is some issue preventing the layout from being granted.
If the client already has an appropriate layout, it should continue
with I/O to the storage devices.

NFS4ERR_DELAY:
:  there is some issue preventing the layout from being granted.
If the client already has an appropriate layout, it should not
continue with I/O to the storage devices.

###  Client Interactions with FFV2_FLAGS_NO_IO_THRU_MDS

FFV2_FLAGS_NO_IO_THRU_MDS is normative: when the metadata
server sets FFV2_FLAGS_NO_IO_THRU_MDS on a layout, the client
MUST NOT proxy I/O for that layout through the metadata server,
even after detecting a network disconnect to a storage device
({{sec-ffv2_flags4}}).  A client that cannot reach a storage
device on which it holds a NO_IO_THRU_MDS layout MUST return
the layout via LAYOUTRETURN and reacquire (via LAYOUTGET), at
which point the metadata server chooses whether to grant a new
layout with the flag cleared, grant a layout naming a different
storage device, or fall back to metadata-server-terminated I/O
via the encoding-negotiation path
({{sec-encoding-negotiation}}) with the flag cleared.

The NO_IO_THRU_MDS flag is not advisory; it is an
instruction the client MUST honor.  When I/O through the
metadata server is required (for example, via the
encoding-negotiation fallback path in {{sec-encoding-negotiation}}),
the metadata server MUST clear NO_IO_THRU_MDS on the
fallback layout it issues.  A client MUST NOT interpret
a set NO_IO_THRU_MDS flag as advisory or bypass it. Clearing the
flag removes that prohibition; it does not establish that ordinary
metadata-server I/O can service a chunked representation. The
route and recovery requirements in {{sec-io-error-retry-chunked}}
remain applicable.

##  LAYOUTCOMMIT

The flexible file v2 layout does not use lou_body inside the
loca_layoutupdate argument to LAYOUTCOMMIT.  If lou_type is
LAYOUT4_FLEX_FILES_V2, the lou_body field MUST have a zero length (see
{{Section 18.42.1 of RFC8881}}).

##  Interactions between Devices and Layouts

The file layout type is defined such that the relationship between
multipathing and filehandles can result in either 0, 1, or N
filehandles (see {{Section 13.3 of RFC8881}}).  Some rationales for
this are clustered servers that share the same filehandle or allow
for multiple read-only copies of the file on the same storage device.
In the flexible file v2 layout, while there is an array of
filehandles, they are independent of the multipathing being used.
If the metadata server wants to provide multiple read-only copies
of the same file on the same storage device, then it should provide
multiple mirrored instances, each with a different ffv2_device_addr4.
The client can then determine that, since each of the ffv2fi_fh_vers
values within ffv2ds_file_info are different, there are multiple
copies of the file for the current layout segment available.

##  Handling Version Errors {#sec-version-errors}

When the metadata server provides the ffv2da_versions array in the
ffv2_device_addr4 (see {{sec-ff_device_addr4}}), the client is
able to determine whether or not it can access a storage device
with any of the supplied combinations of ffv2dv_version,
ffv2dv_minorversion, and ffv2dv_coupling.  However, due to the limitations of
reporting errors in GETDEVICEINFO (see Section 18.40 in {{RFC8881}}),
the client is not able to specify which specific device it cannot
communicate with over one of the provided ffv2dv_version and
ffv2dv_minorversion combinations.  Using ffv2_ioerr4 ({{sec-ffv2_ioerr4}})
inside either the LAYOUTRETURN (see {{Section 18.44 of RFC8881}})
or the LAYOUTERROR (see {{Section 15.6 of RFC7862}} and {{sec-LAYOUTERROR}}
of this document), the client can isolate the problematic storage
device.

The error code to return for LAYOUTRETURN and/or LAYOUTERROR is
NFS4ERR_MINOR_VERS_MISMATCH.  It does not matter whether the mismatch
is a major version (e.g., client can use NFSv3 but not NFSv4) or
minor version (e.g., client can use NFSv4.1 but not NFSv4.2), the
error indicates that for all the supplied combinations for ffv2dv_version
and ffv2dv_minorversion, the client cannot communicate with the storage
device.  The client can retry the GETDEVICEINFO to see if the
metadata server can provide a different combination, or it can fall
back to doing the I/O through the metadata server.

A coupling mismatch is reported the same way but with a different
error.  {{sec-ff_device_addr4}} constrains which
(ffv2dv_version, ffv2dv_minorversion, ffv2dv_coupling) tuples are
valid for a given encoding type.  A client MUST NOT use a tuple
that cannot serve the encoding the mirror names.  Where the
storage device advertises another tuple that can serve it, the
client uses that one.  Where no advertised tuple for the storage
device can serve it -- every entry using NFSv3 or NFSv4.1
for a chunked mirror, for instance -- the client MUST NOT issue I/O to that storage device
for that mirror, and reports the storage device in ffv2_ioerr4
with de_status set to NFS4ERR_INVAL.  The client's recourse is
the same as above: retry the GETDEVICEINFO, or fall back to doing
the I/O through the metadata server.
NFS4ERR_MINOR_VERS_MISMATCH is not used, because the client can
communicate with the storage device over the advertised version;
what it cannot do is use the encoding the layout asks of it.
Note that FFV2_COUPLING_SYNTHETIC_UIDS is the zero value of
ffv2dv_coupling, so a metadata server that does not set the field
advertises loose coupling.

#  Striping {#sec-striping}

The flexible file v2 layout inherits the dense and sparse striping
dispositions defined by the file layout type in {{Section 13.4 of
RFC8881}}.  The disposition for a given mirror is selected by the
ffv2m_striping field (see {{sec-ffv2-mirror4}}) and applies to every
data server in that mirror's ffv2s_data_servers list.  Three values
are permitted:

FFV2_STRIPING_NONE:
:  The mirror is not striped.  ffv2m_striping_unit_size MUST be 1
   and ffv2m_stripes MUST contain exactly one stripe.  The entire
   mirror lives on that stripe's single data server list, with
   no offset transformation.

FFV2_STRIPING_SPARSE:
:  Logical offsets within the file map to the same numeric
   offset on each data server.  A data server that does not own
   the stripe unit at a given logical offset presents a hole at
   that offset.  This is the simpler model and matches the
   mental picture of "the file is laid out end-to-end on each
   data server, but each data server stores only its stripe
   units".

FFV2_STRIPING_DENSE:
:  Stripe units owned by a given data server are packed
   contiguously on that data server, with no holes.  The
   logical offset is transformed into a compact physical offset
   on the target data server.  This matches pre-existing
   deployments that follow the dense layout convention of
   {{Section 13.4.4 of RFC8881}}.

The mapping math for sparse and dense is given in
{{fig-striping-math}}.  Common definitions apply to both.

~~~
L: logical offset within the file (bytes)
U: stripe-unit size in bytes  = ffv2m_striping_unit_size
W: stripe width               = length of ffv2s_data_servers
S: stripe size in bytes       = W * U
N: stripe number              = L / S
i: index (0-based) of the data server that owns L
                              = (L / U) mod W
R: byte offset within the stripe unit
                              = L mod U

FFV2_STRIPING_SPARSE:
  physical offset on data server i:
      P_sparse(L) = L
  other data servers see a hole at offset L.

FFV2_STRIPING_DENSE:
  physical offset on data server i:
      P_dense(L) = N * U + R
             = (L / S) * U + (L mod U)
  each data server stores only the stripe units it owns,
  packed contiguously.
~~~
{: #fig-striping-math title="Sparse and dense stripe mapping math"}

#  Recovering from Client I/O Errors

This section governs storage and mapping failures. Per-grant trusted
authorization failures follow {{sec-tight-coupling-trust-gap}} instead.

The pNFS client may encounter errors when directly accessing the
storage devices.  However, it is the responsibility of the metadata
server to recover from the I/O errors.  When the LAYOUT4_FLEX_FILES_V2
layout type is used, the client MUST report the I/O errors to the
server at LAYOUTRETURN time using the ffv2_ioerr4 structure (see
{{sec-ffv2_ioerr4}}).

The metadata server analyzes the error and determines the required
recovery operations such as recovering media failures or reconstructing
missing data files.

The metadata server MUST recall any outstanding layouts to allow
it exclusive write access to the stripes being recovered and to
prevent other clients from hitting the same error condition.  In
these cases, the server MUST complete recovery before handing out
any new layouts to the affected byte ranges.

The client's retry disposition depends on the affected mirror's
encoding. PASSTHROUGH uses ordinary NFS I/O. All other encoding
types, including REPLICATED, use CHUNK operations and require a
proxy server to translate an ordinary NFS request into chunked
I/O when retrying through the metadata server.

## Retry policy for PASSTHROUGH {#sec-io-error-retry-mirrored}

For a mirror using FFV2_ENCODING_PASSTHROUGH, the storage device
holds the file's bytes without a chunk envelope. An ordinary NFS
READ or WRITE through the metadata server uses that byte-oriented
representation.

Although the client implementation has the option to propagate
a corresponding error to the application that initiated the I/O
operation and drop any unwritten data, the client should attempt
to retry the original I/O operation by either requesting a new
layout or sending the I/O via regular NFSv4.1+ READ or WRITE
operations to the metadata server.  The client SHOULD attempt to
retrieve a new layout and retry the I/O operation using the storage
device first and only retry the I/O operation via the metadata
server if the error persists.

## Retry policy for chunked encodings {#sec-io-error-retry-chunked}

Every encoding other than FFV2_ENCODING_PASSTHROUGH uses chunk
framing and CHUNK operations. This includes FFV2_ENCODING_REPLICATED:
its payload is unchanged application data, but its chunk envelope,
checksum, guard, and lifecycle remain part of the data path. Ordinary
NFS READ or WRITE against that data file does not implement this
chunk protocol. An ordinary NFS request through the metadata server
therefore requires proxy translation.

Before retrying chunked I/O as ordinary NFS READ or WRITE through
the metadata server, the client MUST have an explicitly established
translation route for the affected file, logical range, and encoding.
The route must be established through a supported routing protocol
or explicit deployment configuration. A clear
FFV2_FLAGS_NO_IO_THRU_MDS, the existence of some registered proxy
server, or a proxy-marked data-server entry alone does not establish
that metadata-server route. A layout naming a proxy server directs
I/O to that advertised data endpoint under its selected encoding;
it does not redirect ordinary metadata-server READ or WRITE there.

If the client cannot establish the required route, it MUST NOT
attempt ordinary metadata-server fallback for chunked I/O. It
follows the applicable replica or reconstruction, layout recovery,
and bounded error paths instead. An established route does not
waive a set FFV2_FLAGS_NO_IO_THRU_MDS or the chunk protocol's
status-specific and uncertain-completion recovery requirements.
This document adds no route-discovery operation or capability bit.

For a CHUNK_READ error on REPLICATED data, the client SHOULD try
another intact replica through CHUNK_READ. For an erasure-coded
stripe, the client SHOULD attempt reconstruction when it holds
at least k intact shards, directly or by fetching from unaffected
data servers in the same stripe. A successful alternate read or
reconstruction satisfies the read; the client MUST still record
the ioerr and report it at LAYOUTRETURN so the metadata server
can drive repair via CB_CHUNK_REPAIR and the repair-actor flow
({{Section 4.4 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}).

For a CHUNK_WRITE error, or when a CHUNK_READ error cannot be
satisfied by another replica or by reconstruction, the client
SHOULD return the layout with the ioerr recorded after its
storage-device-directed retries have been exhausted. The client
MUST follow the chunk protocol's status-specific recovery rules,
including cohort-wide recovery for guard loss. It MUST NOT bypass
the chunk protocol by retrying the same I/O through the metadata
server as an ordinary NFSv4.1+ READ or WRITE without proxy
translation.

Retrying the I/O through the metadata server is meaningful for
a chunked encoding only when a proxy server is available to
translate on the metadata server's behalf: the proxy server
admits the client's I/O, applies the selected encoding and chunk
framing, and issues the corresponding CHUNK operations to the
data servers. REPLICATED uses the identity encoding while retaining
per-replica integrity and the chunk lifecycle.
When no proxy server is available for the affected file, the
client's remaining option is to re-request a layout after the
metadata server has driven repair to completion.

#  Client-Side Mirroring {#sec-CSM}

The flexible file v2 layout has a simple model in place for the
mirroring of the file data constrained by a layout segment.  Each
mirror in ffv2l_mirrors is an independent representation of the
file's contents for that segment: the XDR (see {{fig-ffv2_mirror4}})
lets each mirror carry its own encoding
(ffv2m_encoding_type_data), its own striping pattern
(ffv2m_striping and ffv2m_stripes), and its own set of data
servers.  A single layout MAY combine dissimilar mirrors -- for
example, one FFV2_ENCODING_REPLICATED mirror and one
FFV2_ENCODING_RS_VANDERMONDE mirror of the same file contents,
as sketched in {{fig-parallel-filesystem}} -- and there is no
cross-mirror constraint that striping patterns or encoding
choices match.

There is likewise no assumption that each copy of the mirror is
stored identically on the storage devices.  For example, one device
might employ compression or deduplication on the data.  What each
mirror MUST provide is the same reconstructed file contents on
read (after any decoding through the mirror's encoding
transform); the on-disk representation and the wire representation
per mirror are consequences of that mirror's independently
selected encoding.

The metadata server is responsible for determining the number of
mirrored copies and the location of each mirror.  While the client
may provide a hint to how many copies it wants (see {{sec-ffv2-layouthint}}),
the metadata server can ignore that hint; in any event, the client
has no means to dictate either the storage device (which also means
the coupling and/or protocol levels to access the layout segments)
or the location of said storage device.

The updating of mirrored layout segments is done via client-side
mirroring.  With this approach, the client is responsible for making
sure modifications are made on all copies of the layout segments
it is informed of via the layout.  If a layout segment is being
resilvered to a storage device, that mirrored copy will not be in
the layout.  Thus, the metadata server (or a proxy server acting
on its behalf, if one is available for the file) MUST update that
copy until the client is presented it in a layout.  If the
FFV2_FLAGS_WRITE_ONE_MIRROR is set in ffv2l_flags, the client
need only update one of the mirrors (see {{sec-write-mirrors}}).
If the client is writing to the layout segments via the metadata
server, then the metadata server (or a proxy server acting on its
behalf) MUST update all copies of the mirror; see the encoding
constraint on FFV2_FLAGS_WRITE_ONE_MIRROR in {{sec-ffv2_flags4}}
for the case where doing so requires the propagation actor to
translate across encodings.  As seen in {{sec-mds-resilvering}},
during the resilvering, the layout is recalled, and the client
has to make modifications through the metadata-server side.

##  Selecting a Mirror {#sec-select-mirror}

When the metadata server grants a layout to a client, it MAY let
the client know how fast it expects each mirror to be once the
request arrives at the storage devices via the ffv2ds_efficiency
member.  While the algorithms to calculate that value are left to
the metadata server implementations, factors that could contribute
to that calculation include speed of the storage device, physical
memory available to the device, operating system version, current
load, etc.

However, what should not be involved in that calculation is a
perceived network distance between the client and the storage device.
The client is better situated for making that determination based
on past interaction with the storage device over the different
available network interfaces between the two; that is, the metadata
server might not know about a transient outage between the client
and storage device because it has no presence on the given subnet.

As such, it is the client that decides which mirror to access for
reading the file. The requirements for writing to mirrored layout
segments are presented below.

PASSTHROUGH reads follow the ordinary NFS READ completion rules in
{{Section 18.22.4 of RFC8881}} or {{Section 3.3.6 of RFC1813}}, as
applicable. A client MUST NOT infer EOF solely because a successful
reply contains fewer bytes than requested. With eof = FALSE, the
client SHOULD continue at the original offset plus the returned
byte count for the remaining bytes. It MAY use the same mirror or
another eligible mirror under its read-selection policy. A reply
that makes no progress requires bounded retry with backoff or the
normal error-recovery path; it MUST NOT cause an unbounded busy loop.

A successful reply with eof = TRUE can contain the final bytes of
the file. Normal EOF does not require probing every mirror. If an
EOF conflicts with a current, consistent metadata-server view of
the logical file size and layout, the client SHOULD revalidate that
view and MAY try another eligible mirror. Concurrent truncation or
a stale cached size can explain the discrepancy. A larger reply
from another mirror alone does not establish freshness, and an
inconsistent backing-file EOF alone MUST NOT be converted into a
premature logical EOF. I/O errors follow {{sec-io-error-retry-mirrored}}
and the selected authorization model's recovery rules.

##  Writing to Mirrors {#sec-write-mirrors}

###  Single Storage Device Updates Mirrors

If the FFV2_FLAGS_WRITE_ONE_MIRROR flag in ffv2l_flags is set, the
client MAY update just one of the copies of the layout segment.
For this case, the storage device MUST ensure that all copies of
the mirror are updated when any one of the mirrors is updated.  If
the storage device gets an error when updating one of the mirrors,
then it MUST inform the client that the original WRITE had an error.
The client then MUST inform the metadata server (see {{sec-write-errors}}).
The client's responsibility with respect to COMMIT is explained in
{{sec-write-commits}}.  The client may choose any one of the mirrors
and may use ffv2ds_efficiency as described in {{sec-select-mirror}}
when making this choice.

###  Client Updates All Mirrors

If the FFV2_FLAGS_WRITE_ONE_MIRROR flag in ffv2l_flags is not set, the
client is responsible for updating all mirrored copies of the layout
segments that it is given in the layout.  A single failed update
is sufficient to fail the entire operation.  If all but one copy
is updated successfully and the last one provides an error, then
the client MUST inform the metadata server about the error.
The client can use either LAYOUTRETURN or LAYOUTERROR to inform the
metadata server that the update failed to that storage device.  If
the client is updating the mirrors serially, then it SHOULD stop
at the first error encountered and report that to the metadata
server.  If the client is updating the mirrors in parallel, then
it SHOULD wait until all storage devices respond so that it can
report all errors encountered during the update.

###  Handling Write Errors {#sec-write-errors}

When the client reports a write error to the metadata server, the
metadata server is responsible for determining if it wants to remove
the errant mirror from the layout, if the mirror has recovered from
some transient error, etc.  When the client tries to get a new
layout, the metadata server informs it of the decision by the
contents of the layout.  The client MUST NOT assume that the contents
of the previous layout will match those of the new one.  If it has
updates that were not committed to all mirrors, then it MUST resend
those updates to all mirrors.

There is no provision in the protocol for the metadata server to
directly determine that the client has or has not recovered from
an error.  For example, if a storage device was network partitioned
from the client and the client reported the error to the metadata
server, then the network partition would be repaired, and all of
the copies would be successfully updated.  There is no mechanism
for the client to report that fact, and the metadata server is
forced to repair the file across the mirror.

If the client supports NFSv4.2, it can use LAYOUTERROR and LAYOUTRETURN
to provide hints to the metadata server about the recovery efforts.
A LAYOUTERROR on a file is for a non-fatal error.  A subsequent
LAYOUTRETURN without a ffv2_ioerr4 indicates that the client successfully
replayed the I/O to all mirrors.  Any LAYOUTRETURN with a ffv2_ioerr4
is an error that the metadata server needs to repair.  The client
MUST be prepared for the LAYOUTERROR to trigger a CB_LAYOUTRECALL
if the metadata server determines it needs to start repairing the
file.

###  Handling Write COMMITs {#sec-write-commits}

When stable writes are done to the metadata server or to a single
replica (if allowed by the use of FFV2_FLAGS_WRITE_ONE_MIRROR), it
is the responsibility of the receiving node to propagate the written
data stably, before replying to the client.

In the corresponding cases in which unstable writes are done, the
receiving node does not have any such obligation, although it may
choose to asynchronously propagate the updates.  However, once a
COMMIT is replied to, all replicas MUST reflect the writes that
have been done, and this data MUST have been committed to stable
storage on all replicas.

In order to avoid situations in which stale data is read from
replicas to which writes have not been propagated:

-  A client that has outstanding unstable writes made to single
   node (metadata server or storage device) MUST do all reads from
   that same node.

-  When writes are flushed to the server (for example, to implement
   close-to-open semantics), a COMMIT must be done by the client
   to ensure that up-to-date written data will be available
   irrespective of the particular replica read.

##  Metadata Server Resilvering of the File {#sec-mds-resilvering}

The metadata server may elect to create a new mirror of the layout
segments at any time.  This might be to resilver a copy on a storage
device that was down for servicing, to provide a copy of the layout
segments on storage with different storage performance characteristics,
etc.  As the client will not be aware of the new mirror and the
metadata server will not be aware of updates that the client is
making to the layout segments, the metadata server MUST recall the
writable layout segment(s) that it is resilvering.  If the client
issues a LAYOUTGET for a writable layout segment that is in the
process of being resilvered, then the metadata server can deny that
request with an NFS4ERR_LAYOUTUNAVAILABLE.

The client's fallback while the layout is withheld follows the
per-encoding rules in
{{sec-io-error-retry-mirrored}} and {{sec-io-error-retry-chunked}}:
for a PASSTHROUGH mirror, the client MAY perform ordinary
NFSv4.1+ READ or WRITE through the metadata server. Every chunked
encoding, including REPLICATED, requires a proxy server to
translate that I/O into CHUNK operations if one is available
for the file.  If no proxy server is available, the
client MUST wait for the metadata server to complete resilvering
and re-issue LAYOUTGET rather than attempt to route the I/O
through the metadata server.

#  Flexible File Version 2 Layout Type Return {#sec-layouthint}

layoutreturn_file4 is used in the LAYOUTRETURN operation to convey
layout type specific information to the server.  It is defined in
{{Section 18.44.1 of RFC8881}} (also shown in {{fig-LAYOUTRETURN}}).

~~~ xdr
      /* Constants used for LAYOUTRETURN and CB_LAYOUTRECALL */
      const LAYOUT4_RET_REC_FILE      = 1;
      const LAYOUT4_RET_REC_FSID      = 2;
      const LAYOUT4_RET_REC_ALL       = 3;

      enum layoutreturn_type4 {
              LAYOUTRETURN4_FILE = LAYOUT4_RET_REC_FILE,
              LAYOUTRETURN4_FSID = LAYOUT4_RET_REC_FSID,
              LAYOUTRETURN4_ALL  = LAYOUT4_RET_REC_ALL
      };

   struct layoutreturn_file4 {
           offset4         lrf_offset;
           length4         lrf_length;
           stateid4        lrf_stateid;
           /* layouttype4 specific data */
           opaque          lrf_body<>;
   };

   union layoutreturn4 switch(layoutreturn_type4 lr_returntype) {
           case LAYOUTRETURN4_FILE:
                   layoutreturn_file4      lr_layout;
           default:
                   void;
   };

   struct LAYOUTRETURN4args {
           /* CURRENT_FH: file */
           bool                    lora_reclaim;
           layouttype4             lora_layout_type;
           layoutiomode4           lora_iomode;
           layoutreturn4           lora_layoutreturn;
   };
~~~
{: #fig-LAYOUTRETURN title="Layout Return XDR"}

If the lora_layout_type layout type is LAYOUT4_FLEX_FILES_V2 and the
lr_returntype is LAYOUTRETURN4_FILE, then the lrf_body opaque value
is defined by ffv2_layoutreturn4 (see {{sec-ffv2_layoutreturn4}}).  This
allows the client to report I/O error information or layout usage
statistics back to the metadata server as defined below.  Note that
while the data structures are built on concepts introduced in
NFSv4.2, the effective discriminated union (lora_layout_type combined
with ffv2_layoutreturn4) allows for an NFSv4.1 metadata server to
utilize the data.

##  I/O Error Reporting {#sec-io-error}

###  ffv2_ioerr4 {#sec-ffv2_ioerr4}

~~~ xdr
   /// struct ffv2_ioerr4 {
   ///         offset4        ffv2ie_offset;
   ///         length4        ffv2ie_length;
   ///         stateid4       ffv2ie_stateid;
   ///         device_error4  ffv2ie_errors<>;
   /// };
   ///
~~~
{: #fig-ffv2_ioerr4 title="ffv2_ioerr4"}

Recall that {{RFC7862}} defines device_error4 as in {{fig-device_error4}}:

~~~ xdr
   struct device_error4 {
           deviceid4       de_deviceid;
           nfsstat4        de_status;
           nfs_opnum4      de_opnum;
   };
~~~
{: #fig-device_error4 title="device_error4"}

The ffv2_ioerr4 structure is used to return error indications for
data files that generated errors during data transfers.  These are
hints to the metadata server that there are problems with that file.
For each error, ffv2ie_errors.de_deviceid, ffv2ie_offset, and ffv2ie_length
represent the storage device and byte range within the file in which
the error occurred; ffv2ie_errors represents the operation and type
of error.  The use of device_error4 is described in {{Section 15.6 of
RFC7862}}.

Even though the storage device might be accessed via NFSv3 and
reports back NFSv3 errors to the client, the client is responsible
for mapping these to appropriate NFSv4 status codes as de_status.
Likewise, the NFSv3 operations need to be mapped to equivalent NFSv4
operations.

##  Layout Usage Statistics {#sec-layout-stats}

###  ff_io_latency4

~~~ xdr
   /// struct ffv2_io_latency4 {
   ///         uint64_t       ffv2il_ops_requested;
   ///         uint64_t       ffv2il_bytes_requested;
   ///         uint64_t       ffv2il_ops_completed;
   ///         uint64_t       ffv2il_bytes_completed;
   ///         uint64_t       ffv2il_bytes_not_delivered;
   ///         nfstime4       ffv2il_total_busy_time;
   ///         nfstime4       ffv2il_aggregate_completion_time;
   /// };
   ///
~~~
{: #fig-ff_io_latency4 title="ff_io_latency4"}

Both operation counts and bytes transferred are kept in the
ff_io_latency4 (see {{fig-ff_io_latency4}}).  As seen in ff_layoutupdate4
(see {{sec-ff_layoutupdate4}}), READ and WRITE operations are
aggregated separately.  READ operations are used for the ff_io_latency4
ffv2lu_read.  Both WRITE and COMMIT operations are used for the
ff_io_latency4 ffv2lu_write.  "Requested" counters track what the
client is attempting to do, and "completed" counters track what was
done.  There is no requirement that the client only report completed
results that have matching requested results from the reported
period.

ffv2il_bytes_not_delivered is used to track the aggregate number of
bytes requested but not fulfilled due to error conditions.
ffv2il_total_busy_time is the aggregate time spent with outstanding
RPC calls. ffv2il_aggregate_completion_time is the sum of all round-trip
times for completed RPC calls.

In {{Section 3.3.1 of RFC8881}}, the nfstime4 is defined as the
number of seconds and nanoseconds since midnight or zero hour January
1, 1970 Coordinated Universal Time (UTC).  The use of nfstime4 in
ff_io_latency4 is to store time since the start of the first I/O
from the client after receiving the layout.  In other words, these
are to be decoded as duration and not as a date and time.

Note that LAYOUTSTATS are cumulative, i.e., not reset each time the
operation is sent.  If two LAYOUTSTATS operations for the same file
and layout stateid originate from the same NFS client and are
processed at the same time by the metadata server, then the one
containing the larger values contains the most recent time series
data.

###  ff_layoutupdate4 {#sec-ff_layoutupdate4}

~~~ xdr
   /// const FFV2_LAYOUTSTATS_FLAGS_LOCAL  = 0x00000001;
   ///
   /// typedef uint32_t   ffv2_layoutstats_flags4;
   ///
   /// struct ffv2_layoutupdate4 {
   ///         netaddr4                ffv2lu_addr;
   ///         nfs_fh4                 ffv2lu_fhandle;
   ///         ffv2_io_latency4        ffv2lu_read;
   ///         ffv2_io_latency4        ffv2lu_write;
   ///         nfstime4                ffv2lu_duration;
   ///         ffv2_layoutstats_flags4 ffv2lu_flags;
   /// };
   ///
~~~
{: #fig-ff_layoutupdate4 title="ff_layoutupdate4"}

ffv2lu_addr differentiates which network address the client is connected
to on the storage device.  In the case of multipathing, ffv2lu_fhandle
indicates which read-only copy was selected. ffv2lu_read and ffv2lu_write
convey the latencies for both READ and WRITE operations, respectively.
ffv2lu_duration is used to indicate the time period over which the
statistics were collected.  ffv2lu_flags is a 32-bit bitmask
reporting per-report properties; when FFV2_LAYOUTSTATS_FLAGS_LOCAL
is set, the I/O was serviced by the client's cache.  This flag
allows the client to inform the metadata server about "hot" access
to a file it would not normally be allowed to report on.
Unassigned bits are reserved for future revisions; receivers MUST
ignore bits they do not recognize.

###  ff_iostats4

~~~ xdr
   /// struct ffv2_iostats4 {
   ///         offset4            ffv2is_offset;
   ///         length4            ffv2is_length;
   ///         stateid4           ffv2is_stateid;
   ///         io_info4           ffv2is_read;
   ///         io_info4           ffv2is_write;
   ///         deviceid4          ffv2is_deviceid;
   ///         ffv2_layoutupdate4 ffv2is_layoutupdate;
   /// };
   ///
~~~
{: #fig-ff_iostats4 title="ff_iostats4"}

{{RFC7862}} defines io_info4 as in {{fig-ff_iostats4}}.

~~~ xdr
   struct io_info4 {
           uint64_t        ii_count;
           uint64_t        ii_bytes;
   };
~~~
{: #fig-io_info4 title="io_info4"}

With pNFS, data transfers are performed directly between the pNFS
client and the storage devices.  Therefore, the metadata server has
no direct knowledge of the I/O operations being done and thus cannot
create on its own statistical information about client I/O to
optimize the data storage location.  ff_iostats4 MAY be used by the
client to report I/O statistics back to the metadata server upon
returning the layout.

Since it is not feasible for the client to report every I/O that
used the layout, the client MAY identify "hot" byte ranges for which
to report I/O statistics.  The definition and/or configuration
mechanism of what is considered "hot" and the size of the reported
byte range are out of the scope of this document.  For client
implementations, providing reasonable default values and an
optional run-time management interface to control these
parameters is suggested.  For example, a client can define the default byte range
resolution to be 1 MB in size and the thresholds for reporting to
be 1 MB/second or 10 I/O operations per second.

For each byte range, ffv2is_offset and ffv2is_length represent the
starting offset of the range and the range length in bytes.
ffv2is_read.ii_count, ffv2is_read.ii_bytes, ffv2is_write.ii_count, and
ffv2is_write.ii_bytes represent the number of contiguous READ and
WRITE I/Os and the respective aggregate number of bytes transferred
within the reported byte range.

The combination of ffv2is_deviceid and ffv2lu_addr uniquely identifies
both the storage path and the network route to it.  Finally,
ffv2lu_fhandle allows the metadata server to differentiate between
multiple read-only copies of the file on the same storage device.

##  ffv2_layoutreturn4 {#sec-ffv2_layoutreturn4}

~~~ xdr
   /// struct ffv2_layoutreturn4 {
   ///         ffv2_ioerr4     ffv2lr_ioerr_report<>;
   ///         ffv2_iostats4   ffv2lr_iostats_report<>;
   /// };
   ///
~~~
{: #fig-ffv2_layoutreturn4 title="ffv2_layoutreturn4"}

When data file I/O operations fail, ffv2lr_ioerr_report<> is used to
report these errors to the metadata server as an array of elements
of type ffv2_ioerr4.  Each element in the array represents an error
that occurred on the data file identified by ffv2ie_errors.de_deviceid.
If no errors are to be reported, the size of the ffv2lr_ioerr_report<>
array is set to zero.  The client MAY also use ffv2lr_iostats_report<>
to report a list of I/O statistics as an array of elements of type
ff_iostats4.  Each element in the array represents statistics for
a particular byte range.  Byte ranges are not guaranteed to be
disjoint and MAY repeat or intersect.

#  Flexible File Version 2 Layout Type LAYOUTERROR {#sec-LAYOUTERROR}

If the client is using NFSv4.2 to communicate with the metadata
server, then instead of waiting for a LAYOUTRETURN to send error
information to the metadata server (see {{sec-io-error}}), it MAY
use LAYOUTERROR (see {{Section 15.6 of RFC7862}}) to communicate
that information.  For the flexible file v2 layout, this means
that LAYOUTERROR4args is treated the same as ffv2_ioerr4.

A successful LAYOUTERROR acknowledges the error report. It does not
confirm repair completion or transfer custody of chunk generations
or locks. The client MUST NOT release outstanding chunk-retention,
lock, or recovery obligations solely because the report succeeded.
Those obligations follow the chunk protocol's settlement and
explicit custody-transfer rules in {{Section 6.9 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}
and {{Section 4.4 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}.

The error-reporting rules in {{Section 15.6.3 of RFC7862}} remain
applicable. This binding adds no LAYOUTERROR report-processing
error for a failure to journal or schedule repair. Success does not
assert that every error report was durably recorded.

#  Flexible File Version 2 Layout Type LAYOUTSTATS

If the client is using NFSv4.2 to communicate with the metadata
server, then instead of waiting for a LAYOUTRETURN to send I/O
statistics to the metadata server (see {{sec-layout-stats}}), it
MAY use LAYOUTSTATS (see {{Section 15.7 of RFC7862}}) to communicate
that information.  For the flexible file v2 layout, this means
that LAYOUTSTATS4args.lsa_layoutupdate is overloaded with the same
contents as in ffv2is_layoutupdate.

#  Flexible File Version 2 Layout Type Creation Hint

The layouthint4 type is defined in the {{RFC8881}} as in
{{fig-layouthint4-v1}}.

~~~ xdr
   struct layouthint4 {
       layouttype4        loh_type;
       opaque             loh_body<>;
   };
~~~
{: #fig-layouthint4-v1 title="layouthint4 v1"}

The layouthint4 structure is used by the client to pass a hint about
the type of layout it would like created for a particular file.  If
the loh_type layout type is LAYOUT4_FLEX_FILES, then the loh_body
opaque value is defined by the ff_layouthint4 type (v1
compatibility).  If the loh_type layout type is
LAYOUT4_FLEX_FILES_V2, then the loh_body opaque value is defined
by the ffv2_layouthint4 type (see {{sec-ffv2-layouthint}}).

#  ff_layouthint4

~~~ xdr
   union ff_mirrors_hint switch (bool ffmc_valid) {
       case TRUE:
           uint32_t    ffmc_mirrors;
       case FALSE:
           void;
   };

   struct ff_layouthint4 {
       ff_mirrors_hint    fflh_mirrors_hint;
   };
~~~
{: #fig-ff_layouthint4-v2 title="ff_layouthint4 (v1 compatibility)"}

The ff_layouthint4 is retained for backwards compatibility with
flexible file v1 layouts.  For flexible file v2 layouts, clients
SHOULD use ffv2_layouthint4 ({{fig-ffv2_layouthint4}}) instead,
which provides encoding type selection and data protection geometry
hints via ffv2_data_protection4 ({{fig-ffv2_data_protection4}}).

#  Recalling a Layout

While {{Section 12.5.5 of RFC8881}} discusses reasons independent
of layout type for recalling a layout, the flexible file v2 layout
type metadata server should recall outstanding layouts in the
following cases:

-  When the file's security policy changes, i.e., ACLs or permission
   mode bits are set.

-  When the file's layout changes, rendering outstanding layouts
   invalid.

-  When existing layouts are inconsistent with the need to enforce
   locking constraints.

-  When existing layouts are inconsistent with the requirements
   regarding resilvering as described in {{sec-mds-resilvering}}.

##  CB_RECALL_ANY

The metadata server can use the CB_RECALL_ANY callback operation
to notify the client to return some or all of its layouts.  {{Section
22.3 of RFC8881}} defines the allowed types of the "NFSv4 Recallable
Object Types Registry".

~~~ xdr
   /// const RCA4_TYPE_MASK_FF2_LAYOUT_MIN     = 20;
   /// const RCA4_TYPE_MASK_FF2_LAYOUT_MAX     = 21;
   ///
~~~
{: #fig-new-rca4 title="RCA4 masks for v2"}

~~~ xdr
   struct  CB_RECALL_ANY4args      {
       uint32_t        craa_layouts_to_keep;
       bitmap4         craa_type_mask;
   };
~~~
{: #fig-CB_RECALL_ANY4args title="CB_RECALL_ANY4args XDR"}

Typically, CB_RECALL_ANY will be used to recall client state when
the server needs to reclaim resources.  The craa_type_mask bitmap
specifies the type of resources that are recalled, and the
craa_layouts_to_keep value specifies how many of the recalled
flexible file v2 layouts the client is allowed to keep.  The mask flags
for the flexible file v2 layout are defined as in {{fig-mask-flags}}.

~~~ xdr
   /// enum ffv2_cb_recall_any_mask {
   ///     PNFS_FF_RCA4_TYPE_MASK_READ = 20,
   ///     PNFS_FF_RCA4_TYPE_MASK_RW   = 21
   /// };
   ///
~~~
{: #fig-mask-flags title="Recall Mask Flags for v2"}

The flags represent the iomode of the recalled layouts.  In response,
the client SHOULD return layouts of the recalled iomode that it
needs the least, keeping at most craa_layouts_to_keep flexible file
layouts.

The PNFS_FF_RCA4_TYPE_MASK_READ flag notifies the client to return
layouts of iomode LAYOUTIOMODE4_READ.  Similarly, the
PNFS_FF_RCA4_TYPE_MASK_RW flag notifies the client to return layouts
of iomode LAYOUTIOMODE4_RW.  When both mask flags are set, the
client is notified to return layouts of either iomode.

#  Layout Revocation and Fencing {#sec-layout-revocation}

In cases where clients are uncommunicative and their lease has
expired, or when clients fail to return recalled layouts within
a lease period, the metadata server MAY revoke client layouts
and reassign these resources to other clients (see {{Section 12.5.5 of
RFC8881}}).  To avoid data corruption from a revoked client continuing
to issue I/O, the metadata server MUST fence the revoked client from
the affected data files. The mechanism varies by coupling model and by
whether the client's data authorization stateids have been registered with the data
servers via TRUST_STATEID:

Loosely coupled, untrusted stateid:
:  The metadata server rotates the synthetic uid/gid on the
   affected data files per {{sec-Fencing-Clients}}.  The
   revoked client presents stale RPC credentials and receives
   NFS4ERR_ACCESS from the data server.  This is the
   flexible-file-v1-layout-style fencing mechanism; it operates
   per data file and
   does not distinguish between clients that hold layouts on
   the same file.

Tightly coupled, trusted stateid:
:  Fencing a client for a file withdraws all its trusted grants for
   that file, across identities and affected data servers. Per-grant
   REVOKE_STATEID calls or a client-wide BULK_REVOKE_STATEID provide
   the control specification's completion barriers, with chunk-lock
   escrow under {{sec-tight-coupling-revocation}}. A failure confined
   to one authorizing identity follows {{sec-tight-coupling-trust-gap}}
   and does not revoke other identities merely to replace its token.

Mixed:
:  A metadata server MAY combine the two mechanisms when a
   file's layout includes mirrors of both kinds.  The
   mechanism follows each mirror's storage device, not the
   mirror's encoding: the metadata server rotates synthetic
   ids for a mirror whose storage device advertises
   FFV2_COUPLING_SYNTHETIC_UIDS and issues REVOKE_STATEID
   for one whose storage device advertises
   FFV2_COUPLING_TRUSTED_STATEID.  A PASSTHROUGH mirror is
   the one that can be either, because
   {{sec-ff_device_addr4}} lets PASSTHROUGH be advertised
   under any coupling. Chunked mirrors can also use either
   coupling model when the storage device supports the required
   NFSv4.2 operations.

# EXCHGID4_FLAG_USE_ERASURE_DS

~~~ xdr
   /// const EXCHGID4_FLAG_USE_ERASURE_DS      = 0x00100000;
~~~
{: #fig-EXCHGID4_FLAG_USE_ERASURE_DS title="The EXCHGID4_FLAG_USE_ERASURE_DS" }

When a data server connects to a metadata server it can via
EXCHANGE_ID (see {{Section 18.35 of RFC8881}}) state its pNFS role.
The data server can use EXCHGID4_FLAG_USE_ERASURE_DS (see
{{fig-EXCHGID4_FLAG_USE_ERASURE_DS}}) to indicate that it supports the
chunk operations specified in {{Section 11 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}.  {{Section 13.1 of
RFC8881}} describes the interaction of the various pNFS roles masked
by EXCHGID4_FLAG_MASK_PNFS.  However, that does not mask out
EXCHGID4_FLAG_USE_ERASURE_DS.  I.e., EXCHGID4_FLAG_USE_ERASURE_DS can
be used in combination with all of the pNFS flags.

If the data server sets EXCHGID4_FLAG_USE_ERASURE_DS during the
EXCHANGE_ID operation, then it MUST support the client CHUNK operations and the CHUNK_ESCROW
operations in {{Section 11 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}. Imported trusted stateid operations
are required only when FFV2_COUPLING_TRUSTED_STATEID is selected;
CHUNK support alone does not require them.  Further, this support is orthogonal to the
Erasure Encoding Type selected.  The data server is unaware of which type
is driving the I/O.

# Attribute 89: fattr4_coding_block_size {#sec-fattr4_coding_block_size}

~~~ xdr
   /// typedef uint64_t                  fattr4_coding_block_size;
   ///
   /// const FATTR4_CODING_BLOCK_SIZE  = 89;
   ///
~~~
{: #fig-fattr4_coding_block_size title="XDR for fattr4_coding_block_size" }

The new attribute fattr4_coding_block_size (see
{{fig-fattr4_coding_block_size}}) is an OPTIONAL to NFSv4.2 attribute
which MUST be supported if the metadata server supports the Flexible
File Version 2 Layout Type.  By querying it, the client can determine
the data block size it is to use when coding the data blocks to
chunks.

# Encoding Protocol Bindings {#sec-encoding-bindings}

## Mixing of Encoding Types

Multiple encoding types can be present in a Flexible File Version 2
Layout Type layout.  The ffv2_layout4 has an array of ffv2_mirror4,
each of which has a ffv2_encoding_type4.  Mixing encoding types in a single file's mirror set addresses
several use cases:

Assimilation and export:

: assimilation of a non-erasure-coded file into an
  erasure-coded representation, or export of an erasure-coded
  file to a non-erasure-coded representation.

Online migration between encodings:

: for example, from a Reed-Solomon Vandermonde encoding to a
  Mojette systematic encoding when a read-access-pattern change
  makes the new encoding a better fit.  Both representations
  remain addressable through the layout throughout the
  transition.

Cross-encoding recovery:

: when one encoding loses data to a correlated failure mode
  (an encoding implementation bug, a memory-corruption pattern
  that affects parity shards identically), a second mirror in
  a different encoding provides an independent recovery
  path.

Client-capability routing:

: a proxy server sees the full mirror set and chooses between
  encodings on behalf of clients that do not implement every
  encoding the file is represented in.

Consider a layout that exposes a file in two encodings
simultaneously: a PASSTHROUGH mirror over the original byte
stream and a Reed-Solomon Vandermonde
(FFV2_ENCODING_RS_VANDERMONDE) mirror with 4 active data shards
plus 2 parity data servers.  A layout for such a
file might appear as in {{fig-example_mixing}}.  Both
representations are active and addressable through the layout
simultaneously.  This is the transition-window pattern: a file
may transiently span encodings while it is being assimilated
from a non-flexible-file-v2 source or migrated between
encodings.  Steady
state is homogeneous; the multi-encoding window is what the
protocol must accommodate.

The active mirrors serve different access patterns concurrently:

- A client that speaks only the file-layout READ path issues
  READ ({{Section 18.22 of RFC8881}}) calls to index 0 (the
  PASSTHROUGH mirror).

- A client that speaks the chunked path issues CHUNK_READ calls to index 1 (the RS_VANDERMONDE
  mirror).

- A proxy server fronting legacy clients chooses between the two
  encodings on the client's behalf.

All three patterns coexist during the transition.

~~~ art
 +-----------------------------------------------------+
 | ffv2_layout4:                                       |
 +-----------------------------------------------------+
 |     ffv2l_mirrors[0]:                               |
 |         ffv2s_data_servers:                         |
 |             ffv2_data_server4[0]                    |
 |                 ffv2ds_flags: 0                     |
 |         ffv2m_coding: FFV2_ENCODING_PASSTHROUGH     |
 +-----------------------------------------------------+
 |     ffv2l_mirrors[1]:                               |
 |         ffv2s_data_servers:                         |
 |             ffv2_data_server4[0]                    |
 |                 ffv2ds_flags: FFV2_DS_FLAGS_ACTIVE  |
 |             ffv2_data_server4[1]                    |
 |                 ffv2ds_flags: FFV2_DS_FLAGS_ACTIVE  |
 |             ffv2_data_server4[2]                    |
 |                 ffv2ds_flags: FFV2_DS_FLAGS_ACTIVE  |
 |             ffv2_data_server4[3]                    |
 |                 ffv2ds_flags: FFV2_DS_FLAGS_ACTIVE  |
 |             ffv2_data_server4[4]                    |
 |                 ffv2ds_flags: FFV2_DS_FLAGS_PARITY  |
 |             ffv2_data_server4[5]                    |
 |                 ffv2ds_flags: FFV2_DS_FLAGS_PARITY  |
 |     ffv2m_coding: FFV2_ENCODING_RS_VANDERMONDE      |
 +-----------------------------------------------------+
~~~
{: #fig-example_mixing title="Example of Mixed Encoding Types in a Layout" }

A PASSTHROUGH mirror returns application bytes through ordinary
NFS READ. A chunked mirror returns the selected encoding's payload
inside the chunk protocol's framing. Clients interpret counts and
EOF using the selected operation and that mirror's layout mapping;
backing files with different representations need not end at the
same physical offset. An EOF reply can contain final data, and a
non-EOF reply can be short. Neither EOF value alone indicates
whether the reply contains data.

An assimilation or migration MUST satisfy
{{sec-encoding-transition-safety}} before a representation is
advertised for client access. A client cannot treat an incomplete
target as an eligible mirror merely because a source representation
still has data. Proxy-mediated transitions are defined by the proxy
server specification.



### Steady-state heterogeneous mirrors {#sec-steady-state-heterogeneous}

The transition-window patterns above (assimilation, migration,
repair) are the most visible motivations for heterogeneous
mirror sets, but they are not the only ones.  A file's mirror
set MAY be heterogeneous in steady state -- where no transition
is in progress and no transition is planned -- when the
deployment's storage pools have different encoding capabilities
and the file is too large to fit in any single pool.

Consider an operator with three 100-TB storage pools.  Pool A
is a set of NFSv3-only data servers, which is a hard capability
constraint: the chunked encodings require NFSv4.2's CHUNK
operations, so an NFSv3-only pool can hold data only under an
FFV2_ENCODING_PASSTHROUGH mirror.  Pools B and C are NFSv4.2
data servers, which are encoding-agnostic at the wire level
(CHUNK_READ and CHUNK_WRITE just move opaque chunk payloads;
the encoding transform is client-side).  The operator, however,
has chosen to write Pool B under FFV2_ENCODING_RS_VANDERMONDE
and Pool C under FFV2_ENCODING_MOJETTE_SYSTEMATIC -- a policy
decision motivated by durability diversity (hedging against a
correlated failure in any single encoder implementation) and by
per-workload fit (each encoding's reconstruction cost and
failure-tolerance profile suits a different tenant on that pool).

A 250-TB file cannot fit in any single pool.  Striping the file
across all three pools is forced by capacity arithmetic: 250 >
100.  Because bytes in each pool were written under the pool's
chosen encoding, the layout for this file MUST name the actual
per-mirror `ffv2_encoding_type4` so that clients decode each
segment correctly: PASSTHROUGH for the Pool A segment,
RS_VANDERMONDE for the Pool B segment, MOJETTE_SYSTEMATIC for
the Pool C segment.  The heterogeneity is not a transition
window; it is the permanent consequence of striping across
pools whose bytes were written under different operator-chosen
encodings.

In this steady-state case, the client receives a layout
enumerating the mirrors at different `ffv2m_coding` values and
routes chunk operations to the appropriate data server per segment.
A client that does not support an advertised encoding follows the
negotiation rules in {{sec-encoding-negotiation}}. The per-mirror
encoding naming primitive describes this case without additional
protocol elements.

The transient case (one file moving between encodings) and the
steady-state case (one file permanently striped across
heterogeneous pools) share a single wire primitive: an
`ffv2l_mirrors` array that admits mixed `ffv2_encoding_type4`
values.  Removing that primitive would foreclose both cases
and would force one of three workarounds: (a) split the
250-TB file into three independently-named files (loses
single-namespace semantics), (b) require every pool to
implement every encoding (forces a single-vendor or
single-implementation procurement story), or (c) require an
always-on transcoding proxy in front of every read and write
(re-introduces the centralized data-plane that the
proxy server role is scoped to avoid in steady state).  None
of these alternatives address the steady-state case while
preserving the transition-window flexibility this document
specifies.


## FFV2_ENCODING_PASSTHROUGH {#sec-ffv2-passthrough-binding}

FFV2_ENCODING_PASSTHROUGH is the on-ramp from the flexible file v1 layout ({{RFC8435}})
into the flexible file v2 layout.  A PASSTHROUGH mirror points at the
file's bytes as they exist on the data server, without the
chunk envelope, checksum header, or chunk_guard4 fields that the
encoded types use.  Client I/O against a PASSTHROUGH mirror
uses NFSv3 WRITE / READ ({{RFC1813}}) or NFSv4 READ / WRITE
({{RFC8881}}) directly -- not CHUNK_WRITE / CHUNK_READ.

PASSTHROUGH provides:

-  Replication of data across N data servers, exactly as flexible file v1 layout
   does.  Clients write to every replica; clients read from any
   one.  N-way redundancy tolerates up to N-1 replica losses.
-  Zero encoding compute at the client and zero chunk-metadata
   overhead at the server.  The on-disk format is the file
   itself.
-  Compatibility with files that already exist outside flexible file v2 layout.
   A PASSTHROUGH mirror can be created over an existing
   file without rewriting it.

PASSTHROUGH does NOT provide:

-  Per-chunk integrity.  There is no checksum on the data path.
   Silent corruption is undetectable without out-of-band
   tooling (e.g., comparing checksums across replicas).
-  Chunk-grained repair.  The repair unit is the whole file:
   resilvering picks a trusted replica and replicates it end
   to end to the affected replica(s).
-  The concurrent writer disambiguation that chunk_guard4
   provides for encoded types.

PASSTHROUGH is RECOMMENDED for the assimilation, migration, and
heterogeneous-mirror use cases described in
{{sec-heterogeneous-mirrors}}.  New deployments that do not
need a flexible file v1 layout on-ramp SHOULD use FFV2_ENCODING_REPLICATED for
the integrity guarantees described in
{{sec-ffv2-replicated-binding}}.


## FFV2_ENCODING_REPLICATED {#sec-ffv2-replicated-binding}

FFV2_ENCODING_REPLICATED is the chunked-with-integrity peer of
PASSTHROUGH.  The chunk produced for each replica is the
application data verbatim -- no transform, no parity shards --
but it travels on the wire and is stored on the data server
through CHUNK_WRITE / CHUNK_READ and so carries every integrity
property the encoded encoding types carry.

Each replica is represented by a separate ffv2l_mirrors entry.
For N unstriped replicas, the layout contains N REPLICATED mirror
entries. Each has ffv2m_striping = FFV2_STRIPING_NONE,
ffv2m_striping_unit_size = 1, exactly one ffv2m_stripes entry, and
exactly one ffv2s_data_servers entry in that stripe. For this
homogeneous layout, each mirror carries ffv2dp_data = N and
ffv2dp_parity = 0; the data count does not add copies inside that
mirror.

A replica MAY instead use sparse or dense striping. Its multiple
ffv2m_stripes entries distribute that replica's data according to
{{sec-striping}}. They do not represent additional replicas: N
stripes in one mirror remain one striped copy of the layout
segment's data.

What FFV2_ENCODING_REPLICATED keeps from the mirror model:

-  Zero encoding compute at the client.  Each replica's chunk is
   the input bytes; there is no transform to apply on write and
   nothing to decode on read.
-  Storage cost of N x payload, where N is the replica count.
   Mirroring trades storage for redundancy without the
   reconstruction machinery that erasure coding requires.
-  Reading any one intact replica is sufficient.  If a replica
   fails to verify (see below), the client tries another.

A successful per-replica checksum validates that response's covered
bytes; it does not establish agreement with another replica or
identify an authoritative version. If a client observes different
payload bytes for the same logical range in two checksum-valid
replicas, it MUST apply the existing owner/cohort, generation, and
layout consistency rules in {{Section 10.3 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} and
{{Section 6.8 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} before selecting content. Different
generations can result from concurrent writes and do not alone
establish corruption.

If those rules do not resolve the disagreement, the client MUST
NOT return an arbitrarily selected payload or repair one copy by
overwriting it from the other. It MUST report the conflict to the
metadata server under the existing I/O-error and repair rules and
fail the affected read if bounded recovery cannot establish
servable content. Resolution requires the existing metadata-server
recovery authority and chunk protocol; a successful checksum,
mirror position, largest current CAS guard, or replica majority
alone MUST NOT elect a winner. This rule does not require comparing
all replicas on every otherwise valid read.

What FFV2_ENCODING_REPLICATED adds beyond PASSTHROUGH, by virtue
of using CHUNK_WRITE and CHUNK_READ:

-  Per-chunk checksum on write and on read.  The CRC is computed
   by the client over the chunk header and chunk payload with
   the checksum field itself treated as zero
   ({{Section 10.7 of I-D.haynes-nfsv4-flexfiles-v2-chunks}}), sent on the wire with the chunk,
   recomputed by the data server before storing, and
   recomputed again from disk by the data server on every
   CHUNK_READ.  Wire-level bit flips are caught before the
   chunk is stored; on-disk bit rot is caught the next time
   the chunk is read.
-  Per-chunk repair granularity.  When one replica's CRC fails
   to verify and another replica's verifies, the repair unit
   is the chunk, not the file: CHUNK_READ the good replica,
   CHUNK_WRITE to the bad replica, done.  No whole-file
   resilvering is required.
-  Per-chunk concurrent writer disambiguation.  Mirrored
   writes carry the same chunk_guard4 ({{Section 10.2 of I-D.haynes-nfsv4-flexfiles-v2-chunks}})
   the erasure encoding types do.  Two clients racing to write
   the same offset of the same file fan out to every replica
   with a guard pair (generation, owning-client short-id) per
   chunk; the CHUNK_FINALIZE step resolves which writer's
   chunk wins and the other writer observes a deterministic
   loss instead of an unresolved split-mirror.

What FFV2_ENCODING_REPLICATED is for: files where the deployment
wants integrity and replication without the storage savings or
the reconstruction story of erasure coding.  Small files that
do not exceed a single stripe, files whose access pattern is
read-mostly and where the N x storage cost is acceptable, and
files where the operator prefers the simplicity of "any one
replica is the file" over "k of (k + m) shards reconstruct the
file."  The coding choice is per-file; a deployment can mix
mirrored and erasure-coded files in the same namespace and
pick whichever fits each file's profile.

What FFV2_ENCODING_REPLICATED is not: a substitute for erasure
coding when storage efficiency or multi-replica fault tolerance
matters.  An N-way mirror tolerates up to N-1 replica losses
but costs N x the payload; a (k, m) erasure coding tolerates m
losses at (k + m)/k x the payload.  Both have per-chunk
integrity under this document; the choice is the
cost-vs-tolerance one.


## Reserved Encoding Values {#sec-encoding-reserved-binding}

The upper 16 bits of the 32-bit value space (0x00010000 through
0xFFFFFFFF) are reserved for future range extensions.  A receiver
that observes an `ffv2_encoding_type4` value in the reserved
region MUST treat it as an unsupported encoding type
(NFS4ERR_ENCODING_NOT_SUPPORTED).  Value 0x0000 is reserved as the
uninitialized-field sentinel and MUST NOT be allocated to an
encoding.


## Private Encoding Values {#sec-encoding-private-binding}

Private/proprietary (0x8000-0xFFFE):
:  Encoding types for use within a single vendor's ecosystem.
No IANA registration is required.  Interoperability with other
implementations is not expected; accidental codepoint collisions
between independent vendors are possible and are managed
operationally rather than by protocol mechanism.  The encoding
type name SHOULD include an organizational identifier (e.g.,
`FFV2_ENCODING_ACME_FOOBAR`).  A client that encounters a
value in this range from an unrecognized server SHOULD treat
it as an unsupported encoding type
(`NFS4ERR_ENCODING_NOT_SUPPORTED`).


## Encoding Applicability {#sec-encoding-applicability}

The initial registry values 1 through 7 are layout encodings (How L)
for NFS minor version 2. The registry owns their allocation; this
binding owns their NFS applicability and parameter carriage.
The data-protection notation for PASSTHROUGH has one data carrier
and additional copies; the identity transform in
{{I-D.haynes-nfsv4-flexfiles-v2-passthrough}} is applied to each
copy. REPLICATED maps its replica count to N identical outputs,
as specified in {{I-D.haynes-nfsv4-flexfiles-v2-replicated}}.
Other encodings map the data and parity counts to k and m.



## Transition Safety {#sec-encoding-transition-safety}

A metadata server MUST NOT advertise an encoding representation before
the data required by the layout is available under that layout's
access and recovery rules. The mirror naming primitives in this
document do not define a live encoding-transition procedure. A live
encoding transition MUST use an extension that defines the
client-visible layout during the transition and the atomic cutover
of the authoritative representation. That extension MUST preserve
the layout recall, fencing, and repair requirements of this document
and {{I-D.haynes-nfsv4-flexfiles-v2-chunks}}.


#  Security Considerations

The combination of components in a pNFS system is required to
preserve the security properties of NFSv4.1+ with respect to an
entity accessing data via a client.  The pNFS feature partitions
the NFSv4.1+ file system protocol into two parts: the control
protocol and the data protocol.  As the control protocol in this
document is NFS, the security properties are equivalent to the
version of NFS being used.  The flexible file v2 layout further divides
the data protocol into metadata and data paths.  The security
properties of the metadata path are equivalent to those of NFSv4.1x
(see Sections 1.7.1 and 2.2.1 of {{RFC8881}}).  And the security
properties of the data path are equivalent to those of the version
of NFS used to access the storage device, with the provision that
the metadata server is responsible for authenticating client access
to the data file.  The metadata server provides appropriate credentials
to the client to access data files on the storage device.  It is
also responsible for revoking access for a client to the storage
device.

The metadata server enforces the file access control policy at
LAYOUTGET time.  The client MUST use RPC authorization credentials
for getting the layout for the requested iomode (LAYOUTIOMODE4_READ
or LAYOUTIOMODE4_RW), and the server verifies the permissions and
ACL for these credentials, possibly returning NFS4ERR_ACCESS if the
client is not allowed the requested iomode.  If the LAYOUTGET
operation succeeds, the client receives, as part of the layout, a
set of credentials allowing it I/O access to the specified data
files corresponding to the requested iomode.  When the client acts
on I/O operations on behalf of its local users, it MUST authenticate
and authorize the user by issuing respective OPEN and ACCESS calls
to the metadata server, similar to having NFSv4 data delegations.

Under loose coupling, the combination of filehandle,
synthetic uid, and gid in the layout is the way that the
metadata server enforces access control to the data server.
The client only has access to filehandles of file objects
and not directory objects.  Thus, given a filehandle in a
layout, it is not possible to guess the parent directory
filehandle.  Further, as the data file permissions only
allow the given synthetic uid read/write permission and
the given synthetic gid read permission, knowing the
synthetic ids of one file does not necessarily allow
access to any other data file on the storage device.

Under loose coupling, the metadata server can also deny
access at any time by fencing the data file, which means
changing the synthetic ids.  In turn, that forces the
client to return its current layout and get a new layout
if it wants to continue I/O to the data file.

Under trusted stateid coupling, each data operation uses the
independently authorized grant in {{sec-tight-coupling-control}}.
Withdrawal replaces synthetic-credential rotation with per-grant or
client-scope revocation and its barriers. A failed grant is reacquired
under the original identity; common layout return remains a separate
scope-wide action. Backend-only coupling follows its own control
protocol. Security considerations are in
{{sec-security-trust-stateid}}.

If access is allowed, the client uses the corresponding (read-only
or read/write) credentials to perform the I/O operations at the
data file's storage devices.  When the metadata server receives a
request to change a file's permissions or ACL, it SHOULD recall all
layouts for that file and then MUST fence off any clients still
holding outstanding layouts for the respective files by implicitly
invalidating the previously distributed credential on all data file
comprising the file in question.  It is REQUIRED that this be done
before committing to the new permissions and/or ACL.  By requesting
new layouts, the clients will reauthorize access against the modified
access control metadata.  Recalling the layouts in this case is
intended to prevent clients from getting an error on I/Os done after
the client was fenced off.

##  Transport Layer Security {#sec-tls}

RPC-over-TLS {{RFC9289}} MAY be used to protect traffic between the
client and the metadata server and between the client and data servers.
When RPC-over-TLS is in use on the data server path, the synthetic
uid/gid credentials carried in AUTH_SYS remain the access control
mechanism; TLS provides confidentiality and integrity for the transport
but does not replace the fencing model described in {{sec-Fencing-Clients}}.
Servers that require transport security SHOULD advertise this via the
SECINFO mechanism rather than silently dropping connections.

This permission covers the client-facing paths only.  The
metadata-server-to-storage-device control session is not optional in
this respect: {{sec-tight-coupling-control-session}} requires that
session to be mutually authenticated and integrity protected.

##  RPCSEC_GSS and Security Services

This document does not specify how RPCSEC_GSS {{RFC7861}} is
used between the client and a storage device in the loosely
coupled model, and the reasons differ between the two coupling
models.  Because the loosely coupled model uses synthetic
credentials that are managed by the metadata server rather than
shared with the storage device, a full RPCSEC_GSS integration
would require protocol work (RPCSEC_GSSv3 structured privilege
assertions, per {{RFC7861}}) on all three of the metadata
server, the storage device, and the client.  In the tightly
coupled model the principal used to access the data file is the
same as the one used to access the metadata file, so
RPCSEC_GSS applies unchanged.  The two subsections below treat
each model in turn.

###  Loosely Coupled

RPCSEC_GSS version 3 (RPCSEC_GSSv3) {{RFC7861}} contains facilities
that would allow it to be used to authorize the client to the storage
device on behalf of the metadata server.  Doing so would require
that each of the metadata server, storage device, and client would
need to implement RPCSEC_GSSv3 using an RPC-application-defined
structured privilege assertion in a manner described in {{Section
4.9.1 of RFC7862}}.  The specifics necessary to do so are not
described in this document.  This is principally because any such
specification would require extensive implementation work on a wide
range of storage devices, which would be unlikely to result in a
widely usable specification for a considerable time.

As a result, the layout type described in this document will not
provide support for use of RPCSEC_GSS together with the loosely
coupled model.  However, future layout types could be specified,
which would allow such support, either through the use of RPCSEC_GSSv3
or in other ways.

###  Tightly Coupled

With tight coupling, the principal used to access the metadata file
is exactly the same as used to access the data file.  The storage
device can use the control protocol to validate any RPC credentials.
As a result, there are no security issues related to using RPCSEC_GSS
with a tightly coupled system.  For example, if Kerberos V5 Generic
Security Service Application Program Interface (GSS-API) {{RFC4121}}
is used as the security mechanism, then the storage device could
use a control protocol to validate the RPC credentials to the
metadata server.

##  Trusted Stateids {#sec-security-trust-stateid}

The Security Considerations of
{{I-D.haynes-nfsv4-trusted-stateids}} apply to the imported control
operations and this binding. They define authenticated issuer
scope, exact principal comparison, the AUTH_SYS trust limit,
confidentiality, replay, clock and retirement requirements, resource
limits, downgrade policy, and recovery-information disclosure.

A trusted stateid is data authorization, not a client-machine
identity or a common layout stateid. RPCSEC_GSS binds a
grant to one authenticated principal. AUTH_SYS over TLS authenticates
the machine but retains AUTH_SYS's uid/group trust assumptions.
A shared client tag does not transfer another user's authorization.
The identity and proxy rules in {{sec-tight-coupling-principal}}
preserve this distinction through writeback and repair.

Data server file ownership, modes, ACLs, or backend authorization
outcomes remain subject to this document's access-control rules.
The imported protocol does not allow a data server to skip required
file access checks. A metadata server's control authority is limited
to its authenticated issuer/filehandle scope; a clientid on the
control session is not that scope's authority.

Revocation completes after admitted I/O drains and the affected
chunk locks enter escrow under {{sec-tight-coupling-revocation}}.
An old in-flight write cannot finish after that completion barrier.
Chunk state and escrow recovery remain necessary even when trusted
authorization is successfully restored. The checksum trust limits
in {{Section 15.1 of I-D.haynes-nfsv4-flexfiles-v2-chunks}} and the repair validation rules
below apply independently of principal authorization.

A repair actor reconstructs and writes shards on behalf of other
clients via CHUNK_WRITE_REPAIR.  A malicious or buggy repair actor
is therefore a write path into data it did not originate; the
metadata server MUST validate repaired shards against the file's
registered checksum before accepting them, and integrity against a
malicious data server (as opposed to bit-flips) requires a
cryptographic checksum_algorithm together with transport security.
CHECKSUM_ALG_NONE and the CRC variants provide bit-flip detection
only.

#  IANA Considerations {#iana-considerations}

{{RFC8881}} introduced the "pNFS Layout Types Registry"; new layout
type numbers in this registry need to be assigned by IANA.  This
document defines a new layout type number: LAYOUT4_FLEX_FILES_V2
(see {{tbl_layout_types}}).

 | Layout Type Name      | Value | RFC      | How | Minor Versions |
 |---
 | LAYOUT4_FLEX_FILES_V2 | 0x6   | RFCTBD10 | L   | 1              |
{: #tbl_layout_types title="Layout Type Assignments"}

{{RFC8881}} also introduced the "NFSv4 Recallable Object Types
Registry".  This document defines new recallable objects for
RCA4_TYPE_MASK_FF2_LAYOUT_MIN and RCA4_TYPE_MASK_FF2_LAYOUT_MAX
(see {{tbl_recallables}}).

 | Recallable Object Type Name   | Value | RFC      |How| Minor Versions    |
 |---
 | RCA4_TYPE_MASK_FF2_LAYOUT_MIN | 20    | RFCTBD10 |L  | 1        |
 | RCA4_TYPE_MASK_FF2_LAYOUT_MAX | 21    | RFCTBD10 |L  | 1        |
{: #tbl_recallables title="Recallable Object Type Assignments"}

This document also requests IANA to register a new bit in the
"EXCHGID4_FLAG_*" flag space for the ExchangeID operation from
{{Section 18.35.3. of RFC8881}}  The requested value is
`0x00100000`, outside the existing MASK_PNFS block (0x00070000);
IANA MAY assign a different value at its discretion, in which
case the numeric value in {{fig-EXCHGID4_FLAG_USE_ERASURE_DS}}
and its uses throughout the document are updated to match the
assignment.

 | Flag Name                     | Value      | RFC      | Reference                                        |
 |---
 | EXCHGID4_FLAG_USE_ERASURE_DS  | 0x00100000 | RFCTBD10 | {{fig-EXCHGID4_FLAG_USE_ERASURE_DS}}, this doc  |
{: #tbl_exchgid_flags title="EXCHGID4 Flag Assignments"}

This document requests IANA to allocate an attribute number in
the NFSv4 attribute-number registry (see {{Section 20 of RFC8881}}).

 | Attribute Number | Attribute Name                  | RFC      | Reference                            |
 |---
 | 89               | FATTR4_CODING_BLOCK_SIZE        | RFCTBD10 | {{sec-fattr4_coding_block_size}}     |
{: #tbl_attribute_assignments title="NFSv4 Attribute Assignments"}

#  XDR Description of the Flexible File Version 2 Layout Type

This document contains the External Data Representation (XDR)
{{RFC4506}} description of the flexible file v2 layout.  The XDR
description is embedded in this document in a way that makes it simple
for the reader to extract into a ready-to-compile form.  The reader can
feed this document into the shell script in {{fig-extract}}, which
relies on the sh, grep, and sed utilities as specified by {{POSIX}},
to produce the machine-readable XDR description of the flexible file
v2 layout.

~~~ shell
#!/bin/sh
grep '^ *///' $* | sed 's?^ */// ??' | sed 's?^ *///$??'
~~~
{: #fig-extract title="extract.sh"}

That is, if the above script is stored in a file called "extract.sh"
and this document is in a file called "spec.txt", then the reader can
run the script as in {{fig-extract-example}}.

~~~ shell
sh extract.sh < spec.txt > flex_files2_prot.x
~~~
{: #fig-extract-example title="Example use of extract.sh"}

The effect of the script is to remove leading blank space from each
line, plus a sentinel sequence of "///".

XDR descriptions with the sentinel sequence are embedded throughout
the document.

Note that the XDR code contained in this document depends on types
from the NFSv4.2 nfs4_prot.x file {{RFC7863}} (which itself builds on
{{RFC5662}}).  This includes both nfs types that end with a 4, such
as offset4, length4, etc., as well as more generic types such as
uint32_t and uint64_t.

While the XDR can be appended to that from {{RFC7863}}, the various
code snippets belong in their respective areas of that XDR.


# XDR Assembly

The layout and chunk declarations are interdependent. Extract the
sentinel-marked declarations from both this document and
{{I-D.haynes-nfsv4-flexfiles-v2-chunks}} and insert them into the appropriate
parts of the NFSv4.2 XDR in {{RFC7863}}. Order declarations by their
type dependencies before compilation; concatenating either document
to the base file is insufficient. The operation and callback
dispatch blocks amend existing unions rather than define new ones.
The trusted stateid protocol supplies its own declarations and
dispatch amendments in {{I-D.haynes-nfsv4-trusted-stateids}}.

--- back

# Document Split {#sec-document-split}
{:numbered="false" removeInRFC="true"}

This document continues draft-haynes-nfsv4-flexfiles-v2 and its
revision history. Revision -10 retains the layout type, device
addressing, coupling bindings, striping, and layout lifecycle.
Requirements, the trusted stateid control protocol, chunk substrate,
encoding framework and registry, and individual encoding definitions
are specified in companion documents. Earlier monolithic revisions
remain available in the draft archive and source history.

# Acknowledgments
{:numbered="false"}

The contributors to the original flexible file v2 layout draft
made these specifications possible. The full acknowledgments
appear in {{I-D.haynes-nfsv4-flexfiles-v2-requirements}}.
