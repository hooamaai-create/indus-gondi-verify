"""Build M77 <-> corpus (yajnadevam/ICIT) text and sign concordances by sequence alignment.

Inputs (all downloaded, run with python -I):
  argv[1] forensic dir
Reads:
  data/pop.sql, work/corpus.json
  stage2/concordance_dl/paragorth/im77_corpus_lines.csv  (Mahadevan 1977/IDF-80 export)
  stage2/concordance_dl/paragorth/bridge_extended.json   (ICIT->M77 seed, 145 signs, unvalidated)
  stage2/concordance_dl/mayig/*/features/P*.json         (Parpola groups with Wells + Mahadevan graphemes, MIT)
Writes stage2/concordance_text.csv, stage2/concordance_sign.csv, stage2/concordance_stats.json
"""
import csv, glob, json, os, re, sys, collections

F = sys.argv[1]
S2 = os.path.join(F, 'stage2')
DL = os.path.join(S2, 'concordance_dl')

# ---------- corpus ----------
cj = json.load(open(os.path.join(F, 'work', 'corpus.json'), encoding='utf-8'))
ctexts = {int(k): list(reversed(v)) for k, v in cj['texts'].items() if v}   # stored jar-first -> reverse to reading order
csite = {int(k): v for k, v in cj['site'].items()}
ccisi = {int(k): v for k, v in cj['cisi'].items()}
sql = open(os.path.join(F, 'data', 'pop.sql'), encoding='utf8').read()
i = sql.index('INSERT INTO ICONOGRAPHY('); j = sql.index(';', i)
cicon = {int(a): b for a, b in re.findall(r'\((\d+),\s*"([^"]*)"\)', sql[i:j])}
i = sql.index('INSERT INTO SITE'); j = sql.index(';', i)
sitename = dict(re.findall(r'\("(SI\d+)",\s*"([^"]*)"\)', sql[i:j]))

def cls_icit(code):
    if not code: return 'none'
    c = code.split(':')[0]
    return {'Bull1': 'unicorn', 'Gaur': 'shorthorn', 'Bull': 'shorthorn', 'Zebu': 'zebu', 'Bult': 'zebu', 'Elep': 'elephant',
            'Rhin': 'rhino', 'Gavi': 'gharial', 'Tigr': 'tiger', 'Buff': 'buffalo', 'Fish': 'fish'}.get(c, 'other')

def cls_m77(desc):
    d = desc.lower()
    if d.startswith('no field symbol'): return 'none'
    for k, v in [('unicorn', 'unicorn'), ('short-horned', 'shorthorn'), ('humped', 'zebu'), ('elephant', 'elephant'),
                 ('rhinoceros', 'rhino'), ('gharial', 'gharial'), ('tiger', 'tiger'), ('buffalo', 'buffalo')]:
        if d.startswith(k): return v
    return 'other'

# ---------- M77 ----------
rows = list(csv.DictReader(open(os.path.join(DL, 'paragorth', 'im77_corpus_lines.csv'), encoding='utf-8')))
mtext = collections.defaultdict(list); minfo = {}
for r in sorted(rows, key=lambda r: (int(r['text_no']), int(r['side']), int(r['line']))):
    tn = int(r['text_no'])
    if r['line'] != '9':
        mtext[tn] += [int(s) for s in r['signs_clean'].split() if s != '0']
    minfo.setdefault(tn, (r['site'], r['object_type'], cls_m77(r['fs_description']), r['fs_description']))
for tn in minfo: mtext.setdefault(tn, [])

M77SITE = {'Mohenjodaro': ['SI1'], 'Harappa': ['SI2'], 'Lothal': ['SI29'], 'Kalibangan': ['SI25'], 'Chanhudaro': ['SI16']}
OTHER = [s for s in sitename if s not in ('SI1', 'SI2', 'SI29', 'SI25', 'SI16')]

# ---------- seed sign map W -> {M} ----------
seed = collections.defaultdict(set)
for k, v in json.load(open(os.path.join(DL, 'paragorth', 'bridge_extended.json'))).items():
    for m in v: seed[int(k)].add(int(m))
for fn in glob.glob(os.path.join(DL, 'mayig', '*', 'features', 'P*.json')):
    p = json.load(open(fn, encoding='utf-8'))
    ws = [int(w[1:]) for w in p.get('wells_graphemes', []) if w[1:].isdigit()]
    ms = [int(m[1:]) for m in p.get('mahadevan_graphemes', []) if m[1:].isdigit()]
    for w in ws:
        for m in ms: seed[w].add(m)

def lcs(a, b, mp):
    prev = [0] * (len(b) + 1)
    for x in a:
        cand = mp.get(x, ())
        cur = [0]
        for jj, y in enumerate(b):
            cur.append(prev[jj] + 1 if y in cand else max(prev[jj + 1], cur[jj]))
        prev = cur
    return prev[-1]

