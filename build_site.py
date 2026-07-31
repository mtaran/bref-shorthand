# -*- coding: utf-8 -*-
"""Build a single self-contained HTML page for the bref shorthand system.

Covers the rules, the core vocabulary, the full phrase list and the reading
practice. The 11,660-word dictionary is deliberately left out — it belongs in
the Anki deck, not on a reference page.

Run:  python3 build_site.py
"""

import html
import os

import rules as R

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source")
OUT = os.path.join(HERE, "index.html")

REDDIT = ("https://www.reddit.com/r/shorthand/comments/esjhdk/bref_shorthand/")
DRIVE = ("https://drive.google.com/drive/folders/"
         "1PZcAYhusYGpaLHwMUBAdZURA25lKk2Mu?usp=sharing")


# --------------------------------------------------------------------------- #
# Source data
# --------------------------------------------------------------------------- #

def _pairs(path, english_first):
    out = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line or "=" not in line:
                continue
            left, right = (x.strip() for x in line.split("=", 1))
            if not left or not right:
                continue
            out.append((left, right) if english_first else (right, left))
    return out


WORDS = dict(_pairs(os.path.join(SRC, "11661 WORDS FORWARD.txt"), True))
_REV = dict(_pairs(os.path.join(SRC, "11661 WORDS REVERSED.txt"), False))
# The phrase list is brief-first in the FWD file; REV is phrase-first.
PHRASES = dict(_pairs(os.path.join(SRC, "3041 PHRASESREV.txt"), True))

WORDS["exam"] = "xm"                        # source typo: "exam = xmexam = xm"
WORDS["government"] = _REV["government"]    # FORWARD gvr vs REVERSED gvt

print(f"loaded {len(WORDS)} words, {len(PHRASES)} phrases")


def e(s):
    return html.escape(str(s), quote=True)


def brief(word):
    return WORDS.get(word)


def examples_html(words):
    out = []
    for w in words:
        b = brief(w)
        if b is None:
            print(f"  ! example not in dictionary: {w!r}")
            continue
        out.append(f'<span class="eg"><i>{e(w)}</i> <b>{e(b)}</b></span>')
    return "".join(out)


def merge(entries):
    """Merge pattern entries that share a brief (same logic as the Anki build)."""
    merged = {}
    order = []
    for cue, brf, examples, note in entries:
        brf = brf.strip("-")
        if brf not in merged:
            merged[brf] = [[], [], []]
            order.append(brf)
        m = merged[brf]
        m[0].append(cue)
        m[1].extend(examples)
        if note and note not in m[2]:
            m[2].append(note)
    return [(brf, "; ".join(merged[brf][0]), merged[brf][1],
             " ".join(merged[brf][2])) for brf in order]


# --------------------------------------------------------------------------- #
# Fragments
# --------------------------------------------------------------------------- #

def pattern_rows(entries):
    rows = []
    for brf, cue, examples, note in merge(entries):
        rows.append(
            '<li class="rule" data-s="{s}">'
            '<div class="rule-head"><span class="brf">{b}</span>'
            '<span class="cue">{c}</span></div>'
            '{eg}{nt}</li>'.format(
                s=e((cue + " " + brf + " " + " ".join(examples)).lower()),
                b=e(brf), c=e(cue),
                eg=('<div class="egs">%s</div>' % examples_html(examples))
                   if examples else "",
                nt=('<div class="note">%s</div>' % note) if note else "",
            ))
    return "\n".join(rows)


def vocab_grid(pairs, notes=None):
    notes = notes or {}
    out = []
    for eng, brf in pairs:
        n = notes.get(eng, "")
        out.append(
            '<li class="v" data-s="{s}"{t}>'
            '<span class="w">{w}</span><span class="b">{b}</span></li>'.format(
                s=e((eng + " " + brf).lower()), w=e(eng), b=e(brf),
                t=(' title="%s"' % e(html.unescape(
                    n.replace("<b>", "").replace("</b>", "")))) if n else "",
            ))
    return "\n".join(out)


def section(sid, title, body, blurb="", count=None):
    c = f' <span class="count">{count}</span>' if count is not None else ""
    b = f'<p class="blurb">{blurb}</p>' if blurb else ""
    return (f'<section id="{sid}">\n<h2>{title}{c}</h2>\n{b}\n{body}\n</section>')


# --- rules ----------------------------------------------------------------- #

