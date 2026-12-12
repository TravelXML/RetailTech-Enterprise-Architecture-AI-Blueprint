setup:
	python3 -m pip install -r requirements.txt
serve:
	mkdocs serve
build:
	mkdocs build --strict
validate:
	python3 scripts/audit_repository.py
diagrams:
	python3 scripts/generate_diagram_gallery.py
indexes:
	python3 scripts/generate_indexes.py
report:
	python3 scripts/generate_repository_report.py
seo:
	python3 scripts/enrich_seo_metadata.py
sample-data:
	python3 scripts/generate_sample_data.py