def match_all(mp):
    res = {}
    for tn, ms in mtext.items():
        if not ms: continue
        site = minfo[tn][0]
        cands = [s for s in ctexts if csite.get(s) in M77SITE.get(site, OTHER)]
        scored = []
        for s in cands:
            ws = ctexts[s]
            if abs(len(ws) - len(ms)) > max(2, len(ms) // 2): continue
            l = lcs(ws, ms, mp)
            sc = 2 * l / (len(ws) + len(ms))
            bonus = 0.05 if cls_icit(cicon.get(s)) == minfo[tn][2] else 0.0
            scored.append((sc + bonus, sc, s))
        scored.sort(reverse=True)
        res[tn] = scored[:3]
    return res

def learn(res, mp_old):
    co = collections.Counter(); wtot = collections.Counter()
    for tn, sc in res.items():
        if not sc or sc[0][1] < 0.6: continue
        if len(sc) > 1 and sc[1][0] >= sc[0][0]: continue   # tie -> skip
        s = sc[0][2]; ws = ctexts[s]; ms = mtext[tn]
        if len(ws) != len(ms): continue
        for w, m in zip(ws, ms):
            co[(w, m)] += 1; wtot[w] += 1
    mp = collections.defaultdict(set)
    for w, ms in mp_old.items(): mp[w] |= ms
    for (w, m), n in co.items():
        if n >= 2 and n / wtot[w] >= 0.2: mp[w].add(m)
    return mp, co, wtot

mp = {k: set(v) for k, v in seed.items()}
for it in range(2):
    res = match_all(mp)
    mp, co, wtot = learn(res, mp)
res = match_all(mp)
_, co, wtot = learn(res, mp)

# ---------- one-to-one assignment, greedy by score ----------
pairs = []
for tn, sc in res.items():
    for rank, (b, s_, s) in enumerate(sc):
        pairs.append((b, s_, tn, s, rank, sc))
pairs.sort(key=lambda x: -x[0])
used_m, used_c, out = set(), set(), []
for b, s_, tn, s, rank, sc in pairs:
    if tn in used_m or s in used_c or s_ < 0.5: continue
    tie = sum(1 for x in sc if abs(x[0] - b) < 1e-9 and x[2] not in used_c) > 1
    conf = 'high' if s_ >= 0.999 and not tie and len(mtext[tn]) >= 3 else ('medium' if s_ >= 0.8 and not tie else 'low')
    used_m.add(tn); used_c.add(s)
    out.append(dict(m77_text=tn, cisi=ccisi.get(s, ''), corpus_sealid=s, site=sitename.get(csite.get(s), ''),
                    score=round(s_, 3), confidence=conf,
                    notes=f"m77_site={minfo[tn][0]}; m77_obj={minfo[tn][1]}; fs={minfo[tn][2]}/icit={cicon.get(s,'')}; "
                          f"len m77={len(mtext[tn])} corpus={len(ctexts[s])}" + ('; tie with other corpus texts' if tie else '')))
out.sort(key=lambda r: r['m77_text'])
with open(os.path.join(S2, 'concordance_text.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['m77_text', 'cisi', 'corpus_sealid', 'site', 'score', 'confidence', 'notes'])
    w.writeheader(); w.writerows(out)

# ---------- sign concordance (from aligned equal-length matches) ----------
byM = collections.defaultdict(collections.Counter)
for (w, m), n in co.items(): byM[m][w] += n
mfreq = collections.Counter(s for ms in mtext.values() for s in ms)
srows = []
for m in range(1, 418):
    c = byM.get(m, collections.Counter()); tot = sum(c.values())
    seedw = sorted(w for w, ms in seed.items() if m in ms)
    if tot:
        top = c.most_common(4)
        best, n = top[0]
        conf = 'high' if n >= 5 and n / tot >= 0.8 else ('medium' if n >= 2 and n / tot >= 0.5 else 'low')
        srows.append(dict(m77_sign=m, corpus_sign_id=best, confidence=conf, aligned_tokens=tot, share=round(n / tot, 2),
                          notes='alts=' + ' '.join(f'{w}:{k}' for w, k in top[1:]) + f'; seed={seedw}; m77_freq={mfreq[m]}'))
    else:
        srows.append(dict(m77_sign=m, corpus_sign_id=(seedw[0] if len(seedw) == 1 else ''), confidence='seed-only' if seedw else 'none',
                          aligned_tokens=0, share='', notes=f'seed={seedw}; m77_freq={mfreq[m]}'))
with open(os.path.join(S2, 'concordance_sign.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['m77_sign', 'corpus_sign_id', 'confidence', 'aligned_tokens', 'share', 'notes'])
    w.writeheader(); w.writerows(srows)

st = dict(m77_texts=len(mtext), m77_texts_with_signs=sum(1 for v in mtext.values() if v), corpus_texts=len(ctexts),
          matched=len(out), by_conf=collections.Counter(r['confidence'] for r in out),
          by_site=collections.Counter(r['site'] for r in out),
          sign_rows=collections.Counter(r['confidence'] for r in srows),
          m77_tokens_covered_by_high_med=sum(mfreq[r['m77_sign']] for r in srows if r['confidence'] in ('high', 'medium')),
          m77_tokens=sum(mfreq.values()), seed_w_signs=len(seed))
json.dump(st, open(os.path.join(S2, 'concordance_stats.json'), 'w'), indent=1, default=dict)
print(json.dumps(st, indent=1, default=dict))
