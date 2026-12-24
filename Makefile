LIBDIR := lib
INDEX_FORMAT := md
TEXT_PAGINATION := true
include $(LIBDIR)/main.mk

$(LIBDIR)/main.mk:
ifneq (,$(shell grep "path *= *$(LIBDIR)" .gitmodules 2>/dev/null))
	git submodule sync
	git submodule update --init
else
ifneq (,$(wildcard $(ID_TEMPLATE_HOME)))
	ln -s "$(ID_TEMPLATE_HOME)" $(LIBDIR)
else
	git clone -q --depth 10 -b main \
	    https://github.com/martinthomson/i-d-template $(LIBDIR)
endif
endif

.PHONY: ci check-source xdr
ci: all check-source xdr

check-source:
	python3 tools/check-source.py draft-haynes-nfsv4-flexfiles-v2.md

xdr: draft-haynes-nfsv4-flexfiles-v2.x

draft-haynes-nfsv4-flexfiles-v2.x: draft-haynes-nfsv4-flexfiles-v2.md
	python3 -c 'import re; from pathlib import Path; print("\n".join(re.sub(r"^\s*/// ?", "", line) for line in Path("$<").read_text().splitlines() if re.match(r"^\s*///", line)))' > $@
