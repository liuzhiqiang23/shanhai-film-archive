import asyncio,edge_tts,json
async def main():
 for proxy in [None,'http://127.0.0.1:7890']:
  try:
   cuts=[]
   async with asyncio.timeout(18):
    with open('river.mp3','wb') as f:
     async for x in edge_tts.Communicate('小友，慢些。你听……这铜钱里，藏着一条河。','zh-CN-YunjianNeural',rate='-22%',pitch='-16Hz',proxy=proxy,boundary='WordBoundary').stream():
      if x['type']=='audio':f.write(x['data'])
      elif x['type']=='WordBoundary':cuts.append((x['text'],x['offset']/1e7,x['duration']/1e7))
   print(cuts);break
  except Exception as e:print(type(e).__name__,str(e)[:70])
asyncio.run(main())
