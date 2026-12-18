from pathlib import Path
src=Path('../score.py').read_text('utf8').split('# Water theme')[0]
exec(src.replace('sr*60','sr*120').replace("Path('wav')","Path('../wav')"))
rest=Path('../mix.py').read_text('utf8')
exec(rest[rest.index('def reverb'):rest.index('for start,end in [(0.')])
exec(rest[rest.index('def smoothmaster'):rest.index('voice=reverb')])
from lines import starts
duck=np.ones(N,'f'); lips=np.zeros((3600,3),'f')
for i,a in enumerate(starts):
    f=('vo' if i in (0,14,18,21,22) else 'talk')+str(i)+'.wav'
    rate,x=wavfile.read('talk14.wav' if i==23 else f)
    active=np.flatnonzero(abs(x)>250)
    x=x[active[0]-n(.08):active[-1]+n(.13)].astype('f')/32768.
    t0=(a if i else .98)-.08
    x=filt(x,78,'high')
    x+=.105*filt(x,[160,371],'band')+.082*filt(x,[2500,4700],'band')
    x=np.tanh(x*(.155/rms(x)))*fade(np.arange(len(x))/sr,.042,.081)
    put(x,t0,{21:.115,22:-.137}.get(i,0),voice)
    if i in (14,21,22):
        env=ndimage.gaussian_filter1d((x[:len(x)//480*480].reshape(-1,480)**2).mean(1),2.)**.5
        lips[:,[14,21,22].index(i)]=np.interp(np.arange(3600)/30+.031,np.arange(len(env))*.01+t0,np.clip(env*4.,0.,1.),left=0,right=0)
    env=fade(tarr(len(x)/sr+1.26),.66,.72)
    t=n(t0-.57);duck[t:t+len(env)]=np.minimum(duck[t:t+len(env)],1.-.37*env)
    print(i,t0,round(t0+len(x)/sr,3),flush=True)
# Facial motion now uses syllable curves.
for start,end in [(0,36.9),(90.7,120)]:
    bed(start,end,[221,2040],.009,.92)
    bed(start,end,[82,324],.008,.96)
    bed(start,end,[3210,5710],.0024,1.2)
for a,b in [(17,31),(35,46),(43,71),(70,91),(89,100),(102,119)]:
    bed(a,b,[69,487],.0068)
    bed(a,b,[1580,4370],.0029)
for a,b in [(0,6.9),(6.9,12.6),(23.84,29.98),(100.06,105.89),(111.63,119.3)]:
    for t in np.arange(a+.78,b,2.62):
        z=tarr(1.24)
        put((noise(z,[267,1489])+.46*noise(z,[2030,5610]))*.012*fade(z,.15,.96),t,.22,air)
        for j in range(19):
            v=tarr(.151);f=rng.uniform(400,1682)
            put(.008*np.sin(6.283*f*(v+v*v*2))*fade(v,.002,.091)*np.exp(-v*28),t+rng.uniform(0,.577),.29,air)
for a,b,step in [(35.58,40.43,.62),(40.43,44.3,.62),(59.92,65.91,.62),(65.91,70.69,.37),(70.69,75.71,.37)]:
    for index,t in enumerate(np.arange(a+(step-.57%step if a!=40.43 else .16),b,step)):
        if a==59.92:
            t=1804/30+.62-.266667+index*.62
        if a==65.91:t-=65.91-1969/30
        z=tarr(.33)
        x=(noise(z,[107,335])+.34*noise(z,[1100,3200]))*fade(z,.012,.21)*np.exp(-z*17)
        gain=rng.uniform(.011,.021)
        if a==59.92 and index==9:
            for m in range(5):
                put(x*(.011+.001*(m%2)),57.33+.1+m*.62,.12,air)
        else:
            put(x*gain,t,.12,air)
for a in [2.8,11.8,16.4,22.43,28.8,41.52,46.71,51.67,58.84,64.26,69.8,81.8,85.21,89.7,115.75]:
    p=rng.uniform(-.78,.78)
    for j in range(rng.integers(2,5)):
        z=tarr(rng.uniform(.107,.214))
        f=rng.uniform(1820,3180)
        x=np.sin(6.283*f*(z+.011*np.sin(z*26)))
        put(x*fade(z,.053,.076)*.0067,a+j*.255,p,air)
for t in [.21,35.59,44.3,91.89,112.]:chime(t,.023)
changes=[(.46,38,45,62),(6.89,43,50,59),(12.6,45,52,62),(17.88,38,50,66),(23.9,43,50,62),(29.98,40,47,59),(35.69,35,47,54),(40.55,45,52,57),(44.25,38,45,66),(48.15,43,50,62),(53.68,38,50,57),(59.95,40,47,59),(65.91,43,50,62),(70.71,38,45,62),(75.84,45,52,59),(81.25,43,50,62),(85.96,38,50,66),(91.75,35,42,59),(96.1,40,47,59),(100.11,43,50,62),(105.98,45,52,64),(111.62,38,45,62)]
for j,(t,b,m,h) in enumerate(changes):
    duration=(changes[j+1][0] if j<21 else 119.42)-t
    chord(t,duration,b,m,h,.029 if j in [0,6,7,14,18] else .044)
    seq=[b,m,m+12,h,69,66,62] if j%2==0 else [b+12,m+12,h,64,62,59,57]
    for k,offset in enumerate([0,.105,.247,.41,.595,.681,.845]):
        if j in [6,14,18] and k>1:break
        if j%3==2 and k in (1,5):continue
        qin([(t+offset*duration,seq[k],(.085 if k==0 else .049)*rng.uniform(.71,1.2),.32 if k==3 else 0)])
for t,seq in [(4.91,[62,64,66,69]),(11.1,[69,71,69,66,64,62]),(20.27,[66,69,71,74,71]),(26.71,[69,66,64,62]),(42.22,[57,59,62,64,69]),(50.91,[71,69,66,64,62]),(56.34,[62,59,57,59]),(63.13,[64,66,69,71,74]),(68.84,[71,69,66]),(82.79,[62,66,69,71]),(88.31,[74,71,69,66]),(95.78,[59,57,54]),(108.14,[64,66,69,64]),(113.41,[69,66,64,62])]:
    for k,m in enumerate(seq):
        d=[.63,.44,1.06,.61,.51][k%5] if k<len(seq)-1 else 1.89
        blow([(t,m,d+.094,.038 if k==0 else .044,.88 if k==0 else .26)])
        t+=d
voice=reverb(voice,1.62,6100,.052,.137)
music=reverb(music,3.36,5500,.034,.364)
music*=duck[:,None]*.741
master=smoothmaster(filt(voice+music+air,32,'high'))
master*=1.199*fade(tarr(120),.18,2.4)[:,None]
wavfileout('dialog.wav',master)
print('levels',rms(voice),rms(music),rms(air),rms(master),peak(master))
