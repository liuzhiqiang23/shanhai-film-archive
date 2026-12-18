from score import *
def reverb(x,sec,hz,predelay,wet):
    w=empty()
    t=tarr(sec)
    for j in range(2):
        ir=noise(t,[140,hz])*np.exp(-6.9*t/sec)*fade(t,.021,.1)
        ir*=.36/np.sqrt(np.sum(ir*ir))
        ir=filt(ir,3300)
        for dt,a in [(.015,.16),(.041,.18),(.067,.14),(.114,.103),(.193,.088),(.281,.062)]:
            ir[n(dt*rng.uniform(.8,1.16))]+=a*rng.choice([-1,1])
        wet_track=signal.oaconvolve(.76*x[:,j]+.24*x[:,1-j],ir)
        w[n(predelay):,j]=wet_track[:N-n(predelay)]
    return x+wet*w
# Stereo ambience beds and short foley events.
def bed(start,end,band,gain,stroke=1.8):
    t=tarr(end-start)
    for sign in (-1,1):
        env=fade(t,stroke,stroke)
        env*=.79+.16*np.sin(t*2.62+.6*sign)+.19*np.sin(t*3.5+.21*sign)
        put(noise(t,band)*env*gain*.68,start,sign*.9,air)
for start,end in [(0.,6.71),(52.66,60)]:
    bed(start,end,[240,2600],.0095,.62)
    bed(start,end,[82,330],.01,.66)
    bed(start,end,[4300,6800],.0026,.8)
for start,end in [(4.53,13.8),(14.12,25.1),(32.4,41.48),(46.57,54.54)]: bed(start,end,[86,480],.011)
bed(17,23,[55,172],.022)
bed(22.35,28.89,[240,2400],.006)
bed(34.33,41.94,[1900,7100],.0056)
bed(40.31,47.88,[950,4500],.0045)
for start,end,v in [(22.46,28.6,.05),(29.1,33.6,.013)]:
    for _ in range(round((end-start)*15)):
        t=tarr(.15)
        x=noise(t,[880,6970])*np.exp(-rng.uniform(65,230)*t)
        put(x*rng.uniform(.11,1.)**2*v*fade(t,.0008,.03),rng.uniform(start,end),rng.uniform(-.82,.82),air)
for when,loud in [(6,.016),(11.25,.013),(16.5,.033),(22.5,.04),(28.50,.017),(34.5,.012),(40.5,.011),(47.25,.032),(54,.027)]:
    t=tarr(2.9)
    a=noise(t,[60,410])
    b=noise(t,[360,2100])
    env=np.where(t<1.7,np.exp(3.1*(t-1.7)),np.exp(-4.6*(t-1.7)))
    x=(a+.26*b)*env*fade(t,.26,.34)*loud
    put(x[:,None]*np.column_stack((.5+.8*t/2.9,1.3-.8*t/2.9)),when-1.7,0,air)
for j in range(18):
    when=16.31+.342*j
    vol=.017+np.sin(j/18*np.pi)*.027
    for off,m in [(0.,.87),(.079,.55),(.116,.46),(.21,.96)]:
        t=tarr(.15)
        fr=rng.uniform(90,143)
        x=(noise(t,[143,630])+.23*noise(t,[1100,2480])+.84*np.sin(6.283*(fr*t+1.9*(1-np.exp(-t*33)))))
        x*=fade(t,.0018,.08)*np.exp(-t*36)
        put(x*vol*m,when+off+rng.normal(0,.008),rng.uniform(-.54,.57),air)
for when in [29.61,31.42,32.07]:
    t=tarr(.46)
    put(noise(t,[940,3830])*fade(t,.12,.29)*.006,when,.12,air)
for when,fr in [(40.93,1980),(41.14,2640),(44.67,2420),(45.17,1820),(45.35,2580)]:
    t=tarr(.22)
    sw=np.sin(6.283*fr*(t+.017*np.sin(t*21)))
    put(sw*fade(t,.088,.119)*.006,when,-.59,air)
# Slightly extend poetic pauses. Direct narration is always centred.
starts=[1.06,6.98,12.27,17.52,23.67,29.75,35.63,41.79,48.56]
gaps=[(1.61,.04),(1.22,.16),(1.13,.19),(1.87,.15),(1.26,.21),(1.4,.24),(1.19,.28),(1.82,.34),(1.36,.58)]
duck=np.ones(N,dtype=np.float32)
for i,when in enumerate(starts):
    _,v=wavfile.read('Yunjian%d.wav'%i)
    v=v.astype('f')/32768
    q,extra=gaps[i]
    v=np.concatenate((v[:n(q)],np.zeros(n(extra),'f'),v[n(q):]))
    v=signal.resample_poly(v,100,96)
    v=filt(v,65,'high')
    v+=.11*filt(v,[180,320],'band')+.13*filt(v,[2700,5100],'band')
    v=filt(v,10200)
    loud=np.sqrt(np.mean(v**2))
    v=np.tanh(v*(.153/loud))
    end=np.where(abs(v)>.014)[0][-1]
    t0=when-.245
    print(i,round(t0+end/sr,2),round(rms(v),3),round(peak(v),3))
    put(v,t0,0,voice)
    at=n(when-.55)
    env=fade(tarr(end/sr+1.06),.53,.73)
    duck[at:at+len(env)]-=env*.38
def smoothmaster(x):
    # Gentle linked peak reduction to keep the struck notes and voice clean.
    peak_env=np.max(np.abs(x.reshape(-1,240,2)),axis=(1,2))
    cap=ndimage.maximum_filter1d(peak_env,9)
    gain=np.minimum(1.,.78/(cap+.00001))
    gain=ndimage.gaussian_filter1d(gain,3)
    x*=np.interp(np.arange(len(x)),np.arange(len(gain))*240,gain)[:,None]
    return np.tanh(x/.99)*.99
voice=reverb(voice,1.82,6100,.050,.168)
music=reverb(music,3.02,5500,.028,.31)
music*=duck[:,None]*.76
room=music+air*.87
master=smoothmaster(filt(room+voice,32,'high'))
master*=fade(tarr(60.),.21,1.95)[:,None]
wavfileout('master.wav',master)
print('levels',rms(voice),rms(music),rms(air),rms(master),peak(master))
