"""Word-level overlays in original source coordinates. No model calls or TeX execution."""
from collections import defaultdict
from difflib import SequenceMatcher
import html
import re
import shutil

from author_calls import save
from manuscript_check import MATH

# Treat TeX references, math, labels and comments as opaque. Whitespace and
# punctuation are boundaries, never part of a command name to be recolored.
TOKEN = re.compile(
    MATH.pattern + r"|" +
    r"\\(?:cite\w*|[cpvC]?ref|eqref|autoref|label|url|input|include|begin|end|includegraphics)"
    r"\*?(?:\[[^]]*\])*\s*\{[^{}]*\}|"
    r"\\(?:[a-zA-Z@]+\*?|.)|%[^\n]*|"
    r"[0-9]+(?:\.[0-9]+)?(?:\\%)?|"
    r"[a-zA-Z0-9]+(?:[-'][a-zA-Z0-9]+)*|[\u3400-\u9fff]|"
    r"[^\W\d_\u3400-\u9fff]+|--|[^\s]")
PLAIN = re.compile(r"\d+(?:\.\d+)?%?|[a-zA-Z0-9]+(?:[-'][a-zA-Z0-9]+)*|"
                   r"[\u3400-\u9fff]|[^\W\d_\u3400-\u9fff]+|[^\s]")
BLUE = "0041C8"


def word(token):
    return token[0].isalnum()


def align(old, new):
    """Match each occurrence once. Credit relocated phrases before isolated words."""
    used, keep = set(), set()
    if old == new:
        return set(range(len(new)))
    positions = defaultdict(list)
    for i, item in enumerate(old):
        positions[item].append(i)

    def pair(i, j, n):
        used.update(range(i, i+n))
        keep.update(range(j, j+n))

    # Bound the extra search for relocated phrases on book-length inputs.
    candidates = []
    if len(old)*len(new) <= 1_000_000:
        for j, item in enumerate(new):
            if not word(item):
                continue
            for i in positions[item]:
                if i and j and old[i-1] == new[j-1] and word(old[i-1]):
                    continue
                n = 1
                while i+n < len(old) and j+n < len(new) and old[i+n] == new[j+n]:
                    n += 1
                if n >= 2:
                    candidates.append((-n, abs(j/len(new)-i/len(old)), i, j))
    for neg, _, i, j in sorted(candidates):
        n = 0
        while n < -neg and i+n not in used and j+n not in keep:
            n += 1
        if sum(map(word, old[i:i+n])) >= 2:
            pair(i, j, n)
    for i, j, n in SequenceMatcher(None, old, new, autojunk=False).get_matching_blocks():
        for k in range(n):
            x, y = i+k, j+k
            if x not in used and y not in keep and word(new[y]):
                pair(x, y, 1)
    for j, item in enumerate(new):
        if j in keep or not word(item) or not (len(item) >= 4 or re.search(r"[\dA-Z-]", item)):
            continue
        free = [i for i in positions[item] if i not in used]
        if free:
            pair(min(free,key=lambda i: abs(i/len(old)-j/len(new))),j,1)
    return keep


def equations(text):
    """Read brace-balanced equation blocks without evaluating manuscript macros."""
    for match in re.finditer(r"\\eqblock\s*\{[^{}]*\}\s*\{", text):
        depth = 1
        for pos in range(match.end(),len(text)):
            if text[pos] not in "{}" or text[pos-1] == "\\":
                continue
            depth += 1 if text[pos]=="{" else -1
            if depth == 0:
                yield text[match.start():pos+1]
                break
        else:
            raise ValueError("Include a complete equation block in the editable range")


def tokenize(text, tex):
    if tex:
        # Mask balanced custom equation blocks without moving any offsets.
        for block in set(equations(text)):
            text = text.replace(block, " " * len(block))
    return list((TOKEN if tex else PLAIN).finditer(text))


def ranges(before, after, tex=True):
    def normalized(matches):
        return [re.sub(r"\s+", " ", m[0]) for m in matches]
    tokens = tokenize(after, tex)
    words = normalized(tokens)
    keep = align(normalized(tokenize(before,tex)), words)
    marked = [word(w) and i not in keep for i,w in enumerate(words)]
    return [(m.start(), m.end()) for m, blue in zip(tokens,marked) if blue]


def reasons_for(text, reason):
    """Split a target into editorial decisions using exact starts in the revised text."""
    if isinstance(reason, str) or reason is None:
        return [(0,len(text),(reason or "").strip())]
    if not isinstance(reason,list) or not reason:
        raise ValueError("Use one reason or a list of {at, why} decisions")
    starts = []
    for row in reason:
        at, why = row["at"], row["why"].strip()
        if not why or (at and text.count(at) != 1):
            raise ValueError("Expected a unique revised phrase and a nonempty reason")
        pos = text.index(at)
        if (not starts and pos != 0) or (starts and pos <= starts[-1][0]):
            raise ValueError("Start at the beginning and order reasons by revised wording")
        starts.append((pos, why))
    return [(pos,starts[i+1][0] if i+1<len(starts) else len(text),why)
            for i,(pos,why) in enumerate(starts)]


