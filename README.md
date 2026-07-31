# bref shorthand — one-page reference

A single, self-contained HTML page for **bref**, the alphabetic shorthand system
created by **Donald M. Volk**.

**→ [Read it here](https://mtaran.github.io/bref-shorthand/)**

This is an unofficial reference built from the author's freely shared materials.
It is not affiliated with or endorsed by the author.

## What's on the page

| Section | Entries |
|---|---:|
| The alphabet — every letter is a word | 26 |
| High-frequency words | 143 |
| Letter substitutions | 13 |
| Prefixes | 18 |
| Suffixes | 28 |
| Diphthongs | 5 |
| Punctuation | 7 |
| Principles | 24 |
| Phrases | 3,037 |
| Reading practice | 25 |

Search filters everything at once (press <kbd>/</kbd> to jump to the box), and
**Hide briefs** turns the page into a self-test — hover or tap an entry to reveal
it. Works on mobile and desktop, light and dark, with no external requests, no
fonts, no trackers, no build step to view.

The full **11,660-word dictionary is deliberately not reproduced here** — it is
reference data rather than something to read, and it belongs in a spaced-repetition
tool. Get it from the author's folder linked below.

## Source and attribution

All shorthand content is the work of Donald M. Volk, released free of charge:

> This is not a commercial product. It is not for sale. It is a work in process.
> It is completely free to explore and find what is useful.

- Announcement: [r/shorthand — "Bref Shorthand"](https://www.reddit.com/r/shorthand/comments/esjhdk/bref_shorthand/) (January 2020)
- Materials: [shared Google Drive folder](https://drive.google.com/drive/folders/1PZcAYhusYGpaLHwMUBAdZURA25lKk2Mu?usp=sharing) — manual, word and phrase lists, easy readings, and AutoHotkey expander scripts

Rules and principles are transcribed from *bref MANUAL 1-22-20*; vocabulary and
phrases come from the dictionary files in `source/`. bref was inspired by the
systems of Emma Dearborn and Theodore H. Carter.

### Editorial decisions

- Where the manual's prose and the dictionary files disagree, **the dictionary
  wins**, since that is what the author's EXPAND text-expander actually runs on.
- Every example shown on a rule card is looked up in the dictionary at build
  time, so no rule on the page contradicts the vocabulary.
- Two defects in the source lists are corrected: `exam = xmexam = xm` (a typo;
  the intended brief is `xm`), and `government`, which the FORWARD list gives as
  `gvr` while the REVERSED list gives `gvt` — `gvt` is used, since
  `governments = gvts`.
- Note for anyone else parsing these files: the word lists are English-first, but
  the *phrase* lists use the opposite column order.

## Rebuilding

```sh
python3 build_site.py   # regenerates index.html; no dependencies
```

`rules.py` holds the rule content transcribed from the manual. `build_site.py`
reads it together with the word and phrase lists in `source/` and emits
`index.html`.

## License

The shorthand system, manual text, and word lists are Donald M. Volk's work,
shared freely by the author; they are included here under that grant and remain
his. The page-generation code in this repository (`build_site.py`, the layout and
styling) is released under the MIT License.
