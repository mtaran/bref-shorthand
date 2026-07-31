# -*- coding: utf-8 -*-
"""Hand-curated rule content for the bref shorthand Anki deck.

Everything here is transcribed from "Bref MANUAL 1-22-20.docx" by Donald M. Volk.
Every example pair is validated against the 11,661-word dictionary at build time
(see build_deck.py), so no rule card contradicts a vocabulary card.
"""

# ---------------------------------------------------------------------------
# PATTERNS: prefix / suffix / letter-substitution / diphthong / punctuation
# Each entry: (cue, bref, examples, note)
#   cue      - the English-side pattern, e.g. "-tion, -cion"
#   bref     - what you write instead
#   examples - list of English words; the bref is looked up in the dictionary
#   note     - extra guidance / exceptions (may be "")
# ---------------------------------------------------------------------------

SUBSTITUTIONS = [
    ("sh- (at the start of a word)", "z",
     ["short", "share", "she", "shoe", "shop", "shut", "sheet", "shine"],
     "The most unusual substitution in bref. The same letter z also does duty as "
     "the ending -tion / -cion — see the suffix cards."),
    ("-sh (at the end of a word)", "s",
     ["fresh", "refresh", "splash"],
     "Conflict: dash would be das, but das = days and ds = does, "
     "so dash is written out in full."),
    ("wh-", "w-",
     ["where", "when", "what", "which", "who"],
     "Watch the near-collision: where = wr but were = wer."),
    ("ex-", "x-",
     ["exist", "existence", "example", "examine", "exam"],
     ""),
    ("ch-", "c-",
     ["chance", "choice", "change"],
     ""),
    ("ph-", "f-",
     ["phase", "phrase", "photograph"],
     "ph- is shortened to the phonetic f-."),
    ("-ck", "-k",
     ["clock", "click", "pack", "back"],
     "c can carry the k sound and is still written c, as in normal spelling: "
     "scale = scal, schedule = scdl, school = scol, square = scr, score = scor."),
    ("-ow (the 'ow' sound)", "-w",
     ["plow", "how", "now"],
     "A long 'o' -ow is simply -o: blow = blo, flow = flo, glow = glo."),
    ("qu-", "q-",
     ["quick", "quit", "quiet"],
     ""),
    ("the 'q' sound inside a word", "c",
     ["request", "require", "rescue"],
     ""),
    ("th- (at the start of a word)", "t-",
     ["thank", "think", "thing", "this", "that"],
     ""),
    ("-oi", "y",
     ["oil", "foil", "boil", "boy"],
     "boy = by because of the -oi sound."),
    ("y (used as a vowel)", "i",
     ["fly", "try", "reply", "sky", "by"],
     "i is shorter and easier to write than y. But buy = buy, written in full. "
     "The sport ski = skii, and skis worn on feet = skiis."),
    ("a soft y in the middle of a word", "(cut it)",
     ["symbol", "system"],
     ""),
    ("sc-, -scious", "s",
     ["science", "conscious"],
     ""),
    ("g with a strong 'j' sound (-age, -ige, -idge, -adge)", "j",
     ["age", "baggage", "bridge", "judge"],
     ""),
]

PREFIXES = [
    ("ad-, an-", "a", ["advice", "advise", "admirable"], ""),
    ("be-", "b", ["become", "before", "being"], ""),
    ("con-, com-", "c", ["conscious", "connect"], ""),
    ("de-", "d", ["destiny"], ""),
    ("dis-", "ds", ["discover", "discovery"], "discover = dscv so that discovery can be dscvr."),
    ("for-", "f", ["forward"], ""),
    ("en-, in-", "n", ["invest", "environment", "into"], ""),
    ("im-, em-, um-", "m", ["imagination"], ""),
    ("mis-", "ms", ["mistakes"], ""),
    ("out-", "ot", ["outline", "outside", "outstanding"], ""),
    ("per-, pro-, pre-, pra-, pur-, pr-", "p",
     ["practice", "purpose", "propose", "previous", "profession", "professional"],
     "Keep pr- in promise = prms. Note purpose = prps but propose = ppos."),
    ("re-", "r", ["remember", "refresh"], ""),
    ("sur-", "s", ["surprise", "surprising"], ""),
    ("sub-", "sb", ["substance"], ""),
    ("some-", "sm", ["something", "somewhere", "somehow", "somewhat"], ""),
    ("trans-", "trs", ["transfer", "transport", "transportation", "transition"], ""),
    ("un-, under-", "u",
     ["unable", "uncertain", "uncle", "under", "underline", "understand",
      "understood", "undertake", "underway"],
     "understandable = ustndb, underneath = unet."),
    ("extra-", "xtr", [], ""),
]

