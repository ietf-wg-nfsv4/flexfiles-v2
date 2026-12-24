# Parallel NFS (pNFS) Flexible File Layout Version 2

This is the continuing base specification, draft-haynes-nfsv4-flexfiles-v2.
Revision -10 retains the layout core and references the extracted
companion specifications. The original name and revision history are
preserved. The monolithic source is available at commit c3bf1ac8c101.

## Build

Use make for paginated text and HTML, make pdf for the matching PDF,
and make next for numbered XML and text suitable for submission.
The XDR declarations in this base and the chunk document are
interdependent; see their XDR Assembly sections.

## Active family

- [draft-haynes-nfsv4-trusted-stateids](https://github.com/loghyr/trusted-stateids)
- [draft-haynes-nfsv4-flexfiles-v2](https://github.com/ietf-wg-nfsv4/flexfiles-v2)
- [draft-haynes-nfsv4-flexfiles-v2-requirements](https://github.com/loghyr/flexfiles-v2-requirements)
- [draft-haynes-nfsv4-flexfiles-v2-chunks](https://github.com/loghyr/flexfiles-v2-chunks)
- [draft-haynes-nfsv4-flexfiles-v2-encoding-registry](https://github.com/loghyr/flexfiles-v2-encoding-registry)
- [draft-haynes-nfsv4-flexfiles-v2-rs-vandermonde](https://github.com/loghyr/flexfiles-v2-rs-vandermonde)
- [draft-haynes-nfsv4-flexfiles-v2-mojette](https://github.com/loghyr/flexfiles-v2-mojette)
- [draft-haynes-nfsv4-flexfiles-v2-passthrough](https://github.com/loghyr/flexfiles-v2-passthrough)
- [draft-haynes-nfsv4-flexfiles-v2-replicated](https://github.com/loghyr/flexfiles-v2-replicated)
- [draft-haynes-nfsv4-flexfiles-v2-xor-parity](https://github.com/loghyr/flexfiles-v2-xor-parity)
- [draft-haynes-nfsv4-flexfiles-v2-linux-md-raid](https://github.com/loghyr/flexfiles-v2-linux-md-raid)
- [draft-haynes-nfsv4-flexfiles-v2-proxy-server](https://github.com/ietf-wg-nfsv4/flexfiles-v2-proxy-server)
- [draft-haynes-nfsv4-flexfiles-v2-delta-writes](https://github.com/ietf-wg-nfsv4/flexfiles-v2-delta-writes)

The separately named flexfiles-v2-layout extraction candidate is retired.
The six planned tracks are Trusted Stateids; Requirements; Registry
and six encoding specifications; Base and Chunks; Proxy Server; and
Delta Writes. The encoding track is independent of the consuming
protocols. Proxy and Delta depend on the core, without a dependency
from core to either extension. Base and Chunks form the only
multi-document normative cycle. Exact edges and submission versions
are recorded in the Requirements repository's PUBLICATION-PLAN.md
and PUBLICATION-PLAN.json.
The publication plan and reference checker are maintained in
[Requirements](https://github.com/loghyr/flexfiles-v2-requirements).
