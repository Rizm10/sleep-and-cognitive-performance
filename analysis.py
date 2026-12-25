"""Reanalyse PLOS Biology S4 data (Elmenhorst et al., 2026).
Usage: python analysis.py
Download source S4 spreadsheet from its DOI; no trial-level data supplied.
"""
from pathlib import Path
from urllib.request import urlretrieve
import json
import numpy as np
import pandas as pd
from scipy import stats

ROOT=Path(__file__).resolve().parent
SOURCE='https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.3003816.s007'
FILE=ROOT/'data.xlsx'
if not FILE.exists():
    urlretrieve(SOURCE,FILE)

d=pd.read_excel(FILE)
d.columns=d.columns.str.strip()
assert len(d)==40 and d.subjectID.nunique()==20
assert not d.duplicated(['subjectID','#Scan']).any() and not d.isna().any().any()
assert set(d['#Scan'])=={1,2} and set(d['Group'])=={2}
assert (d.groupby('subjectID').size()==2).all()
cols={'mean_reaction_speed':'Reactspeed','slowest_10pct_speed':'0.1 Percentile (Reactspeed)'}
assert (d[list(cols.values())]>0).all().all()
data=d.pivot(index='subjectID',columns='#Scan',values=['KSS',*cols.values()])
summary={}
for key,col in cols.items():
    a,b=data[col][1],data[col][2]
    delta=b-a
    ci=stats.t.interval(0.95,len(delta)-1,loc=delta.mean(),scale=stats.sem(delta))
    summary[key]=dict(n=len(a),baseline=float(a.mean()),deprived=float(b.mean()),
        baseline_sd=float(a.std()),deprived_sd=float(b.std()),
        percent_change=float((b.mean()/a.mean()-1)*100),
        n_slower=int((delta<0).sum()),n_faster=int((delta>0).sum()),n_same=int((delta==0).sum()),
        paired_mean_diff=float(delta.mean()),paired_mean_diff_ci95=list(map(float,ci)),
        wilcoxon_p=float(stats.wilcoxon(b,a).pvalue))
# Compare individual relative changes only as exploratory evidence; CI includes zero.
relative_change=lambda col: (data[col][2]/data[col][1]-1)*100
contrast=relative_change(cols['slowest_10pct_speed'])-relative_change(cols['mean_reaction_speed'])
summary['relative_contrast']={'difference_pp':float(contrast.mean()),'ci95':list(map(float,stats.t.interval(.95,len(contrast)-1,loc=contrast.mean(),scale=stats.sem(contrast)))),'paired_t_p':float(stats.ttest_1samp(contrast,0).pvalue)}
# Check summary against published S3 Table (rounded to 1 decimal)
for key,expected in [('mean_reaction_speed',[4.4,.5,4.1,.5]),('slowest_10pct_speed',[3.5,.4,3.2,.4])]:
    actual=[round(summary[key][k],1) for k in ['baseline','baseline_sd','deprived','deprived_sd']]
    assert actual==expected,(key,actual,expected)
assert [round(data['KSS'][1].mean(),1),round(data['KSS'][1].std(),1),round(data['KSS'][2].mean(),1),round(data['KSS'][2].std(),1)]==[2.9,1.4,6.2,1.8]
(ROOT/'results.json').write_text(json.dumps(summary,indent=2))
if __name__=='__main__':print(json.dumps(summary,indent=2))
