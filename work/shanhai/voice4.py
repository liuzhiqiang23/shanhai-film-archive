from pathlib import Path
import sys,asyncio,edge_tts,subprocess
dest=Path("voice4");dest.mkdir(exist_ok=True)
def lines():
 for l in Path("play4.txt").read_text(encoding='utf-8-sig').splitlines():
  if not l.strip():continue
  t,a,words=l.strip().split(' ',2)
  yield t,a,words
async def speak(t,a,words):
 file=dest/(t+'.mp3')
 if file.exists() and file.stat().st_size>1800:return
 voice,rate,pitch={'林':('Yunyang','-7%','-5Hz'),'台':('Xiaoxiao','-7%','+1Hz'),'石':('Yunjian','-11%','-24Hz'),'龙':('Yunxi','-10%','-24Hz'),'父':('Yunjian','-9%','-6Hz'),'童':('Xiaoyi','-10%','+4Hz')}[a]
 for z in range(6):
  try:
   async with asyncio.timeout(14):
    await edge_tts.Communicate(words,'zh-CN-'+voice+'Neural',rate=rate,pitch=pitch,proxy='http://127.0.0.1:7890' if z%2 else None).save(str(file))
   print('OK',t,flush=True);return
  except Exception as e:print(t,z,type(e).__name__,flush=True);await asyncio.sleep(1+z)
async def main():
 ll=list(lines())
 for i in range(0,len(ll),3):await asyncio.gather(*(speak(*x) for x in ll[i:i+3]))
if __name__=='__main__':asyncio.run(main())

