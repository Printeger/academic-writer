"""Inspected reading boundaries. Coordinates are 1-based page:line, ends exclusive."""
import re
from collections import Counter
from prose_lint import issues

SECTIONS = ('abstract','intro','related','method','experiment','conclusion')
HEADINGS = (
    r'abstract\b|摘要',r'introduction\b|引言|绪论',r'related (?:work|studies)s?\b|相关工作',
    r'method(?:s|ology)?\b|proposed method\b|方法',r'experiment(?:al evaluation|s)?\b|results\b|实验',
    r'conclusions?\b|结论',r'references\b|参考文献')
PROSE = (
    "Read each sentence. Is there a memorable research question, mechanism, discovery and ending? "
    "Inspect acronym definitions, interrupting asides, stacked modifiers, implementation parameters, "
    "punctuation, hardware, publicity and result denominators. Explain what to move to the body.",
    "Trace the opening, motivation, research gap and contributions. Expose delayed payoffs, redundant inventory and formulaic transitions.",
    "Replace citation-by-citation recitals with a field-level argument about prior mechanisms and the gap. Preserve attribution.",
    "Follow the physical reasoning into the math. Spot software documentation, unexplained design choices, inline parameter dumps and abrupt equation transitions.",
    "Look for log residue, promotional language and table recitation. Make comparisons and discoveries legible without hiding conditions or mixed outcomes.",
    "Test whether the ending explains what we learned, avoids repeating the abstract and earns the closing claim.")
FACTS = (
    "Check every headline number against body, captions, tables and conclusion. Include both locations.",
    "Trace in-text citations to bibliography entries, author attributions and scope within this PDF. Do not assert external source validity.",
    "Trace terminology, abbreviations, dataset names and sensor labels across sections.",
    "Trace units, notation, coordinate frames and variable definitions across sections.",
    "Trace versions, evaluation modes, populations, time windows and configuration changes across experiments.",
    "Trace factual claims to available evidence, separating unsupported assertions from contradictions. Do not infer fabrication.")


def lines(pages):
    return {f'{i}:{j}':v for i,page in pages.items() for j,v in enumerate(page.split('\n'),1)}


def propose(pages):
    """A draft only. Human inspection is required before live readings."""
    src = lines(pages)
    headers = {k:re.sub(r'^\s*(?:(?:[IVX]+|\d+)[.)]?\s+)?','',t).strip() for k,t in src.items()}
    def match(pat, default=None):
        found = [k for k,t in headers.items() if re.match(pat,t,re.I)]
        return found[0] if len(found)==1 else default
    start = [match(pat) for pat in HEADINGS]
    return dict(starts=dict(zip(SECTIONS,start)),abstract_end=match(r'index terms|key ?words|关键词',start[1]),
                end=start[-1] or 'end',breaks=[],methods=[],experiments=[],visuals=[])


