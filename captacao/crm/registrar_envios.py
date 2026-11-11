"""Lê linhas 'ordem | @ | status livre' de um relatório de envio, atualiza a fila e gera o batch para o db do CRM."""
import csv, json, sys, re
fila, rel, out, ts = sys.argv[1:5]
R = list(csv.DictReader(open(fila)))
by = {r['ordem']: r for r in R}
W = []
for l in open(rel):
    p = [x.strip() for x in l.split('|')]
    if len(p) < 3 or not p[0].isdigit(): continue
    r = by[p[0]]; t = p[2].lower()
    if t.startswith('enviado') or t.startswith('entregue'): st = 'enviado'
    elif 'não entregue' in t: st = 'nao_entregue'
    elif 'conversa' in t: st = 'ja_conversou'
    elif 'outra plataforma' in t or 'outro sistema' in t or 'outro software' in t: st = 'outra_plataforma'
    else: st = 'pular'
    r['status'] = st if st != 'pular' else 'pular (' + p[2].split(':', 1)[-1].strip() + ')'
    if st != 'pular':
        tx = p[3].split(' ')[0].lower().replace('ç','c') if len(p) > 3 else ''
        seg = {'satisfeitas': 'engajadas', 'friasa': 'frias-a', 'friasb': 'frias-b'}.get(tx, tx if tx in ('sair','cobranca','suporte','recursos') else r['segmento'])
        d = {'st': st, 'v': seg, 'at': ts}
        if st == 'enviado': d['sent'] = ts
        W.append({'op': 'set', 'collection': 'leads', 'doc_id': r['instagram'].lstrip('@'), 'data': d})
w = csv.DictWriter(open(fila, 'w', newline=''), fieldnames=R[0].keys()); w.writeheader(); w.writerows(R)
json.dump(W, open(out, 'w'), ensure_ascii=False)
from collections import Counter
print(len(W), Counter(r['status'].split(' (')[0] for r in R))
