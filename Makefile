.PHONY: all clean yaml cv

all: cv

# Step 1: Generate LaTeX from YAML
yaml:
	@echo "==> Generating LaTeX from YAML data..."
	python3 scripts/yaml_to_latex.py

# Auto-generate date suffix (YYMMDD)
DATE := $(shell date +%y%m%d)
OUTNAME = CV_KeunHongSon_$(DATE)

# Step 2: Compile PDF (runs yaml first; writes stable CV_KeunHongSon.pdf at root,
# dated archive CV_KeunHongSon_YYMMDD.pdf into previous/)
cv: yaml
	@mkdir -p previous
	@echo "==> Sweeping any stray dated PDFs at root into previous/..."
	@for f in CV_KeunHongSon_*.pdf; do \
		if [ -f "$$f" ]; then \
			mv "$$f" previous/; \
			echo "  Moved: $$f -> previous/"; \
		fi; \
	done
	@echo "==> Compiling CV..."
	xelatex -interaction=nonstopmode -output-directory=build -jobname=$(OUTNAME) cv.tex
	xelatex -interaction=nonstopmode -output-directory=build -jobname=$(OUTNAME) cv.tex
	@cp build/$(OUTNAME).pdf previous/$(OUTNAME).pdf
	@cp build/$(OUTNAME).pdf ./CV_KeunHongSon.pdf
	@echo "==> Done!"
	@echo "  ./CV_KeunHongSon.pdf       (stable name for web linking)"
	@echo "  previous/$(OUTNAME).pdf   (dated archive)"

# Clean auxiliary files
clean:
	rm -f build/*.aux build/*.log build/*.out build/*.fls build/*.fdb_latexmk
	rm -f generated/*.tex

# Clean everything including PDF
distclean: clean
	rm -f CV_KeunHongSon.pdf CV_KeunHongSon_*.pdf
	rm -f build/CV_KeunHongSon*.pdf
