from pathlib import Path
import subprocess as sp,sys
def run(*args):
    sp.run(['ffmpeg','-hide_banner','-nostats','-loglevel','error','-y',*args],check=True)
def info(name):
    sp.run(['ffprobe','-v','error','-show_entries','format=duration,size:stream=width,height,nb_frames,start_time,duration,codec_name,pix_fmt,r_frame_rate,sample_rate','-of','compact',name],check=True)
if 'clip' in sys.argv:
    ranges=[(12.8,17.5),(60.3,65.48),(70.93,81.21)]
    graph=''
    for j,(a,b) in enumerate(ranges):
        graph+=f'[0:v]trim=start={a}:end={b},setpts=PTS-STARTPTS[v{j}];[1:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,afade=in:d=0.08,afade=out:st={b-a-.11}:d=0.11[a{j}];'
    graph+='[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]'
    run('-i','film1080.mp4','-i','soundplus.wav','-filter_complex',graph,'-map','[v]','-map','[a]','-c:v','libx264','-threads','7','-crf','16','-preset','fast','-c:a','aac','-b:a','192k','-movflags','+faststart','preview.mp4')
    info('preview.mp4')
else:
    Path('list.txt').write_text("file 'film1080.mp4'\nduration 120.000000\nfile 'tail.mp4'\n")
    run('-f','concat','-safe','0','-i','list.txt','-i','soundplus.wav','-i','end.wav','-filter_complex','[1:a][2:a]concat=n=2:v=0:a=1[m]','-map','0:v','-map','[m]','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-metadata','title=溪山有路 · 富春桃源','-metadata:s:a:0','language=zho','-movflags','+faststart','HD.mp4')
    info('HD.mp4')
    run('-i','HD.mp4','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','19','-preset','fast','-threads','10','-maxrate','5500k','-bufsize','11M','-g','60','-c:a','aac','-b:a','160k','-movflags','+faststart','wx.mp4')
    info('wx.mp4')
