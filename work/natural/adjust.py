from pathlib import Path
p=Path('portraitmesh.py')
s=p.read_text().replace('from eyes3 import *','from eyes3 import *\nfrom groom import groom,groom_pose').replace('        self.pose([0]*4,[0]*4)','        self.attachments=[]\n        self.pose([0]*4,[0]*4)\n        groom(self)').replace('        return self.buffer','        groom_pose(self)\n        return self.buffer')
p.write_text(s)
p=Path('eyes3.py')
s=p.read_text().replace('sign*math.atan(.032/max(self.distance,.5))','sign*(math.atan(.032/max(self.distance,.5))-.086)').replace('1.63477','1.63453')
p.write_text(s)
p=Path('material.glsl')
s=p.read_text().replace('    if(k==50){','''    if(k==53){
        float a=pow(1.-abs(dot(n,normalize(sun+V))),5.);
        color=c*c*(.85*alight+dlight*(.105+.23*sh)*(.35+.58*abs(dot(n,sun))));
        color+=vec3(.035,.028,.021)*sh*a*(.61+.39*uv.y);
    }
    if(k==50){''').replace('    if(k==48||k==47||(k==33&&local.y<1.33)){','''    if(k==48||k==47||(k==33&&local.y<1.33)){
        if(tag.w>1.5){
            color*=.91+.21*smoothstep(.9,.93,uv.y);
            color+=vec3(.128,.103,.092)*pow(h,26.)+.025;
        }else if(tag.w>.5){
            float crease=exp(-abs(uv.y-.36)*78.)+exp(-abs(uv.y-.65)*78.);
            color*=1.-.175*crease;
            color*=.91+.09*smoothstep(.0,.21,uv.y);
        }''')
p.write_text(s)
