from pathlib import Path
p=Path('../../outputs')
base=(p/'Shanhai-V4-Story-credits.md').read_text('utf-8-sig')
intro=base[:base.index('## 声音与剪辑')].replace('第四版','第五版')
c=base[base.index('## 制作说明'):].replace('四段面部近景','五段面部近景，共 504 帧').replace('02′35″ 至 02′42″','02′39″ 至 02′42″').replace('环境音效由程序合成。','环境音效结合 Gemini 生成素材和本地合成。')
c=c[:c.index('- 工作目录')]+"""- 工作目录 work/shanhai。表演在 speak5.py 中调整。河谷渲染见 river5.py，近景与神兽见 render5.py。部分镜头沿用第四版。sound5.py 负责混音，finish5.py 负责合成和检查。

"""+c[c.index('## 来源与署名'):]
notes="""## 第五版的声音与剪辑

48 个镜头，24 帧每秒。两版均长 3 分 20 秒，宽银幕 1920 × 816，手机预览 1280 × 720 含上下黑边。37 条人物对白和通话，7 条旁白。林远接班的两句话在停顿前后分别显示，共 45 条字幕。

- [Gemini 音乐创作对话](https://gemini.google.com/app/c5558828f22db6a6) 中生成了三段音频。以下名称是剪辑时使用的文件名。原始音轨从带封面的文件中无损提取为 M4A。
- Gemini-Mountains 用于父子回忆、山门开启后的探索和青龙现身。Gemini-Flight 在飞船出场时加入低音脉冲。Gemini-Cavern 提供空谷混响、敲击质感和低频氛围。三首都经过选段、淡入淡出和音量调整。贴合动作的敲击、风声、河流及火星等另用本地程序补充。
- Shanhai-V5-Audio 目录里另附 48 kHz 双声道 WAV 分轨。01-Dialogue 是人声，02-Score 是剪好的配乐，03-Foley 是音效和环境声。三条从零秒对齐，导入时请静音原片。若要替换音乐，只启用人声和音效。Shanhai-V5-Story.wav 是整片混音。
- 林远说到父亲时低头，停顿后重新抬眼。玉佩与石灵胸口对齐，龙鳞出现流光，02′35″ 切入新渲染的河谷。结尾从返航电池切回林远，保留选择的悬念。

"""
(p/'Shanhai-V5-Story-credits.md').write_text(intro+notes+c,encoding='utf-8-sig')