SUFFIXES = [
    ("-able, -ible, -ble", "b", ["notable", "possible", "capable", "able"], ""),
    ("-body", "bd", ["anybody", "somebody", "nobody"], ""),
    ("-bly", "bl", ["probably", "remarkably"], ""),
    ("-ic", "c", ["mimic"], ""),
    ("-cial, -tial, -cle", "cl", ["special", "crucial", "uncle", "buckle"], ""),
    ("-ed", "d", ["answered", "changed", "packed", "loved"], "Add d to a brief to make the past tense."),
    ("-edly", "dl", ["repeatedly"], ""),
    ("-ful", "f", ["beautiful", "careful", "mindful"], ""),
    ("-fully", "fl", ["beautifully", "carefully", "forcefully"], ""),
    ("-ing, -thing, -ology, -gy", "g",
     ["bring", "being", "something", "thing", "psychology", "technology", "energy"],
     "One letter covers all four patterns. biology = bilog keeps more letters "
     "for legibility."),
    ("-ingly", "gl", ["stunningly"], ""),
    ("-ly, -ily, -ley", "l", ["valley", "barely", "quickly", "probably"], ""),
    ("-less", "ls", ["careless", "unless"], ""),
    ("-ment", "m", ["judgment", "management"], ""),
    ("-nce, -ance, -nch", "nc", ["entrance", "chance", "substance", "bench"], ""),
    ("-ind, -end", "nd", ["find", "mind", "kind", "friend"], ""),
    ("-ness", "ns", ["illness"], "carelessness = carlsns."),
    ("-ent", "nt", ["present", "president"], ""),
    ("-ary, -ery, -ury", "r", ["very", "bury", "contrary"], ""),
    ("-self", "sf", ["myself", "himself", "herself", "yourself"], ""),
    ("-selves", "svs", ["ourselves", "themselves"], ""),
    ("-ate, -ty", "t", ["abbreviate", "gravity", "educate", "quantity", "quality"],
     "Note that difficult = dfcl precisely so that difficulty can be dfclt."),
    ("-ous, -tious", "us", ["cautious"], ""),
    ("-ive, -ever", "v", ["survive", "whenever", "wherever"],
     "But short words keep the vowel: hive = hiv, live = liv."),
    ("-ward", "wd", ["forward", "onward", "backward", "toward"], ""),
    ("-tion, -cion, -ize", "z",
     ["caution", "motion", "suspicion", "nation", "construction", "realize"],
     "Ending -z patterns are common and easy to write by hand or type. "
     "The same letter z also stands for a word-initial sh-."),
    ("-tional, -sional", "zl", ["national", "intentional", "professional"], ""),
    ("-ship", "zp", ["friendship", "leadership", "companionship"],
     "The word ship on its own is also zp."),
]

DIPHTHONGS = [
    ("ai", "a", ["rail", "mail", "fail"], ""),
    ("au", "a", ["laugh"], "But use w when the sound is -aw: pause = pws."),
    ("ea", "e", ["each", "real", "read"], ""),
    ("ei", "e or i", ["their", "seize", "height"], ""),
    ("ie", "e or i", ["perceive", "pierce", "grieve", "pie", "spies"], ""),
    ("io", "o", ["radio", "period"], ""),
    ("ou", "o", ["sound", "pound", "found"], "But ou = u in touch = tuc and tough = tuf. "
                                             "pond, the body of water, is pnd."),
    ("ue", "e", ["guess"], ""),
    ("ui", "i", ["guide"], ""),
]

PUNCTUATION = [
    ("?", "/", [], "With a text expander such as AutoHotkey."),
    ("!", "//", [], ""),
    ("%", ",,", [], ""),
    (":", ";;", [], ""),
    ("(", "[[", [], ""),
    (")", "]]", [], ""),
    ("$", "==", [], "Two equal signs."),
]

