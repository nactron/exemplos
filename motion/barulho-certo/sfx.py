import numpy as np, wave
SR=48000; DUR=22.5; mix=np.zeros(int(SR*DUR)); rng=np.random.default_rng(7)
def add(sig,t,g=1.0):
    i=int(t*SR); n=min(len(sig),len(mix)-i)
    if n>0: mix[i:i+n]+=sig[:n]*g
def env(n,a,d):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def lp(x,k):  # simple moving-average lowpass
    return np.convolve(x,np.ones(k)/k,'same')
def click():
    n=int(.03*SR); x=rng.standard_normal(n)*env(n,.0005,.004)
    x=x-lp(x,6)  # highpass-ish
    t=np.arange(n)/SR; x+=0.5*np.sin(2*np.pi*rng.uniform(1800,2600)*t)*env(n,.0003,.003)
    return x
def whoosh(L=.45):
    n=int(L*SR); x=rng.standard_normal(n); t=np.arange(n)/SR
    k=(8+40*(1-np.sin(np.pi*t/L))).astype(int)
    y=np.array([0.0]*n); c=np.cumsum(np.insert(x,0,0))
    idx=np.arange(n); lo=np.clip(idx-k//2,0,n); hi=np.clip(idx+k//2,0,n)
    y=(c[hi]-c[lo])/np.maximum(hi-lo,1)
    return y*np.sin(np.pi*t/L)**2*3
def pop():
    n=int(.12*SR); t=np.arange(n)/SR; f=250+500*np.exp(-t/.02)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.001,.035)
def impact():
    n=int(.7*SR); t=np.arange(n)/SR; f=55+60*np.exp(-t/.05)
    x=np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.22)
    x+=lp(rng.standard_normal(n),20)*env(n,.001,.05)*2
    return x
def ding():
    n=int(1.2*SR); t=np.arange(n)/SR
    return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/d) for f,a,d in[(1318.5,.6,.5),(1975.5,.35,.35),(2637,.2,.2)])*np.minimum(1,t/.002)
def tick():
    n=int(.05*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*1100*t)*env(n,.001,.012)
def err():
    out=[]
    for f,L in [(330,.16),(0,.04),(233,.34)]:
        n=int(L*SR); t=np.arange(n)/SR
        if f==0: out.append(np.zeros(n)); continue
        x=np.sign(np.sin(2*np.pi*f*t))*0.6+np.sign(np.sin(2*np.pi*f*1.01*t))*0.4
        x=lp(x,4)*np.minimum(1,t/.004)*np.minimum(1,(L-t)/.02)
        out.append(x)
    return np.concatenate(out)
def key(space=False):
    n=int(.09*SR); t=np.arange(n)/SR
    clack=rng.standard_normal(n)*env(n,.0003,.006); clack=clack-lp(clack,3)
    thock=np.sin(2*np.pi*(140 if space else rng.uniform(190,260))*t)*env(n,.001,.025)
    tick=np.sin(2*np.pi*rng.uniform(2500,3400)*t)*env(n,.0002,.003)
    rel=np.zeros(n); j=int(rng.uniform(.035,.05)*SR); m=int(.02*SR)
    rel[j:j+m]=(rng.standard_normal(m)*env(m,.0002,.003))*0.35
    return clack*0.9+thock*(1.0 if space else 0.6)+tick*0.4+rel
def mclick():
    n=int(.04*SR); t=np.arange(n)/SR
    a=np.sin(2*np.pi*3200*t)*env(n,.0002,.002)+rng.standard_normal(n)*env(n,.0002,.0015)*0.6
    b=np.zeros(int(.07*SR)); b[:n]=a*0.7
    return np.concatenate([a,b])

def shimmer(L=1.6):
    n=int(L*SR); t=np.arange(n)/SR
    return sum(np.sin(2*np.pi*f*t)*np.exp(-t/d)*a for f,a,d in [(1760,.3,.9),(2217,.25,.7),(2637,.2,.6),(3520,.12,.4)])*np.minimum(1,t/.05)
def riser(L=.9):
    n=int(L*SR); t=np.arange(n)/SR; x=rng.standard_normal(n); y=lp(x,6)
    return y*(t/L)**2.2*1.6
def drone(L):
    n=int(L*SR); t=np.arange(n)/SR
    x=0.5*np.sin(2*np.pi*55*t)+0.3*np.sin(2*np.pi*82.4*t)+0.2*np.sin(2*np.pi*110*t*(1+0.002*np.sin(t)))
    e=np.minimum(1,t/1.5)*np.minimum(1,(L-t)/1.5); return x*e
def knock():
    n=int(.08*SR); t=np.arange(n)/SR
    m=np.sin(2*np.pi*620*t)*env(n,.0005,.012)+np.sin(2*np.pi*1450*t)*env(n,.0003,.008)*.6+rng.standard_normal(n)*env(n,.0002,.004)*.5
    return m
def shutter():
    n=int(.12*SR); x=rng.standard_normal(n)*env(n,.0005,.02); x=x-lp(x,5)
    return np.concatenate([x,np.zeros(int(.04*SR)),x*0.6])

add(drone(22.5),0,0.10)
add(riser(.8),0.15,0.35); add(impact(),0.9,0.9); add(shimmer(),0.95,0.35)
for tt in [2.45,5.0,10.9,16.7,18.9]: add(whoosh(),tt-0.25,0.4)
add(whoosh(.7),7.35,0.5)
add(pop(),2.62,0.4); add(pop(),2.9,0.55)
for tt in [3.08,3.46,3.85,4.23,4.62]: add(knock(),tt,0.6); add(knock(),tt+0.11,0.4)
add(pop(),5.3,0.35); add(err(),6.0,0.45)
add(tick(),7.8,0.2)
add(mclick(),10.22,0.8); add(shutter(),10.33,0.7)
for tt in [11.3,12.1,12.9]: add(tick(),tt,0.35)
for tt in [11.9,12.7,13.5]: add(pop(),tt,0.35)
add(ding(),13.8,0.5)
for tt in [14.55,15.05,15.55]: add(whoosh(.35),tt-0.12,0.3); add(pop(),tt+0.3,0.5)
add(tick(),16.95,0.2); add(impact(),17.55,0.6)
add(riser(.6),18.5,0.3); add(impact(),19.05,0.85); add(shimmer(),19.1,0.35)
add(pop(),19.9,0.3); add(pop(),20.2,0.55); add(ding(),20.75,0.4)
mix=mix/np.max(np.abs(mix))*0.89
st=(mix*32767).astype(np.int16)
with wave.open('sfx.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(st.tobytes())