rule_blocks = []
for sid, title, entries, blurb in [
    ("substitutions", "Letter substitutions", R.SUBSTITUTIONS,
     "One or two letters standing in for a larger pattern. These are the "
     "highest-leverage rules in bref &mdash; they become automatic with practice."),
    ("prefixes", "Prefixes", R.PREFIXES, ""),
    ("suffixes", "Suffixes", R.SUFFIXES, ""),
    ("diphthongs", "Diphthongs", R.DIPHTHONGS,
     "Vowel pairs: write the predominant sound. Diphthongs without any long "
     "sound can often be dropped entirely (region = rjn)."),
    ("punctuation", "Punctuation", R.PUNCTUATION,
     "Lower-case stand-ins for characters that would need a shift key. "
     "No change is needed for <code>[ ] . , - '</code>"),
]:
    merged_n = len(merge(entries))
    rule_blocks.append(section(
        sid, title, f'<ul class="rules">\n{pattern_rows(entries)}\n</ul>',
        blurb, merged_n))

principles = "\n".join(
    '<details class="prin" data-s="{s}"><summary>{q}</summary>'
    '<div class="prin-body">{a}{eg}</div></details>'.format(
        s=e((html.unescape(q) + " " + html.unescape(a)).lower()),
        q=q, a=f"<p>{a}</p>",
        eg=f'<p class="pex">{eg}</p>' if eg else "")
    for q, a, eg in R.PRINCIPLES)

rule_blocks.append(section(
    "principles", "Principles", principles,
    "The guiding ideas behind the letter rules. Tap a question to reveal the "
    "answer.", len(R.PRINCIPLES)))

# --- core vocabulary ------------------------------------------------------- #

alpha_notes = {}
alpha = []
for letter, english in R.ALPHABET:
    alpha.append((english, letter))
    n = R.ALPHABET_NOTES.get(letter, "")
    if n:
        alpha_notes[english] = n

placed = {eng for eng, _ in alpha}
core = []
missing = []
for w in R.HIGH_FREQUENCY:
    if w in placed:
        continue
    b = brief(w)
    if b is None:
        missing.append(w)
        continue
    core.append((w, b))
    placed.add(w)
if missing:
    print(f"  ! not in dictionary (skipped): {missing}")

core.sort(key=lambda p: (len(p[1]), p[0].lower()))

vocab_blocks = [
    section("alphabet", "The alphabet",
            f'<ul class="grid">\n{vocab_grid(alpha, alpha_notes)}\n</ul>',
            "Every letter of the alphabet is a word on its own. These 26 briefs "
            "do more work than anything else in the system &mdash; learn them first."
            "<br><span class=\"sample\">i k y u v a q. "
            "<i>&mdash; I know why you have a question.</i></span>",
            len(alpha)),
    section("core", "High-frequency words",
            f'<ul class="grid">\n{vocab_grid(core, R.DICT_OVERRIDES_NOTE)}\n</ul>',
            "The manual&rsquo;s list of the most common words in English, sorted "
            "by brief length. The 100 most common words are about half of all "
            "written text, so these pay for themselves fastest.", len(core)),
]

# --- phrases --------------------------------------------------------------- #

buckets = {}
for phrase, brf in PHRASES.items():
    buckets.setdefault(len(brf), []).append((phrase, brf))

phrase_blocks = []
for n in sorted(buckets):
    items = sorted(buckets[n], key=lambda p: p[0].lower())
    label = f"{n}-letter briefs"
    phrase_blocks.append(
        '<details class="bucket" open="" data-n="{n}">'
        '<summary>{label} <span class="count">{c}</span></summary>'
        '<ul class="grid phr">\n{rows}\n</ul></details>'.format(
            n=n, label=label, c=len(items), rows=vocab_grid(items)))

phrases_section = section(
    "phrases", "Phrases",
    "\n".join(phrase_blocks),
    "All 3,037 phrase briefs. There are no fixed rules for phrases &mdash; they "
    "are an individual choice, but should be a logical extension of the other "
    "abbreviations. Use the search box to find one.", len(PHRASES))

# --- reading --------------------------------------------------------------- #

readings = "\n".join(
    '<details class="read" data-s="{s}"><summary><span class="brf-line">{b}</span>'
    '</summary><p class="trans">{t}</p></details>'.format(
        s=e((b + " " + t).lower()), b=e(b), t=e(t))
    for b, t in R.READINGS)

