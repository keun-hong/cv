# Curriculum Vitae — Keun Hong Son, Ph.D.

Academic CV managed with LaTeX + YAML, version-controlled via Git.

## Structure

```
cv/
├── CV_KeunHongSon.pdf          # Latest PDF (stable name for web linking)
├── previous/                   # Dated archive (CV_KeunHongSon_YYMMDD.pdf per build)
├── cv.tex                      # Main LaTeX document
├── cv-style.sty                # Custom style package
├── data/                       # CV content in YAML format (edit these!)
│   ├── personal.yaml
│   ├── education.yaml
│   ├── experience.yaml
│   ├── publications.yaml
│   ├── presentations.yaml
│   ├── awards.yaml
│   ├── media.yaml
│   ├── teaching.yaml
│   ├── activities.yaml
│   ├── skills.yaml
│   ├── memberships.yaml
│   ├── references.yaml
│   ├── research_interests.yaml
│   └── image/                  # Logo PNGs and profile photo
├── scripts/
│   └── yaml_to_latex.py        # YAML → LaTeX converter
├── generated/                  # Auto-generated .tex files (don't edit)
├── build/                      # LaTeX intermediate files (aux, log, etc.)
├── Makefile
└── .gitignore
```

## How to Update

1. Edit the relevant YAML file in `data/`
2. Run `make cv`
3. The latest PDF is always at the repo root as `CV_KeunHongSon.pdf` (stable filename — safe to link from a personal website).

Every build also drops a dated archive copy `CV_KeunHongSon_YYMMDD.pdf` into `previous/`.

## Requirements

- Python 3 with PyYAML (`pip install pyyaml`)
- XeLaTeX (TeX Live recommended)
- TeX Gyre Termes font (included in TeX Live)

## Quick Start

```bash
# Install dependencies (if needed)
pip install pyyaml

# Build CV
make cv

# Clean intermediate files
make clean

# Clean everything including PDFs
make distclean
```

## Adding a New Publication

Edit `data/publications.yaml` and add an entry under `first_author` or `co_author`:

```yaml
  - authors: "Son KH and Cho J"
    year: 2026
    title: "Your new paper title."
    journal: "Nature"
    doi: "https://doi.org/10.xxxx/xxxxx"
```

Then run `make cv` to rebuild. The author name "Son KH" / "Son K" is automatically bolded.

## Features

- **YAML data separation**: All CV content lives in editable YAML files
- **Stable + dated output**: Root has a stable `CV_KeunHongSon.pdf` for web links; `previous/` keeps a dated `CV_KeunHongSon_YYMMDD.pdf` archive per build. The header "Updated" date reflects the build date.
- **Hyperlinked entries**: DOI links on publications, URLs on media and administrative roles
- **Custom header**: Profile photo, social/academic icons (GitHub, X, LinkedIn, ORCID, Google Scholar, YouTube)
- **Page break protection**: `needspace` prevents orphaned section headers at page bottoms