# ---------------------------------------------------------------------------
# PRINCIPLES: single-card notes. (question, answer, examples_html)
# ---------------------------------------------------------------------------

PRINCIPLES = [
    ("What is the one major rule of bref?",
     "Write each word or phrase using the fewest characters that still produce a "
     "<b>unique, legible and readable</b> abbreviation. Every other rule just "
     "supports that goal.",
     ""),
    ("What is the uniqueness constraint on bref abbreviations?",
     "A word may have more than one abbreviation, but <b>no abbreviation may have "
     "more than one expanded word</b>. If a brief is already taken, a different one "
     "must be found.",
     "&ldquo;can&rdquo; could be both c and cn, but c cannot expand to both "
     "&ldquo;can&rdquo; and &ldquo;see.&rdquo;"),
    ("Which characters may bref use?",
     "<b>Lower-case letters, numbers and simple punctuation only.</b> No capitals, "
     "no shift keys, no special characters or symbols. A word processor can "
     "auto-capitalise sentence beginnings for you.",
     ""),
    ("How do you form plurals and past tenses in bref?",
     "<b>Add s for the plural, add d for the past tense</b> &mdash; to the brief, not to "
     "the full word.",
     "book = bok &rarr; books = boks; look = lk &rarr; looks = lks; "
     "answer = ansr &rarr; answers = ansrs, answered = ansrd"),
    ("What do you do with adjoining double letters?",
     "<b>Write only one of them</b>, whether vowels or consonants.",
     "success = scs; letters = ltrs; communicate = cmnct"),
    ("When are double letters actually written in bref?",
     "When the two letters are <b>separated</b> in the word &mdash; and in the few words "
     "beginning im- followed by another m.",
     "probable = pbb; probably = pbbl; attitude = attud; immediate = mmdt"),
    ("Which beginning vowels do you drop in bref?",
     "Write <b>most</b> beginning vowels, except in <b>im-, in-, en- and ex-</b>, because "
     "the letters m, n and x already sound like the prefix they replace.",
     "imagination = mjnz; intelligence = ntljnc; invest = nvst; "
     "environment = nvrnm; exist = xst"),
    ("What happens to silent letters in bref?",
     "<b>Cut them whenever possible</b>, as long as the word stays legible.",
     "island = ilnd; laugh = laf; afford = afrd; thought = tot"),
    ("What vowel sound is assumed at the end of a bref word?",
     "A <b>long e</b> &mdash; so a final -y or -ey is simply left off.",
     "ordinary = ordnr; happy = hap; steady = std; study = stud. "
     "Exceptions forced by competing briefs: ready = rde, many = mne, any = ane"),
    ("When is a final t written out in bref?",
     "When it is <b>sounded</b> at the end of the word.",
     "select = slct; connect = cnct; silent = silnt; slant = slnt"),
    ("When do you keep a soft vowel that would otherwise be cut?",
     "When it is <b>needed to identify the word</b>.",
     "rush = rus; rushing = rusg. The letter u is especially useful: "
     "duty = dut, duties = duts, beauty = but, beautiful = buf"),
    ("What is the &ldquo;word families&rdquo; principle?",
     "Derive all the forms of a word from one base brief, so the whole family is "
     "learned as a unit.",
     "judge = jj, judging = jjg, judgment = jjm; "
     "pack = pk, packed = pkd, package = pkj, packing = pkg; "
     "take = tak, taken = takn, takes = taks, taking = takg"),
    ("How are compound words written in bref?",
     "<b>Join the two briefs</b>, then truncate further if it stays readable.",
     "backward = bkwd; outside = otsid; within = win; without = wot. "
     "Truncated: output = otp (not otpt), something = smg (not smtg), "
     "overall = oal, underneath = unet"),
    ("How are apostrophes handled in bref?",
     "<b>Omit them</b> in contractions and possessives.",
     "I'll = il; I'm = im; can't = cnt; don't = dnt; wouldn't = wdnt; "
     "wasn't = znt; what's = wts; won't = wont. "
     "&ldquo;John's things are in the house&rdquo; = johns tgs r n e hus"),
    ("How are days and months written in bref?",
     "Write the <b>first three letters</b>.",
     "mon tue wed thu fri sat sun<br>"
     "jan feb mar apr may jun jul aug sep oct nov dec"),
    ("How are dates and times written in bref?",
     "Dates use a <b>period between numerals</b>. For times, AM = a and PM = p, "
     "joined to the last numeral so a text expander won't expand them.",
     "1.22.20 &nbsp;&nbsp; 12.45a &nbsp;&nbsp; 12.45p"),
    ("How are the numbers one to ten spelled in bref?",
     "With <b>three letters each</b>.",
     "one two tre for fiv six svn eit nin ten"),
    ("How are large round numbers written in bref?",
     "hundred = hndrd &nbsp; thousand = tsnd &nbsp; million = miln &nbsp; "
     "billion = biln &nbsp; trillion = triln",
     "Numerals are used for quantities; they are not expanded into words."),
    ("How should you mark a typing error while writing bref?",
     "Keep typing without interruption and mark the error in the line with "
     "<b>xx</b> (or a similar marker) for a spell-checker to catch later.",
     ""),
    ("Why are the shortest briefs given to the most common words?",
     "Because word frequency drives the whole system: the 100 most common words make "
     "up about <b>50%</b> of written text, the next 200 bring it to 70%, and the next "
     "300 to 80%. Short briefs for those words save the most effort &mdash; and let a "
     "beginner start using bref immediately.",
     ""),
    ("What should you do with long words in bref?",
     "Cut them to the <b>most readable minimal length</b>, keeping the prominent "
     "sounds only.",
     "constitution = csttuz; government = gvt; agriculture = agrcltr; "
     "photograph = fotgrf"),
    ("Are bref phrases governed by fixed rules?",
     "<b>No.</b> Phrases are an individual choice, but should be a logical extension of "
     "the other abbreviations. They can be cut to bare essentials and, with practice, "
     "written faster than the separate words.",
     "have to = vt; with it = wi; and the = xe; I know = ik; who can = woc"),
    ("How does the manual suggest laying out handwritten bref notes?",
     "Write <b>one sentence per line</b> and omit the periods, keeping other "
     "punctuation such as question and exclamation marks. Letting the format do some "
     "of the work makes the notes easier to read.",
     "dsnt ts lk ezr t red/<br>"
     "<i>Doesn't this look easier to read?</i>"),
    ("Which two study practices does the bref manual single out as most important?",
     "<b>Spaced repetition</b> and <b>recitation-review</b>, in short daily sessions with "
     "frequent rests to avoid fatigue.",
     "e two mo mprtt pctcs n lrng r spcd rptz x rcitz-review."),
]

