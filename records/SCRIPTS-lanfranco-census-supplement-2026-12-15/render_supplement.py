"""Render the supplement bundle's page images (render.py of 2026-12-14: 110 dpi grey PNG, one per printed page).
    python3 render_supplement.py PAGES_JSON T1_PDF T2_PDF OUT_DIR"""
import json, subprocess, sys, os
pg = json.load(open(sys.argv[1])); F = {1: sys.argv[2], 2: sys.argv[3]}; out = sys.argv[4]
OFF = {1: -14, 2: 2}; os.makedirs(out, exist_ok=True)
for t, printed in pg:
    dst = f'{out}/T{t}-p{printed:03d}.png'
    if os.path.exists(dst): continue
    subprocess.run(['pdftoppm', '-f', str(printed-OFF[t]), '-l', str(printed-OFF[t]), '-r', '110', '-gray', '-png', '-singlefile', F[t], dst[:-4]], check=True)
print('pages', len(os.listdir(out)))