reading_section = section(
    "reading", "Reading practice", readings,
    "Sentences from the manual. Read the bref first, then tap to check "
    "yourself.", len(R.READINGS))


# --------------------------------------------------------------------------- #
# Page
# --------------------------------------------------------------------------- #

CSS = """
:root{
  --bg:#fbfbfa; --fg:#1c1c1a; --dim:#6d6d68; --faint:#8f8f88;
  --line:#e2e1dc; --card:#ffffff; --accent:#a83c38; --accent-soft:#f6ecea;
  --shadow:0 1px 2px rgba(0,0,0,.05);
}
@media (prefers-color-scheme:dark){
  :root{
    --bg:#16161a; --fg:#e9e8e4; --dim:#a3a29c; --faint:#7d7c76;
    --line:#2e2e34; --card:#1e1e23; --accent:#f0847f; --accent-soft:#2b1f20;
    --shadow:none;
  }
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0; background:var(--bg); color:var(--fg);
  font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  padding-bottom:4rem;
}
.wrap{max-width:66rem;margin:0 auto;padding:0 1rem}
code,.brf,.b,.brf-line,.eg b{
  font-family:ui-monospace,"SF Mono",Menlo,Consolas,monospace;
}

/* header */
header{padding:2.6rem 0 1.4rem;border-bottom:1px solid var(--line)}
h1{margin:0;font-size:2.6rem;letter-spacing:-.02em;font-weight:600}
h1 .dot{color:var(--accent)}
.tag{margin:.4rem 0 0;color:var(--dim);font-size:1.05rem}
.by{margin:.9rem 0 0;color:var(--faint);font-size:.9rem}
.by a{color:var(--dim)}
a{color:var(--accent)}

/* nav */
nav{
  position:sticky;top:0;z-index:20;background:var(--bg);
  border-bottom:1px solid var(--line);
  padding:.5rem 0;
}
.navrow{display:flex;gap:.4rem;overflow-x:auto;-webkit-overflow-scrolling:touch;
  scrollbar-width:none}
.navrow::-webkit-scrollbar{display:none}
.navrow a{
  flex:0 0 auto;padding:.35rem .7rem;border-radius:999px;font-size:.88rem;
  text-decoration:none;color:var(--dim);white-space:nowrap;
}
.navrow a:hover{background:var(--accent-soft);color:var(--accent)}

/* controls */
.controls{display:flex;gap:.6rem;align-items:center;padding:.6rem 0 0;flex-wrap:wrap}
#q{
  flex:1 1 12rem;min-width:0;padding:.6rem .8rem;font-size:1rem;
  border:1px solid var(--line);border-radius:.55rem;
  background:var(--card);color:var(--fg);
}
#q:focus{outline:2px solid var(--accent);outline-offset:-1px}
.toggle{
  flex:0 0 auto;display:inline-flex;align-items:center;gap:.4rem;
  font-size:.88rem;color:var(--dim);cursor:pointer;user-select:none;
  padding:.55rem .75rem;border:1px solid var(--line);border-radius:.55rem;
  background:var(--card);
}
.toggle input{margin:0;accent-color:var(--accent)}
#hits{font-size:.85rem;color:var(--faint);padding:.4rem 0 0;min-height:1.2em}

/* sections */
section{padding:2.2rem 0 .6rem;scroll-margin-top:6.5rem}
h2{
  margin:0 0 .2rem;font-size:1.45rem;font-weight:600;letter-spacing:-.01em;
  display:flex;align-items:baseline;gap:.55rem;flex-wrap:wrap;
}
.count{
  font-size:.72rem;font-weight:500;color:var(--faint);
  border:1px solid var(--line);border-radius:999px;padding:.05rem .5rem;
}
.blurb{margin:.35rem 0 1.1rem;color:var(--dim);max-width:46rem;font-size:.95rem}
.sample{display:block;margin-top:.5rem;font-family:ui-monospace,Menlo,monospace;
  color:var(--accent);font-size:.9rem}
.sample i{color:var(--faint);font-family:inherit}

/* vocab + phrase grid */
.grid{list-style:none;margin:0;padding:0;display:grid;gap:.4rem;
  grid-template-columns:repeat(auto-fill,minmax(9.5rem,1fr))}
.phr{grid-template-columns:repeat(auto-fill,minmax(13rem,1fr))}
.v{
  display:flex;align-items:baseline;justify-content:space-between;gap:.5rem;
  background:var(--card);border:1px solid var(--line);border-radius:.5rem;
  padding:.42rem .6rem;box-shadow:var(--shadow);min-width:0;
}
.v .w{color:var(--fg);font-size:.92rem;overflow-wrap:anywhere;min-width:0}
.v .b{color:var(--accent);font-weight:600;font-size:.98rem;flex:0 0 auto}
body.hide-briefs .v .b{
  opacity:0;background:var(--line);border-radius:.25rem;min-width:2.2rem;
}
body.hide-briefs .v:hover .b,body.hide-briefs .v:active .b,
body.hide-briefs .v:focus-within .b{opacity:1;background:none}

/* rules */
.rules{list-style:none;margin:0;padding:0;display:grid;gap:.6rem;
  grid-template-columns:repeat(auto-fill,minmax(17rem,1fr))}
.rule{background:var(--card);border:1px solid var(--line);border-radius:.6rem;
  padding:.75rem .85rem;box-shadow:var(--shadow)}
.rule-head{display:flex;align-items:baseline;gap:.6rem;flex-wrap:wrap}
.brf{
  color:var(--accent);font-weight:700;font-size:1.3rem;
  background:var(--accent-soft);border-radius:.4rem;padding:.05rem .5rem;
  flex:0 0 auto;
}
body.hide-briefs .brf{opacity:0}
body.hide-briefs .rule:hover .brf{opacity:1}
.cue{font-size:.95rem;color:var(--fg);overflow-wrap:anywhere}
.egs{margin-top:.55rem;display:flex;flex-wrap:wrap;gap:.3rem .7rem}
.eg{font-size:.84rem;color:var(--dim);white-space:nowrap}
.eg b{color:var(--accent);font-weight:600}
body.hide-briefs .eg b{opacity:0}
body.hide-briefs .rule:hover .eg b{opacity:1}
.note{margin-top:.55rem;font-size:.83rem;color:var(--faint);font-style:italic}

/* principles + readings */
details{background:var(--card);border:1px solid var(--line);border-radius:.6rem;
  margin-bottom:.5rem;box-shadow:var(--shadow)}
summary{padding:.7rem .9rem;cursor:pointer;font-size:.97rem;list-style:none}
summary::-webkit-details-marker{display:none}
summary::before{content:"+";color:var(--accent);font-weight:700;margin-right:.55rem}
details[open]>summary::before{content:"\\2013"}
details[open]>summary{border-bottom:1px solid var(--line)}
.prin-body,.trans{padding:.2rem .9rem .9rem;margin:0;color:var(--dim);font-size:.94rem}
.prin-body p{margin:.6rem 0 0}
.prin-body b{color:var(--fg)}
.pex{font-family:ui-monospace,Menlo,monospace;font-size:.85rem;color:var(--faint)}
.brf-line{font-family:ui-monospace,Menlo,monospace;color:var(--accent);
  overflow-wrap:anywhere}
.trans{padding-top:.7rem}

/* phrase buckets */
.bucket{margin-bottom:.6rem}
.bucket>summary{font-weight:500}
.bucket>.grid{padding:.7rem .9rem .9rem}

.hidden{display:none !important}

footer{
  margin-top:3rem;padding:1.6rem 0 0;border-top:1px solid var(--line);
  color:var(--faint);font-size:.87rem
}
footer p{margin:.45rem 0}
"""

