#!/usr/bin/env python3
"""Check standalone draft structure and cross-reference mechanics."""
import re
import sys
from pathlib import Path

def main():
 p=Path(sys.argv[1]);s=p.read_text(); errors=[]
 front=s.split('--- abstract',1)[0]
 anchors=[a or b for a,b in re.findall(r"\{#([\w-]+)\}|\{:\s*#([\w-]+)",s)]
 refs=set(re.findall(r"^  ([^ :]+):",front,re.M))|{'RFC2119','RFC8174'}
 for a in set(anchors):
  if anchors.count(a)>1:errors.append('duplicate anchor: '+a)
 for token in re.findall(r"\{\{([^{}]+)\}\}",s):
  token=' '.join(token.split()).lstrip('?!')
  if token.startswith('Section '):token=token.split(' of ')[-1]
  if token not in refs and token not in anchors:errors.append('unresolved reference: '+token)
 for title in ('Introduction','Requirements Language','Security Considerations','IANA Considerations'):
  if not re.search(r'^# +'+title+r'(?: |$)',s,re.M):errors.append('missing '+title)
 if '{::boilerplate bcp14-tagged}' not in s:errors.append('missing BCP 14 boilerplate')
 if not s.isascii():errors.append('non-ASCII source')
 if any(l.rstrip()!=l for l in s.splitlines()):errors.append('trailing whitespace')
 for area in (s.split('--- abstract')[1].split('--- note')[0],s.split('--- middle')[1].split('--- back')[0]):
  first=re.search(r'\bpNFS\b',area);expand=re.search(r'Parallel\s+NFS\s+\(pNFS\)',area)
  if first and not (expand and expand.start()<=first.start()<expand.end()):errors.append('pNFS not expanded at first use')
 if errors:print('\n'.join(errors),file=sys.stderr);return 1
 print(p.name+': structure, ASCII, and references checked');return 0
if __name__=='__main__':sys.exit(main())
