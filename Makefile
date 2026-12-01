.PHONY: all arxiv nature bundle

all: arxiv nature

arxiv:
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex

nature:
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build nature.tex

bundle: all
	python3 scripts/bundle.py