# ---------------------------------------------------------------------------
# READING PRACTICE: bref sentences from the manual, with their expansions.
# ---------------------------------------------------------------------------

READINGS = [
    ("i k y u v a q.", "I know why you have a question."),
    ("i v t v e q j t k.", "I have to have the question just to know."),
    ("y d u v t g p/", "Why do you have to go up?"),
    ("tr r mne pepl wo tnk ts s gg t b ez.",
     "There are many people who think this is going to be easy."),
    ("it c b uzd mne dfrnt tims t gt e bst nmbr o tgs ot.",
     "It can be used many different times to get the best number of things out."),
    ("ze tot it wd b gr t d wt c brg e mo tgs t hr.",
     "She thought it would be great to do what can bring the most things to her."),
    ("ts s a wa t zo wt i wnt t gt ot o ts xrcz.",
     "This is a way to show what I want to get out of this exercise."),
    ("ts s prim tim t uz wt i v.", "This is a prime time to use what I have."),
    ("ts bok zos a wa t acev gr scs.",
     "This book shows a way to achieve great success."),
    ("ltrs x nots r was t cmnct w otrs.",
     "Letters and notes are ways to communicate with others."),
    ("tot xprms r gd was t tst wt s gg on n x arnd us.",
     "Thought experiments are good ways to test what is going on in and around us."),
    ("tes r idel tims t xmn carfl wt cms nx.",
     "These are ideal times to examine carefully what comes next."),
    ("mjnz s mr vlub tan ntljnc.", "Imagination is more valuable than intelligence."),
    ("nvst n onl wrtwil cpns.", "Invest in only worthwhile companies."),
    ("e nvrnm s crtcl t cretv scs.", "The environment is critical to creative success."),
    ("wt s ncsr x uncsr s ofn a jjm cal.",
     "What is necessary and unnecessary is often a judgment call."),
    ("it s ok tb csdrd ecntrc.", "It is OK to be considered eccentric."),
    ("e csttuz s e gidg dcum f our frm o gvrnm.",
     "The Constitution is the guiding document for our form of government."),
    ("e futr s opn; dstn s nt dfind bi ccmstncs.",
     "The future is open; destiny is not defined by circumstances."),
    ("wt we wnt x wt we gt r ofn two cpletl dfrnt tgs.",
     "What we want and what we get are often two completely different things."),
    ("e ilnd s f sal, bt u pbbl cnt afrd it.",
     "The island is for sale, but you probably can't afford it."),
    ("sped s amrb, bt clrt s esnsl.", "Speed is admirable, but clarity is essential."),
    ("elmnt hstz. kp mvg fwd, kp ritg ctnusl.",
     "Eliminate hesitation. Keep moving forward, keep writing continuously."),
    ("pctc maks al e dfrnc.", "Practice makes all the difference."),
    ("w pctc, bref bcms atmtc x ntutv wot e nd t tnk trou cplctd ptrns.",
     "With practice, bref becomes automatic and intuitive without the need to think "
     "through complicated patterns."),
]