JS = """
(function(){
  var q=document.getElementById('q'),hits=document.getElementById('hits'),
      hb=document.getElementById('hb'),body=document.body;

  var items=[].slice.call(document.querySelectorAll('[data-s]'));
  var groups=[].slice.call(document.querySelectorAll('section,.bucket'));

  function apply(){
    var t=q.value.trim().toLowerCase();
    if(!t){
      items.forEach(function(el){el.classList.remove('hidden')});
      groups.forEach(function(el){el.classList.remove('hidden')});
      hits.textContent='';
      return;
    }
    var terms=t.split(/\\s+/), n=0;
    items.forEach(function(el){
      var s=el.getAttribute('data-s');
      var ok=terms.every(function(w){return s.indexOf(w)>-1});
      el.classList.toggle('hidden',!ok);
      if(ok)n++;
    });
    groups.forEach(function(g){
      var any=g.querySelector('[data-s]:not(.hidden)');
      g.classList.toggle('hidden',!any);
      if(any&&g.tagName==='DETAILS')g.open=true;
    });
    hits.textContent=n+(n===1?' match':' matches');
  }

  q.addEventListener('input',apply);
  q.addEventListener('keydown',function(ev){
    if(ev.key==='Escape'){q.value='';apply();q.blur();}
  });

  function setHide(on){
    body.classList.toggle('hide-briefs',on);
    try{localStorage.setItem('bref-hide',on?'1':'')}catch(e){}
  }
  hb.addEventListener('change',function(){setHide(hb.checked)});
  try{
    if(localStorage.getItem('bref-hide')){hb.checked=true;setHide(true);}
  }catch(e){}

  document.addEventListener('keydown',function(ev){
    if(ev.key==='/'&&document.activeElement!==q){ev.preventDefault();q.focus();}
  });
})();
"""

