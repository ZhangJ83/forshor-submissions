#!/usr/bin/env python3
import json, os, subprocess, sys, math, copy
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
BIN = os.environ.get('FORSHOR_RUST_BIN') or str(REPO / '.forshor-rust' / 'forshor')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'price'
WRAP = ('schema', 'title', 'legacyCompat', 'delta', 'phaseProductEntry', 'experiment', 'parity_iqft')
BOARD_SIZES = [{"n": 2048, "work": 2347, "rounds": 4096}]

def price_docs(ok, lines, outpath, rawdir=None):
    outdir = ROOT / 'out'; outdir.mkdir(exist_ok=True)
    proc = subprocess.run([BIN, '--clean'], input=''.join(lines).encode(), capture_output=True, timeout=3000)
    outs = [ln for ln in proc.stdout.decode('utf-8', 'replace').splitlines() if ln.strip()]
    if len(outs) != len(ok):
        print('WARN outs', len(outs), 'in', len(ok), 'rc', proc.returncode, 'stderr', proc.stderr[:400].decode('utf-8','replace'))
    recs = []
    with open(outdir / outpath, 'w', encoding='utf-8') as fo:
        for rel, line in zip(ok, outs):
            try: r = json.loads(line)
            except Exception as e:
                rec = {'path': rel, 'ok': False, 'reason': 'BADJSON', 'detail': str(e)}
                print(json.dumps(rec)); fo.write(json.dumps(rec)+'\n'); continue
            rec = {'path': rel, 'ok': bool(r.get('ok')), 'state': r.get('state')}
            bill = r.get('bill')
            if not (isinstance(bill, dict) and 'Q' in bill):
                ev = r.get('evaluations')
                evs = ev if isinstance(ev, list) else (list(ev.values()) if isinstance(ev, dict) else [])
                if evs:
                    e = evs[0]
                    insts = e.get('instances') if isinstance(e, dict) else None
                    if isinstance(insts, list) and insts:
                        inst = insts[0]
                        Qv = inst.get('Q_live', inst.get('Q'))
                        pr = inst.get('price') or {}
                        Tv = pr.get('T_model')
                        if Qv is not None and Tv is not None:
                            bill = {'Q': Qv, 'T': Tv, 'T_kind': pr.get('aggregation'), 'attribution': {}}
                            rec['Q_full'] = inst.get('Q')
                            rec['delta'] = e.get('delta') or e.get('preset') or e.get('label')
                            rec['n_evaluations'] = len(evs)
                            det = (((inst.get('contracts') or {}).get('transform_evidence') or {}).get('selective_kick') or {}).get('details') or {}
                            steps = det.get('steps') or {}
                            rec['kept1'] = (steps.get('step1') or {}).get('keptRotations')
                            rec['kept5'] = (steps.get('step5') or {}).get('keptRotations')
                            rec['identities'] = det.get('identities')
                            rec['kicks'] = det.get('kicks')
                            rec['baseT'] = pr.get('baseT') or pr.get('base_T')
                            rec['rot'] = pr.get('rotations')
                            rec['errorCeilingPpb'] = pr.get('errorCeilingPpb')
            if isinstance(bill, dict) and 'Q' in bill:
                Q = int(bill['Q']); T = float(bill['T'])
                rec.update(Q=Q, T=T, score=Q*T, T_kind=bill.get('T_kind'), version=bill.get('version'))
                att = bill.get('attribution') or {}
                if att:
                    rec['base_T'] = att.get('base_T'); rec['rot'] = att.get('rotations')
                if r.get('edition'): rec['edition'] = r.get('edition')
            else:
                rec['reason'] = r.get('reason') or (r.get('refusal') or {}).get('reason') or r.get('stage')
                rec['detail'] = str(r.get('detail'))[:300]
                rec['keys'] = list(r.keys())[:25]
            print(json.dumps({k: rec[k] for k in rec if k in ('path','ok','Q','T','score','kept1','kept5','identities','reason','detail')}), flush=True)
            fo.write(json.dumps(rec)+'\n'); recs.append(rec)
    return recs

