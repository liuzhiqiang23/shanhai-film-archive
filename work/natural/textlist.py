# Each entry describes a pause in the reading, in film time.
words=[
(0,6.9,'溪山有路'),
(7.1,13.45,'缘溪行，忘路之远近。'),
(17.6,21.65,'忽逢桃花林，'),
(21.65,25.05,'夹岸数百步。'),
(25.05,30.4,'芳草鲜美，落英缤纷。'),
(30.65,35.8,'山有小口，仿佛若有光。'),
(36.1,40.35,'初极狭，才通人。'),
(40.55,43.95,'复行数十步，'),
(44.3,47.8,'豁然开朗。'),
(48.05,53.45,'土地平旷，屋舍俨然。'),
(53.8,60.0,'相命肆农耕，日入从所憩。'),
(60.4,66.2,'桑竹垂余荫，菽稷随时艺。'),
(66.3,70.75,'阡陌交通，鸡犬相闻。'),
(71.1,75.3,'童孺纵行歌，'),
(76.0,80.55,'斑白欢游诣。'),
(81.2,84.92,'草荣识节和，'),
(86.7,90.7,'木衰知风厉。'),
(92.6,99.15,'虽无纪历志，四时自成岁。'),
(100.1,105.4,'遂迷，不复得路。'),
(106.7,111.25,'愿言蹑清风，'),
(112,118.8,'高举寻吾契。')]
if __name__=='__main__':
    import asyncio,edge_tts,sys,os,subprocess
    async def read(i):
        path=f'talk{i}.mp3'
        if os.path.exists(path) and os.path.getsize(path)>2000: return
        text=words[i][2]
        if i in (2,3,7,8,13,14,15,16,19,20):text=text[:-1]+'。'
        for j in range(3):
            try:
                task=edge_tts.Communicate(text,'zh-CN-YunxiNeural',rate='-24%' if i not in (12,5,4,9) else '-19%',pitch='-10Hz',proxy='http://127.0.0.1:7890')
                await task.save(path)
                break
            except Exception as e:print(i,str(e)[:120])
        subprocess.run(['ffmpeg','-v','error','-y','-i',path,'-ac','1','-ar','48000',f'talk{i}.wav'],check=True)
        print(i,text,os.path.getsize(f'talk{i}.wav')/96000,flush=True)
    async def go():
        for i in range(1,len(words),2):
            await asyncio.gather(read(i),read(i+1))
    asyncio.run(go())
