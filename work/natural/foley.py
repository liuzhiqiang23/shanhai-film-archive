from pathlib import Path
exec(Path('sound.py').read_text('utf8').split('from lines import')[0])
rate,original=wavfile.read('dialog.wav')
assert rate==sr and original.shape==(N,2)
# Close wood resonance and a wake against the port bow.
for start in [7.44,9.86,12.3,24.55,27.18,100.61,103.21,112.31,114.94,117.57]:
    u=tarr(.71)
    rub=np.sin(6.283*(136*u+54*u**2)+.152*np.sin(76*u))
    rub+=.43*np.sin(6.283*(271*u+109*u**2))
    put(fade(u,.088,.492)*(.0066*rub+.0033*noise(u,[540,1260])),start,-.4,air)
    u=tarr(1.14)
    water=.0071*noise(u,[81,308])+.0045*noise(u,[480,1780])
    put(water*fade(u,.201,.913),start+.145,.48,air)
    for k in range(18):
        u=tarr(.117)
        hz=rng.uniform(420,1621)
        put(.006*np.sin(6.283*hz*u*(1.+1.1*u))*np.exp(-33*u)*fade(u,.002,.046),start+rng.uniform(.25,.95),rng.uniform(.1,.74),air)
# Recessed footsteps reflected from the cave walls.
for start in np.r_[np.arange(35.63,40.43,.62),np.arange(40.59,44.35,.62)]:
    u=tarr(.54)
    heel=(noise(u,[90,235])+.29*noise(u,[460,1480]))*np.exp(-16*u)*fade(u,.006,.154)
    for dt,level,pan in [(0,.019,.05),(.063,.011,-.71),(.104,.007,.65),(.183,.004,-.3),(.24,.003,.19)]:
        put(heel*level,start+dt,pan,air)
# Coat hems brushing together, intermittent paper pinwheel.
for i,start in enumerate(np.arange(60.14,65.56,.62)):
    u=tarr(.35)
    cloth=noise(u,[1820,4030])+.62*noise(u,[620,1720])
    put(.0046*fade(u,.09,.26)*cloth,start+.036,.27*(-1)**i,air)
for i,start in enumerate(np.arange(69.88,75.55,.112)):
    u=tarr(.071)
    put(noise(u,[1043,4294])*fade(u,.016,.054)*(.0018+.0014*(i%4==0)),start+.009*np.sin(i),.26,air)
for a,b in [(17.63,24.36),(44.22,47.89),(82.12,89.3),(92.04,97.13)]:
    bed(a,b,[415,1237],.0037,1.8)
    bed(a,b,[3104,7350],.0024,1.8)
mix=original+air
mix*=min(1.,.868/peak(mix))
print('rms and peak',rms(air),rms(mix),peak(mix))
wavfileout('soundplus.wav',mix)
