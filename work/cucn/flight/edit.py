"""Assemble the real-time 3D renders from the campus root. Python 3.10+ and FFmpeg with libass."""
import json, subprocess as sp, sys, shutil, os
from pathlib import Path
base=Path('temp/flight')
out=Path('film')
out.mkdir(exist_ok=True)
shots=json.loads(Path('flight/shots.json').read_text('utf8'))
parts=[[0,28,1,2,3,19,6,25,20,23,22,4,5],[7,24,8,32,29,33,27,9],[10,11,26],[12,34,31,30,13,14],[15,21,16,17],[18]]
# Map render indices to the original preset IDs in campus.js.
places=[0,3,1,4,8,6,5,15,31,17,22,18,30,26,7,12,2,7,0,9,10,11,13,14,16,17,19,20,21,23,24,25,27,28,29]
assert sorted(sum(parts,[]))==list(range(len(shots))) and set(places)==set(range(32))
titles=['晴空正午','落日时分','暮雨','夜色','初雪','雪后天晴']
names={0:'方山主校区',5:'学生活动中心',8:'图书馆 · 红砖长阶',9:'A4 湖 · 日落',13:'校门过街',14:'校园夜色',15:'北区',16:'图书馆',18:'方山主校区',24:'林间长椅',25:'A4 湖畔',26:'公交站',27:'城市远景',31:'斑马线'}
timeline=[]
starts=[]
end=0
for n,part in enumerate(parts):
    if n:end-=1
    starts.append(end)
    for i in part:
        timeline.append((end,i,n,names.get(i,shots[i][0])))
        end+=shots[i][1]
def stamp(t):
    return '%d:%02d:%05.2f'%(t//3600,t//60%60,t%60)
def labels():
    ass=r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,STZhongsong,64,&H00F5FAFF,&H00FFFFFF,&H90312415,&H50201812,0,0,0,0,100,100,6,0,1,1.2,2,1,0,0,0,1
Style: Sub,Microsoft YaHei,32,&H00C1E9FF,&H00FFFFFF,&H9B241909,&H60140F09,0,0,0,0,100,100,5,0,1,1,1,1,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    def line(t,d,text,style='Main',layer=1):
        nonlocal ass
        ass+=f'Dialogue: {layer},{stamp(t)},{stamp(t+d)},{style},,0,0,0,,{text}\n'
    for j,(t,i,n,name) in enumerate(timeline):
        if i in [0,18]:
            t+=1.25 if not i else 4
            main,sub=('云游南传','南京传媒学院  ·  方山主校区     /     三维航拍') if not i else ('雪后初晴','南京传媒学院     /     三维校园漫游')
            line(t,6.5,r'{\an5\pos(960,503)\fad(920,1050)\fs124\fsp23\blur1.1\t(0,6500,\fsp34)}'+main)
            line(t+.42,6.08,r'{\an5\pos(960,631)\fad(900,1050)\fs34\fsp6\blur0.6}'+sub,'Sub')
        else:
            t+=1.32 if t in starts else .65
            legend='夜雨' if n==3 and shots[i][2]==1 else titles[n]
            if i in [29,32,33,12,34]:legend+='   /   虚构街区'
            line(t,4.35,r'{\an7\pos(107,827)\fad(520,750)\blur1\bord0\shad0\1c&H9CDCFF&\p1}m 0 0 l 4 0 4 115 0 115{\p0}',layer=0)
            line(t,4.35,r'{\move(126,870,140,870,0,780)\fad(520,750)\blur0.55}'+legend,'Sub')
            line(t+.12,4.23,r'{\move(126,955,140,955,0,780)\fad(540,750)\blur0.65}'+name)
    (base/'labels.ass').write_text(ass,encoding='utf-8-sig')
    meta=';FFMETADATA1\ntitle=云游南传 · 方山上空\ncomment=南京传媒学院方山主校区三维模型虚拟航拍，周边部分街区为创作场景。\n'
    for k,(t,i,n,name) in enumerate(timeline):
        stop=timeline[k+1][0] if k+1<len(timeline) else end
        meta+=f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={t*1000}\nEND={stop*1000}\ntitle={name} · {titles[n]}\n'
    (base/'chapters.txt').write_text(meta,encoding='utf-8')
    (out/'CUCN-Flight.txt').write_text('云游南传 · 方山上空    |    三维校园虚拟航拍\n\n'+'\n'.join(f'{t//60:02d}:{t%60:02d}    {name}    ·    {titles[n]}' for t,i,n,name in timeline)+'\n\n花园北街、公园南街、艺文街和南苑街等周边街景为艺术创作。\n',encoding='utf-8-sig')
def picture():
    labels()
    cmd=['ffmpeg','-v','error','-xerror','-y','-filter_complex_threads','5']
    graph=[]
    for n,part in enumerate(parts):
        group=base/f'part{n}.264'
        with group.open('wb') as f:
            for i in part:
                with (base/f'shot{i}.h264').open('rb') as clip:shutil.copyfileobj(clip,f)
        cmd+=['-threads','3','-r','30','-f','h264','-i',str(group)]
        grade=['1.058:0.001:1.10','1.045:-0.004:1.12','1.055:0.025:1.125','1.044:0.017:1.09','1.051:0.001:1.04','1.062:0.002:1.09'][n]
        graph.append(f'[{n}:v]settb=1/30,setpts=N,eq={grade},format=yuv444p[v{n}]')
    prev='v0'
    for n in range(1,len(parts)):
        graph.append(f'[{prev}][v{n}]xfade=transition=fade:duration=1:offset={starts[n]}[m{n}]')
        prev=f'm{n}'
    graph.append(f'[{prev}]scale=in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,ass=temp/flight/labels.ass,fade=t=in:d=1.35,fade=t=out:st={end-2}:d=2,split[full][small]')
    graph.append('[small]scale=1280:720:flags=lanczos[phone]')
    cmd+=['-filter_complex',';'.join(graph),'-progress',str(base/'encode.log')]
    for size,v,br,mx in [('HD','full','8600k','16000k'),('Phone','phone','2100k','3800k')]:
        cmd+=['-map',f'[{v}]','-an','-r','30','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-b:v',br,'-maxrate',mx,'-bufsize',mx,'-spatial-aq','1','-aq-strength','7','-g','60','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(base/(size+'.mp4'))]
    sp.run(cmd,check=True)
def mux():
    for size in ['HD','Phone']:
        sp.run(['ffmpeg','-v','error','-y','-i',str(base/(size+'.mp4')),'-i',str(base/'ambience.wav'),'-i',str(base/'chapters.txt'),'-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters','2','-c:v','copy','-c:a','aac','-b:a','160k' if size=='HD' else '112k','-movflags','+faststart',str(out/('CUCN-Flight-'+size+'.mp4'))],check=True)
if __name__=='__main__':
    print('cuts',starts,'duration',end,flush=True)
    if 'mux' in sys.argv:mux()
    else:picture()
