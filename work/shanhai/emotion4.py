from pathlib import Path
import shutil
def read(n):return Path(n).read_text(encoding='utf-8-sig')
old=read('play4.txt')
lines={}
for line in old.splitlines():
 if line:
  t,k,words=line.split(' ',2);lines[t]=(k,words)
new="""0.8 童 爸爸……雨落在手上，会疼吗？
4.5 父 嘘，你听。先是这么三下。
9.4 父 然后啊，整座山都会响起来。
13.3 旁 林远从没见过雨。
16.4 旁 地球上，已经整整八十年没下雨了。
21.4 台 地表水源耗尽！最后一批居民，请立即登船！
26.3 旁 就在最后一艘方舟要启航时，林远掉了头。
31.4 台 七号接驳艇！林远，你要去哪儿？！
40 台 山里早就没人了！你要还什么呀？
44 林 一块玉。我答应过我爸。
48.5 父 小远……把玉，送回山里的观测站。
53 父 记着，敲三下。有人……在等我交班。
58 台 林远！离方舟启航只剩六分钟了！
62 台 赶不上，你就得一个人留在地球上了！
65.7 旁 林远以为，送完玉就能走。
69.4 林 爸……
71.3 林 这就是你上了三十年夜班的地方？
76.2 林 有人吗？我是林川的儿子！
82.5 林 等等……里面也敲了三下！
86.4 林 这山里，怎么还开着桃花？
91.2 石 小远？都长这么大啦……
98.8 石 我是守门的石灵。看看我的手。
103.4 林 林川？你手上怎么刻着我爸的名字？
108.6 石 你爸，是最后一任守山人。
112.5 旁 三十年前，父亲接过这块玉，就再没离开过这座山。
123.6 石 把玉贴上来。让你看看，他守的是什么。
131 林 水声？哪来这么多水？！
135.6 林 一条龙？！你一直住在这儿？
140 龙 我是青龙。你爸呀，管我叫老周。
145.3 林 老周，你鳞片底下怎么会有水声？
150.2 龙 八十年前，雨停了。江河，都干了。
155.8 龙 第一代守山人，把最后一条河藏进了我的鳞片。
162.1 旁 父亲守了三十年，就为了让儿子，亲眼见一次雨。
173.6 龙 不行！地面太烫，水一落地就蒸干了！
178.2 龙 得把河送上高空，让水聚成雨云。
183.4 林 谁能把一整条河送上天？
186.6 龙 只有凤凰。
189 林 她怎么了？
190.9 龙 火种快灭了！得用电，才能救她。
195.1 旁 用返航电池救她，林远就回不了方舟了。"""
for key in ['17.2','87','26.6','66.5','113.1','162.4','187','191.5','194.4']:del lines[key]
lines['112.5']=('旁','三十年前，接过这块玉的那天，父亲就成了守山人。')
rates={}
for line in new.splitlines():
 t,k,words=line.split(' ',2);lines[t]=k,words
 if k=='旁':rates[t]=('Xiaoxiao','-9%','-10Hz')
 if k=='台':rates[t]=('Xiaoxiao','+5%' if t!='21.4' else '-2%','+6Hz')
 if k=='父':rates[t]=('Yunjian','-16%' if float(t)>45 else '-10%','-12Hz' if float(t)>45 else '-6Hz')
 if k=='林':rates[t]=('Yunyang',{'69.4':'-19%','71.3':'-12%','44':'-12%','76.2':'+1%','131':'+4%'}.get(t,'-6%'),'+5Hz' if t in ['131','135.6','76.2','189'] else '-6Hz')
 if k=='龙':rates[t]=('Yunxi','-2%' if float(t)>=170 else '-12%','-22Hz')
 if k=='石':rates[t]=('Yunjian','-14%','-27Hz')
 if k=='童':rates[t]=('Xiaoyi','-11%','+9Hz')
lines['112.5']=('旁','这块玉是守山人的信物。接了玉，就得接班。')
Path('play4e.txt').write_text(''.join(f'{t} {lines[t][0]} {lines[t][1]}\n' for t in sorted(lines,key=float)),encoding='utf-8')
dest=Path('voice4e');dest.mkdir(exist_ok=True)
for t in lines:
 if t not in rates:shutil.copyfile(f'voice4/{t}.mp3',dest/(t+'.mp3'))
code=read('voice4.py').replace('play4.txt','play4e.txt').replace('"voice4"','"voice4e"')
code=code[:code.index(' voice,rate,pitch=')]+' voice,rate,pitch=rates[t]\n'+code[code.index(' for z in range(6)'):]
exec(code)



