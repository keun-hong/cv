.PHONY: all clean yaml cv

all: cv

# Step 1: Generate LaTeX from YAML
yaml:
	@echo "==> Generating LaTeX from YAML data..."
	python3 scripts/yaml_to_latex.py

# Auto-generate date suffix (YYMMDD)
DATE := $(shell date +%y%m%d)
OUTNAME = CV_KeunHongSon_$(DATE)

# Step 2: Compile PDF (runs yaml first, moves old PDFs to previous/)
cv: yaml
	@echo "==> Moving old PDFs to previous/..."
	@mkdir -p previous
	@for f in CV_KeunHongSon_*.pdf; do \
		if [ -f "$$f" ] && [ "$$(basename $$f)" != "$(OUTNAME).pdf" ]; then \
			mv "$$f" previous/; \
			echo "  Moved: $$(basename $$f) -> previous/"; \
		fi; \
	done
	@echo "==> Compiling CV..."
	xelatex -interaction=nonstopmode -output-directory=build -jobname=$(OUTNAME) cv.tex
	xelatex -interaction=nonstopmode -output-directory=build -jobname=$(OUTNAME) cv.tex
	@mv build/$(OUTNAME).pdf ./$(OUTNAME).pdf
	@echo "==> Done! Output: $(OUTNAME).pdf"

# Clean auxiliary files
clean:
	rm -f build/*.aux build/*.log build/*.out build/*.fls build/*.fdb_latexmk
	rm -f generated/*.tex

# Clean everything including PDF
distclean: clean
	rm -f CV_KeunHongSon_*.pdf
	rm -f build/CV_KeunHongSon_*.pdf
