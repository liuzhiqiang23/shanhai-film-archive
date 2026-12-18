exec(open('sound.py',encoding='utf-8').read().split('master=smoothmaster')[0].replace("np.save('speak.npy',lips)",""))
x=(music+air)[n(42.11):n(61.11)]
x=x/peak(x)*.76*fade(tarr(19),.5,1.25)[:,None]
wavfileout('short.wav',x)
