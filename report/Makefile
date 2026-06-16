LATEXMK ?= latexmk
MAIN ?= main

.PHONY: all clean

all:
	$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -outdir=build $(MAIN).tex
	cp build/$(MAIN).pdf $(MAIN).pdf

clean:
	$(LATEXMK) -c -outdir=build $(MAIN).tex
