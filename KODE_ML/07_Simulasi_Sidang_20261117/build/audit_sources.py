from pathlib import Path
import json, csv, hashlib, re, sys
import numpy as np
from sklearn.metrics import average_precision_score, roc_auc_score

BASE = Path(r'C:\Users\ACER\Documents\Marvel\Skripsi\Project Skripsi\Perfume-MultiLabel-Classifier')
REPORT = Path(r'C:\Users\ACER\Documents\Marvel\Skripsi\Laporan Skripsi\2521_skripsi_Marvel_Kevin_Nathanael')
OUT = Path(__file__).parent
RUN = BASE / 'KODE_ML/04_Hasil'
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
facts = {'scope': 'Read-only reconstruction of saved evidence; no fitting or tuning', 'candidates': []}
comparison = {x['candidate']: x for x in csv.DictReader((RUN/'comparison_all.csv').open(encoding='utf-8-sig'))}
for key in comparison:
    data = np.load(RUN/key/'test_predictions.npz', allow_pickle=False)
    y, p, d = data['truth'], data['probabilities'], data['decisions']
    assert y.shape == p.shape == d.shape == (1333, 109)
    assert np.array_equal(d, (p >= .5).astype('int8'))
    tp = ((y==1)&(d==1)).sum(axis=0); tn = ((y==0)&(d==0)).sum(axis=0)
    fp = ((y==0)&(d==1)).sum(axis=0); fn = ((y==1)&(d==0)).sum(axis=0)
    div = lambda a,b: np.divide(a,b,out=np.zeros(len(a),float),where=b!=0)
    metrics = {'auprc': np.mean([average_precision_score(y[:,j],p[:,j]) for j in range(109)]),
        'auroc': np.mean([roc_auc_score(y[:,j],p[:,j]) for j in range(109)]),
        'accuracy': np.mean((tp+tn)/(tp+tn+fp+fn)), 'specificity': np.mean(div(tn,tn+fp)),
        'precision': np.mean(div(tp,tp+fp)), 'recall': np.mean(div(tp,tp+fn)),
        'macro_f1_0_5': np.mean(div(2*tp,2*tp+fp+fn))}
    errors = {k: float(abs(v-float(comparison[key][k]))) for k,v in metrics.items()}
    assert max(errors.values()) < 1e-12
    summary=read(RUN/'robustness'/key/'robustness_summary.json')
    per_seed={s: x['metrics']['auprc'] for s,x in summary['per_seed'].items()}
    mean, sd = np.mean(list(per_seed.values())), np.std(list(per_seed.values()),ddof=1)
    assert abs(mean-float(comparison[key]['cv_ap_mean'])) < 1e-12
    assert abs(sd-float(comparison[key]['cv_ap_sd'])) < 1e-12
    facts['candidates'].append({'key':key,**{k:float(v) for k,v in metrics.items()},
        'cv_ap_mean':float(mean),'cv_ap_sd':float(sd),'per_seed':per_seed,
        'confusion':{k:int(v.sum()) for k,v in {'tp':tp,'tn':tn,'fp':fp,'fn':fn}.items()},
        'max_metric_difference':max(errors.values())})
    if key=='lgbm_D':
        facts['labels']=[{'label':str(name),'positives':int(y[:,j].sum()),
            'ap':float(average_precision_score(y[:,j],p[:,j])),
            'f1':float(div(2*tp,2*tp+fp+fn)[j])} for j,name in enumerate(data['labels'])]
        facts['all_negative_accuracy']=float(1-y.mean())