# ---------------------------------------------------------------------------
# The 26 single-letter briefs, in the manual's presentation order.
# ---------------------------------------------------------------------------

ALPHABET = [
    ("a", "a"), ("b", "be"), ("c", "can"), ("d", "do"), ("e", "the"), ("f", "for"),
    ("g", "go"), ("h", "he"), ("i", "I"), ("j", "just"), ("k", "know"), ("l", "will"),
    ("m", "am"), ("n", "in"), ("o", "of"), ("p", "up"), ("q", "question"),
    ("r", "are"), ("s", "is"), ("t", "to"), ("u", "you"), ("v", "have"),
    ("w", "with"), ("x", "and"), ("y", "why"), ("z", "was"),
]

ALPHABET_NOTES = {
    "q": "Surprising, but useful &mdash; &ldquo;question&rdquo; is a difficult word to write in full.",
    "x": "Think of x as a lazy + sign on its side.",
}

# The manual's "100+ MOST FREQUENT WORDS" list, which illustrates the principles.
HIGH_FREQUENCY = """a able about above after again all along also am and another answer any
are around as at be because become been before begin being below best between bring but by
call can come could day did didn't different do don't done down each every find fine first
for found from get go goes going good great had has have he her here him his hour house how
I in into is it just keep knew know let long look lot love low made make man many me more
most mother much must my new next night no not now number of off often on one only our out
over people put said she should small some something sometimes soon take than thank that the
them then there they thing things think this thought time to together too under until up us
use used using very want was way we well went were what when where which while who will with
without work would you you're your""".split()

# Manual/dictionary disagreements worth surfacing on the card itself.
DICT_OVERRIDES_NOTE = {
    "government": "The manual's prose shows gvrnm, but the dictionary uses gvt "
                  "(consistent with governments = gvts).",
    "hundred": "The manual's prose shows hdrd; the dictionary uses hndrd.",
    "himself": "The manual's prose shows hsf; the dictionary uses hmsf.",
    "notable": "The manual's prose shows ntob; the dictionary uses notb.",
    "predict": "The manual's prose shows predict written in full; "
               "the dictionary uses pdict.",
    "sent": "The manual's prose shows snt; the dictionary uses sent.",
    "phase": "The manual's prose shows faz; the dictionary uses fas.",
    "phrase": "The manual's prose shows fraz; the dictionary uses frz.",
    "choice": "The manual's prose shows coc; the dictionary uses cyc.",
    "splash": "The manual's prose shows splas; the dictionary uses spls.",
    "prize": "The manual's prose shows prz; the dictionary uses priz.",
    "shoot": "The manual's prose shows zut; the dictionary uses zoot.",
    "companionship": "The manual's prose shows cpnnzp; the dictionary uses cpnzp.",
    "exam": "The source file has a typo (xmexam = xm); the intended brief is xm.",
}
