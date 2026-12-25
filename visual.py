import json
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
ROOT=Path(__file__).resolve().parent
s=json.loads((ROOT/'results.json').read_text())
m=s['mean_reaction_speed']; tail=s['slowest_10pct_speed']
bg='#F8F4EA'; ink='#233331'; quiet='#586560'; orange='#B84930'; teal='#497B6F'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12})
fig=plt.figure(figsize=(8,9),dpi=150,facecolor=bg)
ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,800);ax.set_ylim(0,900);ax.set_aspect('equal');ax.axis('off')
def txt(x,y,t,fs=12,c=ink,w='normal',ha='left',font='DejaVu Sans'):
 ax.text(x,y,t,fontsize=fs,color=c,fontweight=w,ha=ha,va='center',fontfamily=font)
txt(44,858,'SLEEP & ATTENTION',11,quiet,'bold')
ax.plot([44,756],[835,835],color=ink,lw=.85)
txt(44,779,'One night without sleep.',26,ink,'bold',font='DejaVu Serif')
txt(44,719,f'{m["n_slower"]} out of {m["n"]}',40,orange,'bold')
txt(44,661,'people reacted more slowly',20,ink)
txt(44,627,'in a reaction-time test the following day.',14,quiet)
for i in range(20):
 color=orange if i<m['n_slower'] else teal
 ax.add_patch(Circle((62+(i%10)*74,562-(i//10)*75),radius=26,facecolor=color,edgecolor='none'))
ax.add_patch(Circle((54,424),radius=8,facecolor=orange));txt(70,424,'Slower',12,ink)
ax.add_patch(Circle((310,424),radius=8,facecolor=teal));txt(326,424,'Faster',12,ink)
ax.plot([44,756],[383,383],color='#D7D3C8',lw=1)
txt(44,338,'HOW MUCH DID REACTION SPEED CHANGE?',12,quiet,'bold')
txt(44,284,f'{-m["percent_change"]:.0f}% lower',26,orange,'bold');txt(44,241,'Average reaction speed',13,ink)
txt(425,284,f'{-tail["percent_change"]:.0f}% lower',26,orange,'bold');txt(425,241,'Slowest 10% of reactions',13,ink)
txt(44,193,'Change in group average speed, from baseline to sleep loss.',10,quiet)
ax.plot([44,756],[162,162],color='#D7D3C8',lw=1)
txt(44,130,'20 participants with complete paired tests; no control-group test data in S4.',9,quiet)
txt(44,104,'Source: Elmenhorst et al., PLOS Biology, June 2026. S4 Data.',10,quiet)
txt(44,78,'doi: 10.1371/journal.pbio.3003816.s007',10,quiet)
txt(44,51,'This measures attention after total sleep deprivation, not all thinking ability.',9.5,quiet)
fig.savefig(ROOT/'sleep-and-reaction-speed.png',dpi=150,facecolor=bg)
