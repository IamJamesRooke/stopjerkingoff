# Instructions for agents working on this book

*The Liar and the Little Monster: The Lazy Way to Quit Porn and the Dirty Little Habits That Come with It.* Live at nomoremonster.com. This file is the one source of rules. If another note disagrees with it, this file wins. Change it when the author changes a rule.

Other files only add detail: `editorial/VOICE.md` (voice, with a before and after), `CONTRIBUTING.md` (the short version for outside contributors), and the READMEs in `research/`, `site/cover/` and `worker/` (how those parts work). Notes in `research/` are old evidence, not rules.

## The aim

A book that breaks the habit, gets read to the end, and ends with a man saying one plain No and meaning it. The No has one aim: lust stops making his decisions.

## Where things are

| What | Where |
| --- | --- |
| The book | `chapters/`, one Markdown file per chapter. File names do NOT give the order. |
| Chapter order | `_bookdown.yml`. Three lists (html, latex, epub). A chapter added, cut or moved changes all three. |
| Chapter list with titles, parts, lengths | `editorial/BOOK-MAP.md`. Rebuild it with `python3 tools/book_map.py` after structure changes. |
| Introduction | `chapters/00-introduction.md`, pulled in by `index.Rmd`. |
| Part titles | A `# (PART\*) Title {-}` line at the top of the first chapter file of each part. |
| Website-only pages | `pages/` (FAQ, About, Why this book, For pastors). |
| Drawings | `images/illustrations/` (PNG, plus the SVG it was rendered from). How to make one: "The pictures" below. |
| Website alt text | `site/alt-text.tsv`. A new drawing needs a line there. Chapters keep empty alt text on purpose. |
| Website skin and scripts | `site/`, applied by `tools/reskin.py` (runs last in `build.sh`). |
| Search tags, sitemap | `tools/seo.py`. Old-link redirects: `site/redirects.txt` (a cut or renamed chapter gets a line, old page to the page that now answers its lie). |
| Cover and share image | `site/cover/` (see its README). |
| Narrator's script | `python3 tools/audio_script.py OUT_DIR` writes one text file per chapter. |
| Voice rules in full | `editorial/VOICE.md`. |
| Sources and quote checks | `research/`. Chapter files hold book text only. |
| Feedback box | `worker/` (Cloudflare Worker; edits must be pasted into Cloudflare by hand; see its README). |
| Checks | `python3 tools/check.py`: lists, title lines, image paths, alt text, HTML comments, plus style warnings. |

### How the website is built

`build.sh` runs bookdown (gitbook HTML), then, in order: `tools/seo.py` (search tags, sitemap, `llms.txt`), `tools/reader.py` (chapter meta line, next-chapter card, homepage hero), `tools/redirects.py`, `tools/webperf.py` (WebP drawings, self-hosted fonts, alt text, share cards via `tools/cards.py`) and last `tools/reskin.py`, which throws away gitbook's theme and wraps each page in the site's own skin (`site/app.css`, `site/app.js`, `site/sw.js`). The PDF uses `preamble.tex` and `tools/dropcap.lua`, `tools/illustration.lua`; the EPUB uses `epub.css`, `epub-metadata.xml` and `tools/epub.lua`.

## Build and ship

- Every push to `main` rebuilds the website (`.github/workflows/build.yml`, about three minutes). When chapters, drawings or the print and EPUB design change, `formats.yml` also rebuilds the PDF and EPUB, stores them on the release tagged `formats`, and redeploys the site. It also runs nightly and on demand.
- There is no R on most agent machines, so you cannot build locally. Run `python3 tools/check.py` before every push; it must report 0 errors. After a chapter is added, cut or moved, also run `python3 tools/book_map.py` and add a line to `site/redirects.txt` for any page that went away.
- Work on a branch, open a pull request, merge it yourself with squash (`gh api -X PUT repos/IamJamesRooke/stopjerkingoff/pulls/N/merge -f merge_method=squash`). The author has said not to ask before merging book edits. Then check that the build run on `main` passed.
- Don't ask the author what the repository or its history already answers. Decide from history and say what you decided.
- A redrawn picture gets a NEW file name (the site caches drawings).

## How to write

- A man talking to a friend across a table. Contractions. Short sentences. Concrete verbs. Repetition on purpose. No ellipses, no em-dashes. Swearing stops at "ass".
- Every line must sound good read aloud. There will be an audiobook.
- American spelling and idiom, plain enough for a non-native reader.
- Explain every literary, biblical or cultural reference in place, in a clause.
- Never send the reader back or forward ("as we saw", "see chapter"). Restate.
- One move per section. Each paragraph follows the last.
- One lie per chapter, in the reader's own words, taken apart, ending free and without pressure.
- Humor mocks the habit and the Liar. Never the reader, never women.
- No tempting detail about sexual scenes.
- Evergreen: no URLs, no helpline numbers, no "these days". A dated fact carries its year. "Today" meaning the reader's own day is fine.
- Invent no facts, studies, statistics or quotes. Bible quotes are World English Bible, word for word, checked against the text. If you cannot check a verse, paraphrase it and say whose words they are.
- Anonymous described men, not named real people, as examples.
- Chapters stay under about 1,500 words.

