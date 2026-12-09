#!/usr/bin/env python3
"""Build a narrator's script of the book: plain text, one file per chapter.

Usage: python3 tools/audio_script.py OUT_DIR
Reads the epub chapter list in _bookdown.yml. Drawings are dropped, part and
chapter titles become spoken lines, each chapter's opening italic line (the
lie the chapter answers) is introduced out loud, capitals are lowered, and
Markdown marks are removed. Paper text is not changed.
"""
import os, re, sys

# Spoken lead-ins for opening lines that are not simply "the lie".
LEADS = {
    "01b2-i-could-stop-any-time.md": "Maybe this is your line.",
    "14i-all-in.md": "The Liar says,",
    "24-will-it-be-harder-for-me.md": "One man says,",
    "22a1-whose-voice-is-that.md": "A man says,",
}
SKIP = {"attribution.md", "34-appendix-resources.md"}  # need a spoken credits version
PAUSE = '<break time="2.5s" />'


def chapter_files():
    y = open("_bookdown.yml").read()
    m = re.search(r"epub:\s*\n((?:\s+- .*\n)+)", y)
    files = [f for f in re.findall(r'"([^"]+)"', m.group(1)) if f.startswith("chapters/")]
    return ["chapters/00-introduction.md"] + [f for f in files if "00-introduction" not in f]


def sentence_case(t):
    t = t.lower()
    t = re.sub(r"(^|[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), t)
    return re.sub(r"\bi\b", "I", t)


def speak(path):
    name = os.path.basename(path)
    s = re.sub(r"<!--.*?-->", "", open(path).read(), flags=re.S)
    out, seen_title, want_epigraph = [], False, False
    for line in s.split("\n"):
        line = line.rstrip()
        if re.match(r"!\[.*?\]\(.*?\)", line):
            continue
        m = re.match(r"# \(PART\\?\*\) (.*?)\s*\{.*\}$", line)
        if m:
            out += ["Part: " + m.group(1) + ".", ""]
            continue
        m = re.match(r"# (.*?)\s*(\{.*\})?$", line)
        if m and not seen_title:
            out += [m.group(1).rstrip(".") + ".", ""]
            seen_title, want_epigraph = True, True
            continue
        m = re.match(r"#{2,} (.*?)\s*(\{.*\})?$", line)
        if m:
            t = m.group(1)
            out += ["", t if t[-1] in ".?!\"”" else t + ".", ""]
            continue
        if want_epigraph and line.strip():
            want_epigraph = False
            if re.fullmatch(r"\*[^*]+\*", line.strip()):
                line = LEADS.get(name, "The lie says,") + " " + line.strip()
        line = re.sub(r"^>\s?", "", line)
        line = re.sub(r"^\d+\.\s+", "", line)
        line = re.sub(r"^[-*]\s+", "", line)
        line = re.sub(r"\*\*([^*]+)\*\*", lambda m: sentence_case(m.group(1)) if m.group(1).isupper() else m.group(1), line)
        line = re.sub(r"\*([^*]+)\*", r"\1", line)
        line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
        line = re.sub(r"\{[-#.][^}]*\}", "", line)
        line = line.replace("LORD", "Lord").replace("\\", "")
        if "Go on. I'll wait." in line:
            line = line.replace("Go on. I'll wait.", "Go on. I'll wait. " + PAUSE + " " + PAUSE)
        out.append(line)
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"
    return text


def main():
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    whole, n = [], 0
    for f in chapter_files():
        if os.path.basename(f) in SKIP:
            continue
        n += 1
        text = speak(f)
        slug = re.sub(r"^[0-9a-z]+?-", "", os.path.basename(f)[:-3]) if False else os.path.basename(f)[:-3]
        open(os.path.join(out_dir, f"{n:02d}-{slug}.txt"), "w").write(text)
        whole.append(text)
    open(os.path.join(out_dir, "00-whole-book.txt"), "w").write("\n\n".join(whole))
    words = sum(len(t.split()) for t in whole)
    print(f"{n} chapters, {words} words, about {words/150/60:.1f} hours at 150 words a minute")


if __name__ == "__main__":
    main()
