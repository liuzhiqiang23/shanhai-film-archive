from pathlib import Path
import subprocess as sp,numpy as np, json, wave
p=Path('../../outputs')
video=p/'Shanhai-V5-Story.mp4'
mobile=p/'Shanhai-V5-Phone.mp4'
assert 'frame= 4800' in Path('mp5story.log').read_text('utf-8',errors='replace')
sp.run('ffmpeg -y -v error -xerror -i'.split()+[str(video)]+ '-vf scale=1280:544:flags=lanczos,pad=1280:720:0:88:black,setsar=1 -c:v h264_nvenc -preset p5 -b:v 4400k -maxrate 6900k -bufsize 8800k -c:a copy -movflags +faststart'.split()+[str(mobile)],check=True)
for v in [video,mobile]:
 q=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,nb_frames,width,height,duration,sample_rate,channels,r_frame_rate:format=duration,size','-of','json',str(v)]))
 print(v.name,q,flush=True)
 a,b=q['streams'];assert a['nb_frames']=='4800' and a['r_frame_rate']=='24/1' and b['channels']==2 and abs(float(b['duration'])-200)<.03 and float(q['format']['duration'])==200
 sp.run(['ffmpeg','-v','error','-xerror','-i',str(v),'-f','null','-'],check=True)
 print('decode OK',flush=True)
with wave.open(str(video.with_suffix('.wav'))) as w:
 assert w.getnframes()==9600000 and w.getframerate()==48000
 x=np.frombuffer(w.readframes(9600000),'<i2').astype('f')/32768
 print('RMS db',20*np.log10(np.std(x)),'Peak',np.max(abs(x)))
srt=video.with_suffix('.srt').read_text(encoding='utf-8-sig')
cues=Path('cue5.txt').read_text(encoding='utf-8').splitlines()
for line in cues:
 a,b,roletext=line.split(' ',2);name,text=roletext.split('|')
 assert '【'+name+'】'+text in srt
 assert text in Path('story5.ass').read_text('utf-8-sig')
 assert np.std(x[int(float(a)*96000):int(float(b)*96000)])>.01
print('subtitle and audio check',len(cues),srt.count('【旁白】'))
