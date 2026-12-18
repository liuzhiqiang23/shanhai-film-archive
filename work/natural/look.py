from motion import *
def gaze_at(t,role,root,bones,expr,boat):
    def ease(x):return .5+.5*math.tanh(x*18)
    def beat(x,w):return exp(-(x/w)**2)
    # Aim both eyes in the same reference frame. Support slight fixation shifts.
    point=A([.077,1.63,0.,1.])
    world=root@bones[2]
    pos=(world@point)[:3]
    if role=='child':
        target=pos+A([1.59, .51+.105*ease(t-74.09),1.39-.113*ease(t-73.5)])
        follow=.18
    elif role=='elder':
        target=A([.756,1.575-.083*beat(t-77,.6),.4])
        follow=.39
    elif role=='hero':
        target=A([-.762,1.54,.064])
        follow=.69
    else:
        # Follow the drifting blossom on the river, then settle upriver.
        x=t-(105.89 if t>100 else 12.6)
        theta=.21+.45*ease(x-1.01)-.25*ease(x-3.54)
        target=pos+A([3.9*cos(theta),-.61-.88*beat(x-.79,.56)+.836*ease(x-1.74),3.9*sin(theta)])
        follow=.18
    def angles(m):
        q=m[:3,:3].T@(target-(m@point)[:3])
        return math.atan2(-q[2],q[0]), math.atan2(q[1],math.hypot(q[0],q[2]))
    dx,dy=angles(world)
    turn=np.clip(-dx*follow,-.459,.459)
    bones=bones.copy()
    bones[2]=bones[2]@matrix(ry(turn)@rz(-dy*.31),neck,neck)
    dx,dy=angles(root@bones[2])
    # A downcast glance on "迷路", followed by a return before the answer.
    if role=='hero':
        dy-=.227*(ease(t-76.43)-ease(t-77.29))
        dx+=.08*(ease(t-76.48)-ease(t-77.23))
    if role=='elder':
        dy-=.096*(ease(t-78.76)-ease(t-79.37))
    dx+=.006*sin(t*17.2)+.012*(ease(t-79.37)-ease(t-80.29))
    return bones,(float(np.clip(dx,-.32,.32)),float(np.clip(dy,-.257,.257)),expr[2],expr[3]),float(np.linalg.norm(target-pos))
