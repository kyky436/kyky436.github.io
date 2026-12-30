.PHONY: all
all:
	python3 build.py
	python3 export_pdf.py
	python3 compact_pdf.py