def cli_doc(doc):
    if 'request' in doc and doc['request'].get('mode') == 'PhaseTripleProduct':
        d = {k: v for k, v in doc.items() if k in ('board', 'delta', 'experiment', 'head', 'phaseProductEntry', 'power_order', 'request', 'submitted')}
        d.setdefault('board', 'ptp')
        d['submitted'] = copy.deepcopy(doc.get('submitted', {}))
        return d
    if 'request' in doc:
        d = dict(doc)
        for k in ('schema', 'legacyCompat', 'title'): d.pop(k, None)
        d.setdefault('submitted', {})
        if 'board' not in d:
            d['board'] = 'ptp' if d['request'].get('mode') == 'PhaseTripleProduct' else 'pp'
        if d.get('board') == 'full':
            d.pop('delta', None)
            d['sizes'] = [dict(x) for x in (d.get('sizes') or BOARD_SIZES)]
        return d
    cli = {k: v for k, v in doc.items() if k not in WRAP}
    cli['sizes'] = [dict(x) for x in BOARD_SIZES]
    return cli

def price():
    listf = ROOT / 'in' / 'price.list'
    if not listf.exists(): print('no price.list'); return
    paths = [l.strip() for l in listf.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    lines, ok = [], []
    for rel in paths:
        p = ROOT / 'in' / rel
        if not p.exists(): p = Path(rel)
        try: doc = json.load(open(p, encoding='utf-8'))
        except Exception as e: print('SKIP', rel, e); continue
        if not isinstance(doc, dict): continue
        lines.append(json.dumps(cli_doc(doc), sort_keys=True, separators=(',', ':')) + '\n'); ok.append(rel)
    price_docs(ok, lines, 'price.jsonl')

def verify():
    listf = ROOT / 'in' / 'verify.list'
    if not listf.exists(): print('no verify.list'); return
    paths = [l.strip() for l in listf.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    outdir = ROOT / 'out'; outdir.mkdir(exist_ok=True)
    work = ROOT / 'ci_work'; work.mkdir(exist_ok=True)
    env = dict(os.environ, FORSHOR_RUST_BIN=BIN, PYTHONIOENCODING='utf-8')
    with open(outdir / 'verify.jsonl', 'w', encoding='utf-8') as fo:
        for rel in paths:
            p = ROOT / 'in' / rel
            if not p.exists(): p = Path(rel)
            tag = rel.replace('/', '_')
            v_out = str(work / f'v_{tag}.json'); r_out = str(work / f'r_{tag}.json')
            cmd = [sys.executable, '-B', str(REPO / 'evaluation/rust_v2/intake_rust.py'),
                   '--verify-only', '--policy', str(p), '--login', 'local-check',
                   '--verification-out', v_out, '--out', r_out, '--binary', BIN]
            try:
                proc = subprocess.run(cmd, cwd=str(REPO), env=env, capture_output=True, text=True, timeout=900)
                rj = json.loads(Path(r_out).read_text(encoding='utf-8')) if Path(r_out).is_file() else {}
                rec = {'path': rel, 'rc': proc.returncode, 'verified': bool(rj.get('verified')), 'reason': rj.get('reason'), 'stage': rj.get('stage')}
                if rec['verified'] and Path(v_out).is_file():
                    vj = json.loads(Path(v_out).read_text(encoding='utf-8'))
                    rec['digest'] = vj.get('digest'); rec['boards'] = vj.get('boards'); rec['bills'] = vj.get('bills')
            except Exception as e:
                rec = {'path': rel, 'verified': False, 'reason': 'exception: ' + str(e)[:300]}
            print(json.dumps(rec)[:500], flush=True)
            fo.write(json.dumps(rec)+'\n'); fo.flush()

def crt_base(N, c):
    m = N // c
    inv = pow(m % c, -1, c)
    t = ((-2) * inv) % c
    return (1 + m * t) % N

def legal(N, a):
    return N.bit_length()==2048 and N%2==1 and 1<a<N and math.gcd(a,N)==1 and pow(a,2,N)==1

def find_m_for_k(c, k):
    hi = ((1 << 2048) - 1) // c
    lo = (1 << 2047) // c + 1
    if math.gcd(k, c) == 1:
        residues = [((-2) * pow(k, -1, c)) % c]
    else:
        residues = []
        for mres in range(c):
            if math.gcd(mres, c) != 1: continue
            if ((-2) * pow(mres, -1, c)) % c == k % c: residues.append(mres)
    for mres in residues:
        for t in range(2048, 2030, -1):
            m = (1 << t) - 1
            if lo <= m <= hi and (m % c) == mres and math.gcd(m, c) == 1:
                N = c * m
                if N.bit_length() == 2048:
                    a = crt_base(N, c)
                    if (a - 1) // (N // c) == k and legal(N, a): return m
        m = hi - ((hi - mres) % c)
        if m % 2 == 0: m -= c
        step = 2 * c
        for _ in range(8):
            if lo <= m <= hi and m % 2 == 1 and math.gcd(m, c) == 1:
                N = c * m
                if N.bit_length() == 2048:
                    a = crt_base(N, c)
                    if (a - 1) // (N // c) == k and legal(N, a): return m
            m -= step
    return None

def full_scan():
    base = json.loads((ROOT / 'in' / 'base_full.json').read_text(encoding='utf-8'))
    params = json.loads((ROOT / 'in' / 'full_params.json').read_text(encoding='utf-8'))
    gen = ROOT / 'gen'; gen.mkdir(exist_ok=True)
    docs, labels = [], []
    for ent in params:
        c, k = int(ent['c']), int(ent['k'])
        m = find_m_for_k(c, k)
        if m is None:
            print('MISS', c, k); continue
        N = c * m; a = crt_base(N, c)
        doc = copy.deepcopy(base)
        doc['transforms']['modulus'] = str(N); doc['transforms']['base'] = str(a)
        doc['title'] = f"Full/1e-2: CRT c={c} k={k}"
        docs.append(doc); labels.append(f"c{c}_k{k}")
    # price in chunks of 80
    allrecs = []
    outdir = ROOT / 'out'; outdir.mkdir(exist_ok=True)
    with open(outdir / 'full_scan.jsonl', 'w', encoding='utf-8') as fo:
        for i in range(0, len(docs), 80):
            chunk_docs = docs[i:i+80]; chunk_labels = labels[i:i+80]
            lines = [json.dumps(cli_doc(d), sort_keys=True, separators=(',', ':')) + '\n' for d in chunk_docs]
            # inline parse to keep per-label records
            proc = subprocess.run([BIN, '--clean'], input=''.join(lines).encode(), capture_output=True, timeout=2400)
            outs = [ln for ln in proc.stdout.decode('utf-8', 'replace').splitlines() if ln.strip()]
            if len(outs) != len(chunk_docs): print('WARN chunk', i, len(outs), len(chunk_docs), proc.stderr[:300])
            for label, d, line in zip(chunk_labels, chunk_docs, outs):
                try: r = json.loads(line)
                except Exception as e:
                    rec = {'label': label, 'ok': False, 'reason': 'BADJSON', 'detail': str(e)}; print(json.dumps(rec)); fo.write(json.dumps(rec)+'\n'); continue
                rec = {'label': label, 'ok': bool(r.get('ok')), 'state': r.get('state')}
                ev = r.get('evaluations')
                evs = ev if isinstance(ev, list) else (list(ev.values()) if isinstance(ev, dict) else [])
                if evs:
                    inst = (evs[0].get('instances') or [None])[0]
                    if inst:
                        pr = inst.get('price') or {}
                        rec['Q'] = inst.get('Q_live', inst.get('Q'))
                        rec['T'] = pr.get('T_model')
                        rec['baseT'] = pr.get('baseT'); rec['rot'] = pr.get('rotations')
                        det = (((inst.get('contracts') or {}).get('transform_evidence') or {}).get('selective_kick') or {}).get('details') or {}
                        steps = det.get('steps') or {}
                        rec['kept1'] = (steps.get('step1') or {}).get('keptRotations')
                        rec['kept5'] = (steps.get('step5') or {}).get('keptRotations')
                        rec['identities'] = det.get('identities'); rec['kicks'] = det.get('kicks')
                        rec['charge'] = det.get('charge'); rec['saving'] = det.get('saving')
                        if rec.get('T') is not None: rec['score'] = rec['Q'] * rec['T']
                        if rec.get('T') is not None and rec['T'] < 419871922418.7476:
                            rec['BEAT'] = True
                            (outdir / f"beat_{label}.json").write_text(json.dumps(d, separators=(',', ':')), encoding='utf-8')
                if not rec.get('T'):
                    rec['reason'] = r.get('reason') or (r.get('refusal') or {}).get('reason') or r.get('stage')
                    rec['detail'] = str(r.get('detail'))[:300]
                print(json.dumps({k: rec[k] for k in rec if k in ('label','ok','Q','T','kept1','kept5','identities','BEAT','reason')}), flush=True)
                fo.write(json.dumps(rec)+'\n'); fo.flush(); allrecs.append(rec)
    print('DONE', len(allrecs))

if MODE == 'price': price()
elif MODE == 'verify': verify()
elif MODE == 'full': full_scan()
else: raise SystemExit('unknown mode ' + MODE)
