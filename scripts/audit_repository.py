#!/usr/bin/env python3
from pathlib import Path
import re, json, sys
root=Path(__file__).resolve().parents[1]
issues=[]
for p in root.rglob('*'):
    if p.is_file() and p.suffix in ('.md','.csv','.yaml','.yml','.json'):
        try:
            text=p.read_text(encoding='utf-8')
        except Exception as e:
            issues.append(f'{p.relative_to(root)}: unreadable: {e}')
            continue
        if p.suffix=='.md':
            for target in re.findall(r'\]\(([^)]+)\)', text):
                if '://' in target or target.startswith('mailto:'): continue
                target=target.split('#')[0].strip()
                if not target: continue
                resolved=(p.parent/target).resolve()
                if not resolved.exists(): issues.append(f'{p.relative_to(root)}: broken link {target}')
        if p.suffix=='.json':
            try: json.loads(text)
            except Exception as e: issues.append(f'{p.relative_to(root)}: invalid JSON: {e}')
# Detect duplicate substantive frontmatter IDs.
ids={}
for p in root.rglob('*'):
    if 'docs' in p.parts:
        continue
    if p.is_file() and p.suffix=='.md':
        text=p.read_text(encoding='utf-8',errors='ignore')
        match=re.search(r'^---\s*$\n.*?^id:\s*["\']?([^"\'\n]+)',text,re.M|re.S)
        if match:
            ident=match.group(1).strip()
            ids.setdefault(ident,[]).append(p.relative_to(root).as_posix())
for ident,locs in ids.items():
    if len(locs)>1:
        issues.append(f'duplicate substantive ID {ident}: {locs}')
print('Architecture repository validation')
print('Issues:',len(issues))
for issue in issues[:200]: print(issue)
sys.exit(1 if issues else 0)
