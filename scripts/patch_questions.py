from pathlib import Path
import sys
path=Path(sys.argv[1]); s=path.read_text(encoding="utf-8")
changes=[
("""  else{const W=f.match(/[\\p{L}-]{4,}/gu)||[f];a=W.slice(1).filter(cap).sort((p,r)=>r.length-p.length)[0]||W[W.length-1];q='Вставьте пропущенное слово: '+f.replace(a,'____')}""","""  else{q=null;a=null}"""),
(""" const pool=[...new Map(list.filter(x=>!x.years).map(x=>[low(x.a),x])).values()],words=a=>a.split(/\\s+/).length;
 list.forEach((x,i)=>{if(x.years){x.w=x.years.slice(0,3);return}""",""" const pool=[...new Map(list.filter(x=>x.a&&!x.years).map(x=>[low(x.a),x])).values()],words=a=>a.split(/\\s+/).length;
 list.forEach((x,i)=>{if(!x.q||!x.a){x.w=[];return}if(x.years){x.w=x.years.slice(0,3);return}"""),
("""  x.w=[0,1,2].map(n=>best.splice((i*7+n*5)%best.length,1)[0][1])});""","""  if(best.length<3){x.q=null;x.a=null;x.w=[];return}
  x.w=[0,1,2].map(n=>best.splice((i*7+n*5)%best.length,1)[0][1])});"""),
(""" hb3Make().forEach(x=>{const ti=histBase3Start+(['3.1','3.2','3.3','3.4'].indexOf(x.base)),o=mkQ('hist',{q:'Верно ли утверждение из базы '+x.base+': '+x.fact+'?',a:'Верно',w:['Неверно'],t:ti,e:[]});SUBJ.hist.qs.push(o);if(x.q&&x.a&&x.w&&x.w.length===3)SUBJ.hist.qs.push({...mkQ('hist',{q:x.q,a:x.a,w:x.w,t:ti,e:[]}),id:o.id})});""",""" hb3Make().forEach(x=>{const ti=histBase3Start+(['3.1','3.2','3.3','3.4'].indexOf(x.base)),o=mkQ('hist',{q:'Верно ли утверждение из базы '+x.base+': '+x.fact+'?',a:'Верно',w:['Неверно'],tw:0,t:ti,e:[]});SUBJ.hist.qs.push(o);if(x.q&&x.a&&x.w&&x.w.length===3)SUBJ.hist.qs.push({...mkQ('hist',{q:x.q,a:x.a,w:x.w,t:ti,e:[]}),id:o.id})});"""),
(""" const isTF=q=>!q.tw&&norm(q.a)=='верно'&&!!q.w&&q.w.length==1&&norm(q.w[0])=='неверно';""",""" const isTF=q=>norm(q.a)=='верно'&&!!q.w&&q.w.length==1&&norm(q.w[0])=='неверно';""")
]
for a,b in changes:
 if s.count(a)!=1: raise SystemExit("Source mismatch; stopped without partial patch.")
 s=s.replace(a,b,1)
path.write_text(s,encoding="utf-8")
