from model import *
from scipy.interpolate import PchipInterpolator
def neckbase(role,skin,trim,cloth,follow):
    # Horizontal neck sections, from collarbone flare to the mastoid region.
    a,y=np.meshgrid(np.linspace(-pi,pi,81),np.linspace(1.396,1.603,53))
    small=.838 if role=='child' else .89 if role=='woman' else 1.
    def cross(v):return PchipInterpolator([1.396,1.431,1.46,1.48,1.501,1.515,1.53,1.548,1.573,1.603],v)(y)
    rx=cross([.084,.071,.061,.054,.049,.044,.049,.054,.057,.04])*small
    rz=cross([.139,.1,.072,.059,.054,.053,.057,.064,.066,.041])*small
    dx=cross([-.014,-.013,-.012,-.009,-.007,-.006,-.004,-.003,.001,.002])
    stern=np.exp(-((abs(a)-(.39+(y-1.45)*10.66))/.216)**2-((y-1.512)/.066)**2)
    larynx=np.exp(-((y-1.484)/.013)**2-(a/.32)**2)
    x=dx+np.cos(a)*(rx+.0034*stern+.0032*larynx)+.006*np.exp(-((y-1.532)/.018)**2-(a/.65)**2)
    z=np.sin(a)*(rz+.0058*stern)
    grid(np.stack([x,y,z],-1),fade(skin,1.015)*A([.96,1.135,1.285]),55,a,y)
    follow(1,2,lambda p: np.clip((p[:,1]-1.454)/.089,0,1)**2*(3-2*np.clip((p[:,1]-1.454)/.089,0,1)))
