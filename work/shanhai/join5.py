from pathlib import Path
import json,subprocess as sp,sys
dest=Path('../../outputs/Shanhai-V5-Story')
shots={int(f.stem):f for d in ['parts4','retake4','parts5'] for f in Path(d).glob('[0-9][0-9][0-9].mp4')}
shots[162]=Path('short162.mp4')
shots.pop(197)
cuts=sorted(shots);assert len(cuts)==48
concat=['ffconcat version 1.0']
for k,b in zip(cuts,cuts[1:]+[200]):
 f=shots[k]
 v=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))['streams'][0]
 assert (v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))==(1920,816,'24/1',(b-k)*24),(k,v['nb_frames'])
 concat.append(f"file '{f.as_posix()}'")
Path('story5.ffconcat').write_text('\n'.join(concat)+'\n','ascii')
ass=[r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 816
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Line,Microsoft YaHei,58,&H00F8FCFF,&H000000FF,&H300C0A09,&H70090404,-1,0,0,0,100,100,1,0,1,2.6,1.8,2,28,28,46,1
Style: Info,Microsoft YaHei,40,&H00E6F5FF,&H000000FF,&H51100A06,&H69090404,0,0,0,0,100,100,2,0,1,1.4,1.5,7,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""]
def tc(t):
 a=round(t*100);return f'0:{a//6000:02}:{a//100%60:02}.{a%100:02}'
def event(a,b,msg,style='Info',layer=1):
 ass.append(f'Dialogue: {layer},{tc(a)},{tc(b)},{style},,0,0,0,,{msg}')
cc=Path('cue5.txt').read_text('utf-8-sig').splitlines()
assert len(cc)==45,len(cc)
last=0
for l in cc:
 a,b,r=l.split(' ',2);n,words=r.split('|');a=float(a);b=float(b)
 assert a>=last and b>a;last=b
 color='A8D7FF' if n in ['旁白','爸爸','小林远'] else 'FDE8A6'
 event(a,b,fr'{{\fad(65,60)\fs40\c&H{color}&}}{n}   {{\fs58\c&HF7FAFF&}}{words}','Line',3)
def info(a,b,s,x=102,y=68):
 event(a,b,fr'{{\pos({x},{y})\fad(360,320)\blur0.55\b1\fs41}}{s}')
info(.52,4.03,'二十年前')
info(13,16.92,'2186 年 6 月 17 日    /    地球撤离日')
info(31,34.97,'07   /   接驳艇')
info(48,52.76,'父亲临终前')
info(58.1,61.97,'07   /   返航电池',1256,340)
info(62,65,'栖霞山观测站')
info(103.55,107.88,r'{\fs31\c&HFAE49C&}守 山 人  \N{\fs77\fnKaiTi\c&HDCEDFE&}林 川',1420,296)
info(165,168,'父亲值夜时')
info(196,197.99,r'{\fs33\c&HACE6FF&}07   /   接驳艇\N{\fs53}返航电池',164,324)
event(17,21,r'{\an5\pos(960,380)\fnKaiTi\fs152\fsp31\c&HC5E5FA&\bord0.6\shad3\blur1\fad(500,430)}山海遗梦')
event(17.4,21,r'{\an5\pos(950,507)\fs45\fsp16\c&HD1E7FF&\fad(450,440)}最后的守山人')
event(17,21,r'{\pos(0,0)\an7\bord0\shad0\p1\1c&H0E0C06&\1a&H74&\fad(410,400)}m 0 0 l 1920 0 1920 816 0 816',layer=0)
for a,b in [(58,69),(75,79),(118,123),(194,198)]:
 for t in range(a,b):
  n=418-t
  event(t,t+1,fr'{{\an9\pos(1816,60)\b1\fs34\c&HAEDAFF&}}方舟启航    {{\fnConsolas\fs49}}{n//60:02}:{n%60:02}')
for t in [13,48,58,165,168]:
 event(t-.28,t+.29,r'{\pos(0,0)\an7\bord0\shad0\p1\1c&H0B0907&\fad(277,287)}m 0 0 l 1920 0 1920 816 0 816',layer=0)
Path('story5.ass').write_text('\n'.join(ass)+'\n',encoding='utf-8-sig')
print(len(cuts),len(cc),flush=True)
cmd='ffmpeg -hide_banner -y -nostats -f concat -safe 0 -i story5.ffconcat -i'.split()+[str(dest)+'.wav']+'-vf ass=story5.ass,fade=t=in:st=0:d=0.54,fade=t=out:st=199.18:d=0.79,format=yuv420p -c:v h264_nvenc -preset p5 -cq 16 -b:v 13M -maxrate 26M -bufsize 38M -c:a aac -b:a 224k -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart'.split()+[str(dest)+'.mp4']
with open('mp5story.log','wb') as log:sp.run(cmd,check=True,stderr=log)

