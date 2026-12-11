# The Liar and the Little Monster: The Lazy Way to Quit Porn and the Dirty Little Habits That Come with It

**Read it at [nomoremonster.com](https://nomoremonster.com/)**, online or as a PDF or EPUB.

A book for men who want to stop masturbating, quit porn and stop making bad decisions about women, without willpower or shame. It is inspired by [EasyPeasy](https://easypeasymethod.org/) and built on the Bible, for anyone who wants out, whatever they believe.

The text is open. Suggestions, corrections and pull requests are welcome: see **[CONTRIBUTING.md](CONTRIBUTING.md)**.

## How the repository is laid out

| Path | What it holds |
| --- | --- |
| `chapters/` | The book itself, one Markdown file per chapter. The reading order is set in `_bookdown.yml`, not by the file names. `00-introduction.md` is the Introduction. |
| `pages/` | Website-only pages: the FAQ, the About page, "Why this book" and "For pastors". They are not in the PDF or EPUB. |
| `index.Rmd` | The book's settings (title, description, language) and the website's cover and download buttons. |
| `_bookdown.yml` | The chapter order for the website, the PDF and the EPUB. A new chapter must be added to all three lists. |
| `_output.yml` | Output settings for the website, the PDF and the EPUB. |
| `site/`, `tools/reskin.py` | Website design and scripts (contents, reading settings, visitor count, feedback box). |
| `preamble.tex`, `tools/dropcap.lua` | The print design of the PDF (5.5 × 8.5 in trade paperback). |
| `epub.css`, `epub-metadata.xml`, `tools/epub.lua` | The EPUB design and metadata. |
| `tools/` | Build steps run by `build.sh` (`seo.py`, `reader.py`, `redirects.py`, `webperf.py`, `cards.py`, `reskin.py`), the pandoc filters (`*.lua`), the checker (`check.py`), the narrator's script (`audio_script.py`), the book map (`book_map.py`) and the drawing scripts (`draw_*.py`). |
| `images/` | Cover, logo, share image and the drawings (`images/illustrations/`). |
| `editorial/` | The voice rules and the book map (every chapter, in order). |
| `CLAUDE.md` | The rules for anyone, human or AI, who edits the book. |
| `research/` | Sources, testimonies and quote checks behind the book. |
| `worker/` | An optional Cloudflare Worker for the website's feedback box. |

## Build it yourself

You need [R](https://www.r-project.org/), [pandoc](https://pandoc.org/) and, for the PDF, a LaTeX install with XeLaTeX (for example [TinyTeX](https://yihui.org/tinytex/)).

```sh
Rscript -e 'install.packages(c("bookdown", "rmarkdown"))'
./build.sh                    # website, EPUB and PDF, into _book/
BUILD_FORMATS=0 ./build.sh    # website only (much faster)
```

Open `_book/index.html` in a browser to read the result.

## How it is published

- Every push to `main` rebuilds the website and publishes it to GitHub Pages ([`build.yml`](.github/workflows/build.yml)).
- The PDF and EPUB are rebuilt by [`formats.yml`](.github/workflows/formats.yml) whenever the book text changes, every night, and on demand. It stores them on the `formats` release, and the website serves them from there.

Without R you can still check a change: `python3 tools/check.py` confirms every chapter is listed, every title line and image path is right, and flags style slips.

## License

- **Book text:** [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (CC BY-SA 4.0). You may copy, share, print, translate and adapt it, for any purpose, as long as you give credit and release your version under the same license. Quoted testimonies and quotations from other writers belong to their authors and are not covered by this license.
- **Build code:** GPLv3 (adapted from the EasyPeasy repository). See [LICENSE](LICENSE).
- **Scripture:** quotations are from the World English Bible Updated (eBible.org), which is in the public domain and prints "the LORD" for God's name.

## Credits

The structure and method are inspired by [*EasyPeasy*](https://easypeasymethod.org/) by Hackauthor² (CC BY-SA 4.0, [source](https://gitlab.com/snuggy/easypeasy)), which is itself based on Allen Carr's Easyway method. This book is not affiliated with or endorsed by either. Full credits are in the book's [Attribution](chapters/attribution.md) chapter.
