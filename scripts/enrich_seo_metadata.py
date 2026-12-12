#!/usr/bin/env python3
"""Add consistent SEO metadata to substantive Markdown pages."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skip = {'.git', '.venv', 'site', 'docs'}

def title_from_text(text, fallback):
    match = re.search(r'^#\s+(.+)$', text, re.M)
    return match.group(1).strip() if match else fallback

def description_for(path, title):
    parent = path.parent.name.replace('-', ' ')
    if path.name == 'README.md':
        if path.parent == root:
            return 'A practical TOGAF 10 enterprise architecture and AI blueprint for omnichannel retail, including ADM, architecture governance, catalogues, templates and case studies.'
        return f'Review the RetailNova {parent} architecture repository section, including scope, artefacts, relationships and navigation.'
    return f'Read the RetailNova {title.lower()} architecture artefact for an omnichannel retail enterprise transformation.'

for path in root.rglob('*.md'):
    if any(part in skip for part in path.parts):
        continue
    text = path.read_text(encoding='utf-8')
    fallback = path.stem.replace('-', ' ').title()
    title = title_from_text(text, fallback)
    description = description_for(path, title)

    if text.startswith('---\n'):
        end = text.find('\n---', 4)
        if end >= 0:
            block = text[4:end]
            block = re.sub(r'^title:.*\n?', f'title: "{title}"\n', block, flags=re.M)
            if re.search(r'^description:', block, re.M):
                block = re.sub(r'^description:.*$', f'description: "{description}"', block, flags=re.M)
            else:
                block += f'\ndescription: "{description}"'
            text = '---\n' + block.strip() + '\n---\n\n' + text[end + 4:].lstrip('\n')
    else:
        text = f'---\ntitle: "{title}"\ndescription: "{description}"\n---\n\n' + text

    path.write_text(text, encoding='utf-8')

print('SEO metadata enriched for Markdown pages')
