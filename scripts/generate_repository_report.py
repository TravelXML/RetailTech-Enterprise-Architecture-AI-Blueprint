from pathlib import Path
root=Path(__file__).resolve().parents[1]
print(sum(1 for p in root.rglob('*.md')),'Markdown files')