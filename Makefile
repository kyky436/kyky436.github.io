.PHONY: all
all:
	python3 build.py
	python3 social.py
	python3 export_pdf.py
	python3 compact_pdf.py
	cp pdf/Karina-Yang-Portfolio-Compact.pdf pdf/Karina-Yang-Product-Design-Portfolio.pdf