def decorate(key, before, after, reason, notes, tex):
    changes = ranges(before,after,tex)
    source, web = [], []
    for lo, hi, why in reasons_for(after, reason):
        identifier = "AWedit"+str(len(notes)+1)
        spans = [(a,b) for a,b in changes if lo <= a < hi]
        if spans and spans[-1][1] > hi:
            raise ValueError("Reason splits a word in "+key)
        # A deletion or move leaves only retained words. Give a nearby word a
        # locator in the private positioning run and leave the visible text black.
        changed = bool(spans)
        if not changed:
            current = tokenize(after,tex)
            original = tokenize(before,tex)
            matcher = SequenceMatcher(None, [m[0] for m in original],
                                      [m[0] for m in current], autojunk=False)
            deletions = [current[j].start() if j < len(current) else len(after)
                         for op,_,_,j,_ in matcher.get_opcodes() if op == "delete"]
            anchor = next((pos for pos in deletions if lo <= pos <= hi),lo)
            candidates = [m for m in current if lo <= m.start() and m.end() <= hi and word(m[0])]
            if candidates:
                spans = [min(candidates, key=lambda m: abs(m.start()-anchor)).span()]
        notes.append(dict(id=identifier,target=key,reason=why,blue=changed,
                          words=len(spans) if changed else 0))
        pos = lo
        merged = []
        for a,b in spans:
            gap = after[merged[-1][1]:a] if merged else ""
            if merged and re.fullmatch(r"[ ,.:;!?\t\n-]*",gap) and "\n\n" not in gap:
                merged[-1] = (merged[-1][0],b)
            else:
                merged.append((a,b))
        for a,b in merged:
            source += [after[pos:a],r"\textcolor{"+identifier+"}{"+after[a:b]+"}"]
            web += [html.escape(after[pos:a]),'<span class="blue">' if changed else '<span>',
                    html.escape(after[a:b]),'</span>']
            pos=b
        source.append(after[pos:hi])
        web += [html.escape(after[pos:hi]),'<aside>'+html.escape(why)+'</aside>']
    return "".join(source),"".join(web)


def preamble(notes, locator=False):
    lines = [r"\usepackage{xcolor}",r"\definecolor{AWrevision}{HTML}{"+BLUE+"}"]
    for i,row in enumerate(notes,1):
        key = row["id"]
        if locator:
            lines.append(r"\definecolor{"+key+"}{HTML}{%06X}" % marker(i))
        else:
            lines.append(r"\colorlet{"+key+"}{"+("AWrevision" if row["blue"] else "black")+"}")
    return "\n".join(lines)+"\n"


def marker(i):
    # Widely separated RGB values survive PDF float rounding.
    if i >= 32768:
        raise ValueError("Too many annotation groups")
    return ((4+8*(i//1024))<<16) | ((4+8*((i//32)%32))<<8) | (4+8*(i%32))


def render(folder, paper, edits, moves, lines, reasons, entry=None):
    targets = paper["targets"]
    if reasons.keys()-targets.keys():
        raise ValueError("Unknown reason target")
    notes, ops, pages = [], defaultdict(list), defaultdict(list)
    web = ['<!doctype html><meta charset="utf-8"><title>Revision notes</title>',
           '<style>body{max-width:52em;margin:3em auto;padding:0 2em;font:18px/1.55 Georgia}'
           'article{white-space:pre-wrap}.blue{color:#0041c8}aside{font:15px/1.55 system-ui;'
           'border-left:3px solid #0041c8;padding:.5em 1em;margin:1em 0;background:#f2f6ff}'
           'aside:empty{display:none}h2{font:600 16px system-ui}</style>']
    for key,row in targets.items():
        name, start, end = row["file"],row["start"]-1,row["end"]
        kind = row["action"]
        before = row["original"]
        if kind == "KEEP":
            continue
        if kind == "MOVE":
            ops[name].append((start,end,""))
            pages[name].append((start,end,""))
            anchor = targets[moves[key]]
            name = anchor["file"]
            start = end = anchor["start"]-1
            after = before
        else:
            after = edits[key]
            if kind == "INSERT":
                before, end = "",start
            elif before == after:
                continue
        marked, preview = decorate(key,before,after,reasons.get(key),notes,name.endswith(".tex"))
        ops[name].append((start,end,marked))
        pages[name].append((start,end,preview))
        if name.endswith(".tex"):
            web.append('<h2>'+html.escape(key+" · "+name)+'</h2><article>'+preview+'</article>')
    for name,changes in pages.items():
        if not name.endswith(".tex"):
            document = lines(name,changes,escape=True).decode("utf8")
            web.append('<h2>'+html.escape(name)+'</h2><article>'+document+'</article>')
    (folder/"review.html").write_text("\n".join(web),encoding="utf8")
    clean, marked = folder/"manuscript",folder/"marked"
    if not entry and any(name.endswith(".tex") for name in ops):
        mains = [p.name for p in clean.glob("*.tex") if re.search(
            r"(?m)^\s*\\documentclass\b",p.read_text(encoding="utf8"))]
        if len(mains)==1:
            entry = mains[0]
    if entry:
        if not re.fullmatch(r"[\w.-]+\.tex",entry) or not (clean/entry).is_file():
            raise ValueError("Specify the main TeX filename in the source root")
        shutil.copytree(clean,marked)
        for name,changes in ops.items():
            if name.endswith(".tex"):
                (marked/name).write_bytes(lines(name,changes))
        path = marked/entry
        raw = path.read_bytes()
        match = re.search(rb"(?m)^[^%\n]*?(\\begin\{document\})",raw)
        if not match:
            raise ValueError("Cannot locate document body in "+entry)
        path.write_bytes(raw[:match.start(1)]+preamble(notes).encode()+raw[match.start(1):])
    save(folder/"review.json",dict(entry=entry,notes=notes))
