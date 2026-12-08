"""Regenerate the post's figures from its public companion CSVs."""
from pathlib import Path
import csv
from statistics import mean
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]/'posts/when-llms-failed-at-traffic-control'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#b3b8b4','text.color':'#263c39','axes.labelcolor':'#263c39','xtick.color':'#52635f','ytick.color':'#263c39','figure.facecolor':'#faf9f5','axes.facecolor':'#faf9f5','savefig.facecolor':'#faf9f5'})
rows=list(csv.DictReader((ROOT/'data/early-comparison.csv').open()))
order=['fixed_time','longest_queue','hold','grpo_20','ppo_40']
labels=['Fixed-time','Longest-queue-first','Always HOLD','Qwen · GRPO 20 epochs','Qwen · PPO 40 epochs']
values=[mean(float(r['completed_trips']) for r in rows if r['controller']==c) for c in order]
fig,ax=plt.subplots(figsize=(9.2,4.0),layout='constrained')
colors=['#197264','#748d87','#b4bbb4','#b66c48','#b66c48']
bars=ax.barh(labels,values,color=colors,height=.58,zorder=3);ax.invert_yaxis();ax.set_xlim(0,20);ax.set_xticks([0,5,10,15,20]);ax.set_xlabel('Mean completed trips per 60-second episode',labelpad=12);ax.tick_params(axis='y',length=0,pad=12);ax.xaxis.grid(True,color='#e1e4df',zorder=0)
for bar,v in zip(bars,values):ax.text(v+.25,bar.get_y()+bar.get_height()/2,f'{v:.1f}',va='center',fontweight='bold')
for ext in ['svg','png']:fig.savefig(ROOT/f'figures/early-comparison.{ext}',dpi=180,bbox_inches='tight')
plt.close(fig)
rows=list(csv.DictReader((ROOT/'data/fifty-epochs.csv').open()));fig,ax=plt.subplots(figsize=(9.2,4.6),layout='constrained')
x=[int(r['epoch']) for r in rows];y=[float(r['completed_trips']) for r in rows]
ax.axhline(17,color='#197264',linestyle='--',lw=1.8,label='Fixed-time reference · 17.0 trips')
ax.plot(x,y,color='#b66c48',lw=2,marker='o',markersize=4,label='Qwen · structured-only PPO')
ax.set_xlim(-1,51);ax.set_ylim(0,20);ax.set_yticks([0,5,10,15,20]);ax.set_xlabel('Completed PPO epochs',labelpad=10);ax.set_ylabel('Mean completed trips',labelpad=10);ax.yaxis.grid(True,color='#e1e4df');ax.legend(frameon=False,loc='lower left',fontsize=10);ax.annotate('Final: 11.9',xy=(50,11.9),xytext=(39,8),arrowprops={'arrowstyle':'-','color':'#b66c48'},color='#8d4d30')
fig.savefig(ROOT/'figures/fifty-epochs.svg',bbox_inches='tight');plt.close(fig)
