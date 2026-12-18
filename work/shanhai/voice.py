import asyncio,edge_tts,subprocess,os
lines=[
(1,'最后一班方舟，即将离开地球。','Yunjian'),
(6.4,'撤离那天，我绕了四十七公里。','Yunyang'),
(11.4,'只为把爸留下的玉佩，送回山里。','Yunyang'),
(17,'石门背后，竟然还开着桃花。','Yunyang'),
(22,'一万年了。','Yunjian'),
(25,'你父亲，没能回来吗？','Yunjian'),
(29,'他让我替他，守住这座山。','Yunyang'),
(35,'林远，你只剩一次返航的电量。','Xiaoxiao'),
(40,'爸，我到家了。','Yunyang'),
(45.4,'我把最后一块电池，留给了它。','Yunyang'),
(52.3,'那天，地球下了八十年来的第一场雨。','Yunyang'),
(57.8,'全舰，返航。','Yunjian')]
async def go(i,line,v):
 for k in range(3):
  try:
   p=f'{i}.mp3'
   if i:await edge_tts.Communicate(line,'zh-CN-'+v+'Neural',rate='-24%' if i==8 else '-12%',pitch='-17Hz' if i in (4,5) else '-5Hz',proxy='http://127.0.0.1:7890' if k else None).save(p)
   subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ar','48000','-ac','1',f'{i}.wav'],check=True)
   print(i,os.path.getsize(f'{i}.wav')/96000,flush=True)
   return
  except Exception as e:print(str(e)[:80])
async def main():
 for j in range(0,len(lines),3):await asyncio.gather(*(go(i,*lines[i][1:]) for i in range(j,j+3)))
if __name__=='__main__':asyncio.run(main())