ds=BASE/'data/builds/perfume-five-grouped-v2'
train=np.load(ds/'train.npz'); test=np.load(ds/'test.npz')
feat=np.load(BASE/'data/builds/perfume-m2048-d8-v7/features.npz')
facts['dimensions']={k:list(feat[k].shape) for k in ('morgan','descriptors')}
facts['all_zero_target_rows']={'training':int((train['truth'].sum(axis=1)==0).sum()),'test':int((test['truth'].sum(axis=1)==0).sum())}
audit=read(ds/'audit.json'); facts['sources']=audit['sources']
assert sum(v['rows'] for v in facts['sources'].values())==13337
assert sum(v['accepted'] for v in facts['sources'].values())==11777
assert sum(v['rows']-v['accepted'] for v in facts['sources'].values())==1560
support=train['truth'].sum(axis=0)
assert (support>=30).all()
facts['training_support']={'min':int(support.min()),'max':int(support.max()),'below120':int((support<120).sum())}
# Check every displayed appendix AP against saved predictions, including rounded deltas.
appendix=(REPORT/'src/3.Akhir/rincian_evaluasi.tex').read_text(encoding='utf-8')
parts=appendix.split('\\begin{longtable}')[1:]
appendix_checks=[]
for alg,part in zip(['xgb','lgbm'],parts):
    pp=[np.load(RUN/f'{alg}_{c}'/'test_predictions.npz') for c in 'ABCD']
    lookup={str(n):j for j,n in enumerate(pp[0]['labels'])}
    count=0
    for line in part.splitlines():
        if ' & ' not in line: continue
        cells=line.split('&'); name=cells[0].strip()
        if name not in lookup: continue
        j=lookup[name]; n=int(cells[1]); vals=[float(cells[i].strip().replace(',','.')) for i in range(2,6)]
        real=[average_precision_score(x['truth'][:,j],x['probabilities'][:,j]) for x in pp]
        assert n==int(pp[0]['truth'][:,j].sum())
        assert all(abs(a-b)<=.0000051 for a,b in zip(vals,real))
        count+=1
    assert count==109
    appendix_checks.append({'algorithm':alg,'checked_labels':count,'result':'all displayed AP agree within rounding'})
facts['appendix_checks']=appendix_checks
sources=list(REPORT.glob('src/2.Isi/*.tex'))+[REPORT/'settings.tex',REPORT/'pustaka.bib',REPORT/'src/3.Akhir/rincian_evaluasi.tex']
facts['source_hashes']={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}
groups=list(csv.DictReader((ds/'groups.csv').open(encoding='utf-8-sig')))
g=np.asarray([int(r['group_id']) for r in groups]); splits=read(ds/'splits.json')
tr,te=np.asarray(splits['train']),np.asarray(splits['test'])
assert not set(g[tr]) & set(g[te])
assert not set(map(bytes,feat['morgan'][tr])) & set(map(bytes,feat['morgan'][te]))
facts['split_check']={'groups':len(set(g)),'largest_group':int(np.bincount(g).max()),'group_overlap':0,'identical_morgan2048_overlap':0}
combined=np.column_stack([feat['morgan'],feat['descriptors']]).astype('float32')
by_feature={}
for i,row in enumerate(combined): by_feature.setdefault(row.tobytes(),[]).append(i)
all_y=np.empty((6686,109),np.uint8); all_y[train['row_index']]=train['truth']; all_y[test['row_index']]=test['truth']
duplicates=[v for v in by_feature.values() if len(v)>1]
conflicts=[v for v in duplicates if len({all_y[i].tobytes() for i in v})>1]
facts['feature_identical_groups']={'groups':len(duplicates),'molecules':sum(map(len,duplicates)),'conflicting_groups':len(conflicts),'conflicting_molecules':sum(map(len,conflicts))}
selection=list(csv.DictReader((ds/'label_selection.csv').open(encoding='utf-8-sig')))
facts['label_selection']={'dictionary':len(selection),'selected':sum(r['selected']=='True' for r in selection)}
assert facts['label_selection']=={'dictionary':184,'selected':109}
active=[REPORT/'SKRIPSI.tex',REPORT/'settings.tex']+list(REPORT.glob('src/2.Isi/*.tex'))+[REPORT/'src/3.Akhir/lampiran.tex',REPORT/'src/3.Akhir/rincian_evaluasi.tex',REPORT/'src/3.Akhir/penggunaan_ai.tex']
cites=set()
for f in active:
    clean='\n'.join(line for line in f.read_text(encoding='utf-8').splitlines() if not line.lstrip().startswith('%'))
    for match in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',clean): cites.update(x.strip() for x in match.split(','))
bibkeys=set(re.findall(r'@\w+\{([^,]+),',(REPORT/'pustaka.bib').read_text(encoding='utf-8')))
facts['citations']={'active_cited_keys':len(cites),'bibliography_entries':len(bibkeys),'missing':sorted(cites-bibkeys),'unused':sorted(bibkeys-cites)}
assert not cites-bibkeys
(OUT/'facts.json').write_text(json.dumps(facts,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'candidates_checked':len(facts['candidates']),'metrics_checked':56,'appendix':appendix_checks,'all_zero':facts['all_zero_target_rows'],'support':facts['training_support'],'max_difference':max(c['max_metric_difference'] for c in facts['candidates'])},indent=2))
