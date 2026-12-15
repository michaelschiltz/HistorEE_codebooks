"""Cut each Lanfranco regest at its date (lanfranco-census frame, step between fill.py and classify.py).

Written 2026-12-15 (records/CORRECTIONS-lanfranco-census-frame-2026-12-15.md). The operator's step that
made acts3.json from acts2.json on 2026-12-14 was not shipped with the scripts. This reconstructs it:

    original (default): reg = text up to the first year-like token '1[12]dd.', else the first 250 characters.
        Run on the 2026-12-14 regests it reproduces acts3.json's 'reg' field for all 1,764 acts.
        It is the bug: for acts 1100-1299 the act number itself is year-like, so 'reg' is the bare number
        ('1168.') and classify.py never sees the regest.
    --fixed: the same rule applied after the leading act number is removed, which is then put back.

    python3 cut.py ACTS_JSON OUT_JSON [--fixed]

ACTS_JSON is acts3.json of SCRIPTS-lanfranco-census-2026-12-14 (its 'regest' field equals fill.py's
acts2.json regest for every act) or fill.py's acts2.json ('acts' key)."""
import json, re, sys
src, dst = sys.argv[1], sys.argv[2]
fixed = '--fixed' in sys.argv[3:]
d = json.load(open(src)); acts = d['acts'] if 'acts' in d and isinstance(d['acts'], dict) else d
YEAR = re.compile(r'^.*?\b1[12]\d\d\.', re.S)
def cut(r):
    if not fixed:
        m = YEAR.search(r); return m.group(0) if m else r[:250]
    m0 = re.match(r'^\s*\d+\s*\.\s*', r); head = m0.group(0) if m0 else ''
    m = YEAR.search(r[len(head):]); return head + (m.group(0) if m else r[len(head):][:250 - len(head)])
out = {k: {'tomo': v['tomo'], 'pdf_page': v['pdf_page'], 'regest': v['regest'], 'reg': cut(v['regest'])}
       for k, v in acts.items()}
json.dump(out, open(dst, 'w'))
print(('fixed' if fixed else 'original'), len(out), 'acts;', sum(1 for v in out.values() if len(v['reg'].strip()) < 10), "with an empty 'reg'")
