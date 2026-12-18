import asyncio,os,edge_tts,subprocess
text=[
 (0,'那天，我在江上打鱼。水面上，漂来一瓣桃花。','Yunyang',-17,-5),
 (14,'爷爷，来客人啦！','Yunxia',-5,3),
 (21,'老人家，我迷路了。','Yunyang',-13,-5),
 (22,'来，回家，吃口热饭。','Yunjian',-13,-22),
 (18,'我记下了每一道水弯。再来时，却找不着路了。','Yunyang',-19,-5)]
async def do(i,line,voice,rate,pitch):
    for k in range(3):
        try:
            path=f'vo{i}.mp3'
            await edge_tts.Communicate(line,'zh-CN-'+voice+'Neural',rate=f'{rate:+d}%',pitch=f'{pitch:+d}Hz',proxy='http://127.0.0.1:7890').save(path)
            subprocess.run(['ffmpeg','-v','error','-y','-i',path,'-ac','1','-ar','48000',f'vo{i}.wav'],check=True)
            print(i,voice,os.path.getsize(f'vo{i}.wav')/96000,flush=True)
            break
        except Exception as ex:print(i,str(ex)[:80])
async def go():
    await do(*text[1])
asyncio.run(go())