## The pictures

- **The Little Monster:** a pest the size of a house cat in the back room upstairs. He only bangs and gets fed. He never speaks. He is starved and carried out, never fought or killed.
- **The Liar:** a flabby slob in the yard under the window. He tells every lie, in the reader's own voice. Keep him in sight in every chapter, to the end. "The devil" appears only for faith points and quotations.
- **The house, the plate, the stairs, the locked door.** After the No, the pest can only ring the phone.
- **The film you run in your head:** fantasy. The man is the director, and the woman in it never agreed.
- Keep every picture consistent across the book. Adult women in drawings must read clearly as grown women.
- A long stretch with no picture (roughly 450 words or more) is a reason to add a drawing. Drawings are cheap; no need to ask.

### Making a drawing

1. Write a small script in `tools/` (copy the shape of `tools/draw_intro_breaks.py`, the newest). It imports the shared helpers: `tools/draw_devil_v3.py` (the man, the Liar as `soy()`, the Little Monster as `monster()`, the panel and paper texture) through `tools/draw_liar_lies.py` (speech bubbles, the house, grass, a phone). Older scripts are history; the committed SVG is the source of truth for each drawing.
2. Write the SVG into an empty scratch folder and render it there: `NODE_PATH=$(npm root -g) node tools/render_png.js DIR` (it renders every SVG in DIR at 2x with a transparent background). If a PNG comes out with white corners, run `python3 tools/fix_png_corners.py FILE.png`.
3. Copy the SVG and PNG into `images/illustrations/` under a NEW name, add the line `![](images/illustrations/NAME.png){.illustration width=80%}` to the chapter, add a line to `site/alt-text.tsv`, and run `tools/check.py`.

## The method

- Seeing through the lies. No willpower, no vows, no counters, no streaks, no cutting down, no substitutes.
- A slip is not a reset. Never praise a half-step.
- Core lines stay: "you can't fail", "no benefit at all", "just once does not exist".
- Lust is wider than porn: the hand, apps, texting matches, the second look, scrolling, fantasy, hookups, paying for it. Keep the whole range in view.

## Standing decisions by the author

- **The narrator is not a Christian** and never claims to be. Beside every claim about God, put a plain reason.
- **Faith is the backbone, not the banner.** Quote the Bible freely. Don't keep naming "Christian" or "Christianity", and never hint a man must be one to use the book. Attribute a faith claim to the Bible where it says so, otherwise to "believers". The advice wins on its own fruits. The For Pastors page may speak to churches.
- **The book is silent on the author's own success or failure.** It is a manual. Do not add where he stands, and do not add details of his life beyond what "Who Is Telling You This" already says.
- **The final No is narrow.** It covers lust in every form. The prayer also says "any bed outside marriage"; the plain version does not, and a man who holds that line adds it himself.
- **The marriage line is the book's stand, argued, never ordered.** Sex belongs in marriage; the word is "wife". A reader may disagree and keep reading.
- **How a man handles his wife is outside the book's scope.** Give the Bible's answer where there is one, or "this book's advice" with its reason. Never an order. Ending an affair is part of the No.
- **What a man does with his own wife or girlfriend is not the book's to judge.** No chapter on the couple's bed, a photo she sends, or a cold marriage beyond a short answer to "she never wants me, so the screen is fair". The marriage line is still argued, once, in Where the Line Is.
- **Paying for sex stops even where it is legal.** Legal is not the test.
- **No translation** until the author says the English text is final.
- **Credit the source in place.** *The Easy Peasy Way to Quit Porn* by Hackauthor², from Allen Carr's Easyway, is named and linked in the body of "Who Is Telling You This". Never move that credit to the back only, and don't cut the names in a trim. Keep the CC BY-SA credit. Don't pitch the book as "free".
- **The narrator's own story** is what "Who Is Telling You This" and the Introduction already say. The list of sedatives in the Introduction (drink, weed, pills and the rest) belongs to "another man", never to the narrator.
- **One EPUB, one PDF, one website.** No separate listening edition. The narrator's script comes from `tools/audio_script.py`.
- **Keep the website small.** Few additions; show a small version before building anything big. The "3 AM" page was tried and scrapped: don't rebuild it.
- No note to women in the Introduction. "Never again" means never, as it would with heroin: no planned exceptions.
- **Privacy:** this repository is public and the book is anonymous. Never write the author's name, his reactions or his reports in chapter text, comments, commit messages or pull requests.
- The author prefers deleting clutter to archiving it, and short questions to long documents.

## Notes in chapters

Chapter files hold the book's text and nothing else. Do not add change notes or source lists as HTML comments; say why in the pull request, and put sources in `research/`. Git history keeps what was cut.
