import numpy as np, wave
SR=48000; DUR=19.2; mix=np.zeros(int(SR*DUR)); rng=np.random.default_rng(7)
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
for tt in [2.2,4.2,7.4,9.4,12.6,14.4]: add(whoosh(),tt-0.25,0.35)
for tt in [0.45,2.6,2.95,6.45,10.3,10.9,11.5,13.0,14.75,16.35]: add(pop(),tt,0.55)
def err():
    out=[]
    for f,L in [(330,.16),(0,.04),(233,.34)]:
        n=int(L*SR); t=np.arange(n)/SR
        if f==0: out.append(np.zeros(n)); continue
        x=np.sign(np.sin(2*np.pi*f*t))*0.6+np.sign(np.sin(2*np.pi*f*1.01*t))*0.4
        x=lp(x,4)*np.minimum(1,t/.004)*np.minimum(1,(L-t)/.02)
        out.append(x)
    return np.concatenate(out)
add(err(),8.25,0.45)
add(pop(),0.75,0.5); add(pop(),1.31,0.45); add(pop(),1.55,0.25); add(pop(),1.69,0.12)
Q=22
def key(space=False):
    n=int(.09*SR); t=np.arange(n)/SR
    clack=rng.standard_normal(n)*env(n,.0003,.006); clack=clack-lp(clack,3)
    thock=np.sin(2*np.pi*(140 if space else rng.uniform(190,260))*t)*env(n,.001,.025)
    tick=np.sin(2*np.pi*rng.uniform(2500,3400)*t)*env(n,.0002,.003)
    rel=np.zeros(n); j=int(rng.uniform(.035,.05)*SR); m=int(.02*SR)
    rel[j:j+m]=(rng.standard_normal(m)*env(m,.0002,.003))*0.35
    return clack*0.9+thock*(1.0 if space else 0.6)+tick*0.4+rel
QS="barbearia perto de mim"
for i,ch in enumerate(QS): add(key(ch==' '),4.8+i*0.7/len(QS)+rng.uniform(-.006,.006),1.0 if ch!=' ' else 1.15)
for tt in [5.55,5.75,5.95]: add(tick(),tt,0.35)
for tt in [0.15,2.35,4.35,7.55,9.5,12.75,14.45,15.6,16.1]: add(tick(),tt,0.15)
add(ding(),15.2,0.5)
def mclick():
    n=int(.04*SR); t=np.arange(n)/SR
    a=np.sin(2*np.pi*3200*t)*env(n,.0002,.002)+rng.standard_normal(n)*env(n,.0002,.0015)*0.6
    b=np.zeros(int(.07*SR)); b[:n]=a*0.7
    return np.concatenate([a,b])
add(mclick(),17.45,0.7); add(pop(),17.56,0.35)
add(whoosh(.5),16.75,0.15)
mix=mix/np.max(np.abs(mix))*0.89
st=(mix*32767).astype(np.int16)
with wave.open('sfx.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(st.tobytes())
