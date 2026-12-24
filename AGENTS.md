# Continuing flexible file v2 base specification

Follow the parent IETF instructions, the IETF draft skill, and STYLE.md.
Keep draft-haynes-nfsv4-flexfiles-v2 as the base identity and continue
its revision history. Revision -10 contains the reduced layout core;
companion documents own the extracted protocol definitions.

SOURCE-MAP.json records extraction from monolithic commit c3bf1ac8c101.
The generator and family checks live in ../flexfiles-v2-requirements.
Use the recorded source revision when reproducing the split; the
working source is now the reduced base rather than the monolith.

Build numbered submissions with make next. Check source with make
check-source. Base and chunk XDR declarations are interdependent and
must be assembled as their XDR Assembly sections specify. Preserve
assigned values and make substantive protocol changes in separate
commits.
