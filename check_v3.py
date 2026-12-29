"""Audit saved V3 results. Run beside CodePSI_HW4_v3.zip or the extracted CSVs."""
from pathlib import Path
import csv, io, zipfile
from collections import Counter
root = Path(__file__).resolve().parent
archive = root / 'CodePSI_HW4_v3.zip'
def load(name):
    if (root / name).exists():
        data = (root / name).read_bytes()
    else:
        with zipfile.ZipFile(archive) as z:
            data = z.read(name)
    return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'))))
def check(ok, label):
    if not ok:
        raise ValueError(label)
    print('OK', label)
rows, summary, runs = map(load, ('details.csv','summary.csv','runs.csv'))
methods = 'Full Body Raw AST Names PairRaw PairNorm'.split()
check(len(rows)==101 and len(summary)==8, '101 rows in 8 groups')
check(Counter(r['group'] for r in rows)=={s['group']:int(s['n']) for s in summary},'group sizes')
for s in summary:
    group = [r for r in rows if r['group']==s['group']]
    check(all(sum(int(r[m]) for r in group)==int(s[m]) for m in methods)
          and sum(r['Body']==r['Names']=='1' for r in group)==int(s['both_hits']), s['group'])
cross=[r for r in rows if r['group']=='CrossRecord']
check(len(cross)==10 and all(r['Body']==r['Names']=='1' and r['PairNorm']=='0' for r in cross),'10 separate hits, 0 pair hits')
check(any((r['source'],r['prompt_ids'],r['answer_ids'],r['same_ids'])==('MBPP/629','MBPP/629','MBPP/632','') for r in cross),'629 + 632')
check(Counter((r['method'],r['rep']) for r in runs)==Counter((m,str(i)) for m in methods for i in (1,2,3)), '21 run records')
print('CSV consistency only. Run the notebook for fresh OPRF comparisons.')
