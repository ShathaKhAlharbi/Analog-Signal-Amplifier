"""Retrospective first-order models. No historical measurement data is generated."""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def parallel(a, b):
    return 1 / (1/a + 1/b)

def amplifier():
    vcc, r1, r2, rc, re, beta, vbe, vt = 10, 31600, 10000, 2200, 1000, 150, .7, .025
    rth = parallel(r1, r2)
    ib = (vcc*r2/(r1+r2)-vbe)/(rth+(beta+1)*re)
    ie, ic = (beta+1)*ib, beta*ib
    ve, vb = ie*re, ie*re+vbe
    vc = vcc-ic*rc
    return dict(vb=vb, ve=ve, vc=vc, ie=ie, re=vt/ie, av=-rc/(vt/ie), zin=parallel(rth,beta*vt/ic), zout=rc, iamp=ic+(vcc-vb)/r1)

def regulator(iamp):
    vz, rs, c, f, izmin = 10, 120, .0022, 50, .005
    peak_low = 10.8*math.sqrt(2)-1.4
    peak_high = 13.2*math.sqrt(2)-1.4
    imax = (peak_high-vz)/rs
    ripple = imax/(2*f*c)
    valley = peak_low-ripple
    imin = (valley-vz)/rs
    ilmax = imin-izmin-iamp
    return dict(vz=vz,rs=rs,peak_low=peak_low,peak_high=peak_high,imax=imax,ripple=ripple,valley=valley,imin=imin,izmin=izmin,ilmax=ilmax,rlmin=vz/ilmax,rlmin_alone=vz/(imin-izmin),pzmax=vz*imax,prmax=imax**2*rs,iz470=imin-iamp-vz/470)

def save_csv(path, header, rows):
    with path.open('w',newline='') as f:
        writer=csv.writer(f); writer.writerow(header); writer.writerows(rows)

def main():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    a=amplifier(); r=regulator(a['iamp'])
    data=ROOT/'data'; imgs=ROOT/'images/results'
    data.mkdir(exist_ok=True); imgs.mkdir(parents=True,exist_ok=True)
    comparisons=[('VB','V',2.33,a['vb']),('VE','V',1.63,a['ve']),('VC','V',6.41,a['vc']),('IE','mA',1.63,a['ie']*1e3),('beta','-',150,150),('re','ohm',15.34,a['re']),('Av','V/V',-143.4,a['av']),('Zin','kohm',1.75,a['zin']/1e3),('Zout','kohm',2.2,a['zout']/1e3)]
    save_csv(data/'bias-comparison.csv',['parameter','unit','reported','reconstructed'],[(n,u,x,round(y,6)) for n,u,x,y in comparisons])
    rows=['# Generated analytical summary','','Retrospective model, not measured or SPICE results.','','| Quantity | Unit | Archived | Reconstructed |','|---|---|---:|---:|']+[f'| {n} | {u} | {x} | {y:.3f} |' for n,u,x,y in comparisons]
    rows+=['','## Nominal regulator model','','| Quantity | Value |','|---|---:|',f'| Amplifier rail current | {a["iamp"]*1000:.3f} mA |',f'| Low-line rectified peak | {r["peak_low"]:.3f} V |',f'| High-line rectified peak | {r["peak_high"]:.3f} V |',f'| Conservative approximate ripple | {r["ripple"]:.3f} V |',f'| Minimum estimated reservoir valley | {r["valley"]:.3f} V |',f'| Minimum series current | {r["imin"]*1000:.3f} mA |',f'| Maximum extra load current | {r["ilmax"]*1000:.3f} mA |',f'| Minimum extra load, amplifier attached | {r["rlmin"]:.2f} Ω |',f'| Minimum load, regulator alone | {r["rlmin_alone"]:.2f} Ω |',f'| Zener current at 470 Ω, low line | {r["iz470"]*1000:.2f} mA |',f'| Peak no-load Zener power | {r["pzmax"]:.3f} W |',f'| Peak series resistor power | {r["prmax"]:.3f} W |','','Real tolerances and hardware measurements remain necessary.']
    (data/'summary.md').write_text('\n'.join(rows)+'\n',encoding='utf-8')
    loads=[100*10**(i/80*4) for i in range(81)]
    gain=[-parallel(a['zout'],x)/a['re'] for x in loads]
    save_csv(data/'amplifier-load-sweep.csv',['ac_load_ohm','midband_gain_v_per_v'],zip(loads,gain))
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig,ax=plt.subplots(figsize=(8,4.2),layout='constrained'); ax.semilogx(loads,gain,color='#087E8B',lw=2.5,label='Loaded gain'); ax.axhline(-143.4,ls='--',color='#64748B',label='Archived gain (reference)'); ax.set(xlabel='AC output load (Ω)',ylabel='Voltage gain (V/V)',title='Common-emitter amplifier | calculated midband gain'); ax.grid(alpha=.2); ax.legend(frameon=False); fig.savefig(imgs/'amplifier-loading.png',dpi=170); plt.close(fig)
    loads=list(range(200,1501,10)); reserve=[(r['imin']-a['iamp']-10/x)*1000 for x in loads]
    save_csv(data/'regulator-load-sweep.csv',['dc_extra_load_ohm','available_zener_current_at_10v_ma','meets_5ma_reserve'],[(x,y,y>=5) for x,y in zip(loads,reserve)])
    fig,ax=plt.subplots(figsize=(8,4.2),layout='constrained'); ax.plot(loads,reserve,color='#087E8B',lw=2.5,label='Available Zener current at 10 V'); ax.axhline(5,ls='--',color='#B45309',label='Assumed minimum reserve'); ax.axvline(r['rlmin'],ls=':',color='#64748B'); ax.axvspan(200,r['rlmin'],color='#FBBF24',alpha=.16); ax.scatter([470],[r['iz470']*1000],color='#087E8B',zorder=5); ax.annotate('470 Ω candidate',(470,r['iz470']*1000),xytext=(580,-5),arrowprops={'arrowstyle':'->','color':'#64748B'}); ax.set(xlabel='Additional DC load (Ω)',ylabel='Current budget (mA)',title='Shunt regulator | low-line analytical current budget'); ax.grid(alpha=.2); ax.legend(frameon=False,loc='lower right'); fig.savefig(imgs/'regulator-loading.png',dpi=170); plt.close(fig)
    print(f"Nominal minimum extra DC load: {r['rlmin']:.2f} ohm")

if __name__=='__main__': main()
