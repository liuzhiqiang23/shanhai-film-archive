from pathlib import Path
p=Path('hall.js')
s=p.read_text(encoding='utf-8-sig')
i=s.index(' if(!shiny)');j=s.index('R.shadowMap.enabled',i)
s=s[:i]+""" register(mesh(g,m),name)
}
"""+s[j:]
s=s.replace('for(let [name,n,l]',Path('motion.txt').read_text(encoding='utf-8-sig')+'\nfor(let [name,n,l]').replace('on?clay:o.userData.base','on?o.userData.plaster:o.userData.base').replace('dust.rotation.y','animate(Math.max(0,(now-last)/1000));dust.rotation.y')
s=s.replace('0xa95840','0x98503d').replace('0xe3b67c','0xe1b983').replace('0xffdeb1','0xffe9cc').replace('0xffac28','0xe99519')
p.write_text(s,encoding='utf8')
p=Path('template.html')
p.write_text(p.read_text(encoding='utf-8-sig').replace('<aside>','<aside><button id="idle">暂停待机</button>').replace('aside{gap:4px}','aside{gap:4px}').replace('</style>','@media(max-width:650px){aside{grid-template-columns:repeat(2,auto);gap:4px;top:3%}aside button{padding:7px 9px;font-size:11px}} </style>'),encoding='utf8')