NAV = [
    ("alphabet", "Alphabet"), ("core", "Core words"),
    ("substitutions", "Substitutions"), ("prefixes", "Prefixes"),
    ("suffixes", "Suffixes"), ("diphthongs", "Diphthongs"),
    ("punctuation", "Punctuation"), ("principles", "Principles"),
    ("phrases", "Phrases"), ("reading", "Reading"),
]

nav_html = "".join(f'<a href="#{i}">{t}</a>' for i, t in NAV)

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>bref &mdash; an alphabetic shorthand</title>
<meta name="description" content="A one-page reference for bref, the alphabetic
shorthand system by Donald M. Volk: the rules, the core vocabulary, 3,037 phrase
briefs and reading practice.">
<meta name="color-scheme" content="light dark">
<style>{CSS}</style>
</head>
<body>

<header><div class="wrap">
<h1>bref<span class="dot">.</span></h1>
<p class="tag">An alphabetic shorthand you can write by hand or type on a
standard keyboard &mdash; every brief is lower-case, and each one expands to
exactly one English word.</p>
<p class="by">Created by <b>Donald M. Volk</b> and shared freely on
<a href="{REDDIT}">r/shorthand</a> &middot;
<a href="{DRIVE}">original manual and word lists</a>.
This page is an unofficial reference built from those materials.</p>
</div></header>

<nav><div class="wrap">
<div class="navrow">{nav_html}</div>
<div class="controls">
  <input id="q" type="search" placeholder="Search words, phrases and rules&hellip;"
         autocomplete="off" autocapitalize="off" spellcheck="false"
         aria-label="Search">
  <label class="toggle" for="hb"><input type="checkbox" id="hb">Hide briefs</label>
</div>
<div id="hits" aria-live="polite"></div>
</div></nav>

<main class="wrap">

<section id="intro">
<p class="blurb">There is only one major rule: <b>write each word or phrase using
the fewest characters that still produce a unique, legible and readable
abbreviation.</b> Everything below supports that. Turn on <i>Hide briefs</i> to
quiz yourself &mdash; hover or tap an entry to reveal it.</p>
</section>

{vocab_blocks[0]}
{vocab_blocks[1]}
{rule_blocks[0]}
{rule_blocks[1]}
{rule_blocks[2]}
{rule_blocks[3]}
{rule_blocks[4]}
{rule_blocks[5]}
{phrases_section}
{reading_section}

<footer>
<p><b>Source.</b> All shorthand content is the work of Donald M. Volk, released
free of charge (&ldquo;This is not a commercial product. It is not for sale&hellip;
It is completely free to explore and find what is useful.&rdquo;). Text and word
lists come from <i>bref MANUAL 1-22-20</i> and the accompanying dictionary files
in the author&rsquo;s <a href="{DRIVE}">shared Drive folder</a>, announced on
<a href="{REDDIT}">r/shorthand</a> in January 2020. bref was inspired by the
systems of Emma Dearborn and Theodore H. Carter.</p>
<p><b>Scope.</b> This page carries the rules, the core vocabulary, all
{len(PHRASES):,} phrase briefs and the reading practice. The full
{len(WORDS):,}-word dictionary is not reproduced here &mdash; get it from the
author&rsquo;s folder above.</p>
<p><b>Accuracy.</b> Where the manual&rsquo;s prose and the dictionary files
disagree, the dictionary is used, since that is what the author&rsquo;s EXPAND
text-expander runs on. Every example shown on a rule card is checked against the
dictionary when this page is generated.</p>
</footer>

</main>
<script>{JS}</script>
</body>
</html>
"""

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(page)

print(f"wrote {OUT} ({os.path.getsize(OUT) / 1024:.0f} KB)")