def paragraphs(pages, plan):
    src = lines(pages)
    keys = list(src)+['end']
    idx = {k:i for i,k in enumerate(keys)}
    bounds = [plan['starts'][s] for s in SECTIONS]+[plan['end']]
    if any(k not in idx for k in bounds) or sorted(set(bounds),key=idx.get)!=bounds:
        raise ValueError('Missing, duplicate or unordered section. Inspect page:line starts.')
    stop = plan.get('abstract_end',bounds[1])
    if stop not in idx or not idx[bounds[0]] < idx[stop] <= idx[bounds[1]]:
        raise ValueError('Invalid abstract end')
    ignored = set()
    header = plan.get('running_header')
    if header:
        for i in pages:
            if src[f'{i}:1']==header:
                ignored.add(f'{i}:1')
                if src.get(f'{i}:2')==str(i):
                    ignored.add(f'{i}:2')
    splits = plan['breaks']
    if len(set(splits))!=len(splits) or any(k not in idx or not idx[bounds[1]]<idx[k]<idx[bounds[-1]]
                                           or k in bounds for k in splits):
        raise ValueError('Check paragraph boundaries')
    groups = {}
    def page(k):
        return int(k.split(':')[0])
    for i,sec in enumerate(SECTIONS):
        lo,hi = idx[bounds[i]],idx[bounds[i+1] if i else stop]
        marks = [lo]+sorted(idx[k] for k in splits if lo<idx[k]<hi)+[hi]
        items = []
        for a,b in zip(marks,marks[1:]):
            rows = [k for k in keys[a:b] if k not in ignored]
            t = '\n'.join(src[k] for k in rows).strip()
            if not t:
                raise ValueError('Empty passage '+keys[a])
            if i:
                items.append(dict(at=keys[a],pages=sorted(set(map(page,rows))),text=t))
                continue
            t = re.sub(r'^(?:abstract|摘要)\s*[.:：—–-]?\s*','',t,flags=re.I)
            parts = plan.get('abstract_sentences')
            if parts is None:
                parts = re.split(r'(?<=[。！？])\s*|(?<=[.!?])\s+(?=[A-Z0-9])',t)
            else:
                if not isinstance(parts,list) or not all(isinstance(v,str) and v.strip() for v in parts):
                    raise ValueError('Supply an ordered list of original abstract sentences')
                if ' '.join(' '.join(parts).split()) != ' '.join(t.split()) and ''.join(parts)!=t:
                    raise ValueError('Abstract boundaries must preserve the original text')
            for part in parts:
                if part.strip():
                    items.append(dict(at=keys[a],pages=sorted(set(map(page,rows))),text=part.strip()))
        if not items:
            raise ValueError('Empty '+sec)
        for n,x in enumerate(items,1):
            x['id'] = f'U{i+1}_{n}'
            x['signals'] = dict(Counter(name for name,_ in issues(x['text'].replace('\n',' '))))
        groups[sec] = items
    return groups


def assignments(pages,plan):
    groups = paragraphs(pages,plan)
    jobs = {}
    def add(key,focus,ids,**extra):
        if (not ids or any(type(n)!=int or n not in pages for n in ids) or len(set(ids))!=len(ids)
                or not isinstance(focus,str) or not focus.strip() or key in jobs):
            raise ValueError('Invalid assignment '+key)
        jobs[key] = dict(focus=focus,pages=sorted(ids),**extra)
    all_pages = list(pages)
    add('R1','Compare isolated skim with full text. What was invisible until reading the body?',all_pages)
    for i,(sec,units) in enumerate(groups.items(),1):
        ids = sorted({p for x in units for p in x['pages']})
        for role in 'AL':
            add(f'{role}{i}',sec+' chapter. '+PROSE[i-1],ids,units=units,section=sec)
        size = len(units) if i==1 else plan.get('chunk',16)
        if type(size)!=int or size<1:
            raise ValueError('Invalid prose chunk')
        for j in range(0,len(units),size):
            subset = units[j:j+size]
            add(f'W{i}' if not j else f'W{i}{j//size:02}',PROSE[i-1],
                sorted({p for x in subset for p in x['pages']}),section=sec,units=subset)
    for role,field in [('L','methods'),('E','experiments'),('V','visuals')]:
        if not plan[field]:
            raise ValueError('Plan required for '+field)
        seen = set()
        for i,row in enumerate(plan[field],1):
            name,ids = row
            if name in seen:
                raise ValueError('Duplicate reading '+name)
            seen.add(name)
            add(role+str(i+10 if role=='L' else i),name,ids)
    for i,task in enumerate(FACTS,1):
        add(f'S{i}',task,all_pages)
    for role,sec in [('L','method'),('E','experiment')]:
        asked = {p for _,ids in plan['methods' if role=='L' else 'experiments'] for p in ids}
        if any(p not in asked for u in groups[sec] for p in u['pages']):
            raise ValueError('Missing specialty pages for '+sec)
    if {p for _,ids in plan['visuals'] for p in ids} != set(pages):
        raise ValueError('Plan a visual reading for remaining layout pages')
    return jobs
