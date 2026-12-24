"""Recount the fixed public records. No third-party code is imported or run."""
from pathlib import Path
import csv, json, subprocess
from collections import Counter

root = Path(__file__).resolve().parent

def rows(name):
    with (root / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

projects = rows('projects.csv')
sources = rows('evidence.csv')
for p in projects:
    folder = root / p['子模块']
    revision = subprocess.check_output(['git', '-C', str(folder), 'rev-parse', 'HEAD'], text=True).strip()
    assert revision == p['固定提交'], folder
    for ref in (r for r in sources if r['项目'] == p['简称']):
        file = folder / ref['文件']
        assert 1 <= int(ref['起始行']) <= int(ref['结束行']) <= len(file.read_text(encoding='utf8').splitlines()), file
        assert ref['固定链接'] == f"{p['原址']}/blob/{revision}/{ref['文件']}#L{ref['起始行']}-L{ref['结束行']}"
print('Pinned repositories / source links:', len(projects), len(sources))
log = root / 'projects/05-eljazari/benchmarks/results/2026-10-26-v4/runs.jsonl'
runs = [json.loads(s) for s in log.read_text(encoding='utf8').splitlines() if s.strip()]
print('Run 4:', len(runs), 'records,', len(set(s['case_id'] for s in runs)), 'prompts')
for category in ('supported','impossible','unsupported','ambiguous'):
    group = [r for r in runs if r['category'] == category]
    print(category, len(group), dict(Counter(r['expected_met'] for r in group)))
ok = [r for r in runs if r['category'] == 'supported' and r['outcome'] == 'accepted']
print('Accepted supported cases by design source:', dict(Counter(r['design']['source'] for r in ok)))
print('Scored failures:', [(r['case_id'], r['repeat']) for r in runs if r['expected_met'] is False])
bom = rows('projects/06-quiver/assets/bom/BOM-REV2.csv')
print('BOM entries:', len(bom), 'with TODO-VERIFY in notes:', sum('TODO-VERIFY' in row['notes'] for row in bom))
