const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const PAGE=location.pathname.split('/').pop();
const mem={get:k=>{try{return localStorage.getItem(k)}catch(e){return null}},set:(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}}};
// Copy buttons on every code block; placeholders (.ph) follow the .fill inputs.
function initCode(){$$('pre').forEach(p=>{p.tabIndex=0;const w=document.createElement('div');w.className='codewrap';p.replaceWith(w);w.append(p);
 const b=document.createElement('button');b.className='copy';b.textContent='Copy';b.onclick=()=>{
  const t=p.textContent,done=()=>{b.textContent='Copied';setTimeout(()=>b.textContent='Copy',1200)};
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(done,()=>{});else{const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove();done()}};w.append(b)});
$$('.fill').forEach(i=>i.addEventListener('input',()=>$$('.ph[data-k="'+i.dataset.k+'"]').forEach(s=>s.textContent=i.value||i.dataset.k)))}
// Practice terminal. o.run(cmd) returns the output text, or undefined for an unknown command.
function term(root,o){root.classList.add('term');
 root.innerHTML='<div class="out"></div><form><span class="pr"></span><input autocomplete="off" spellcheck="false" aria-label="Command"></form><div class="chips"></div>';
 const out=$('.out',root);out.setAttribute('role','log');const inp=$('input',root),pr=$('.pr',root),chips=$('.chips',root);
 const P=()=>pr.textContent=(o.prompt?o.prompt():'$')+' ';
 const say=(t,c)=>{const d=document.createElement('div');if(c)d.className=c;d.textContent=t;out.append(d);out.scrollTop=1e9};
 const go=c=>{c=c.trim();if(!c){P();return}say(P()+c);const r=o.run(c);
  if(r===undefined)say('bash: '+c.split(' ')[0]+': command not found. This practice terminal only knows the commands on the buttons below.','e');else if(r!=='')say(r);P()};
 root.querySelector('form').onsubmit=e=>{e.preventDefault();go(inp.value);inp.value=''};
 (o.chips||[]).forEach(c=>{const b=document.createElement('button');b.type='button';b.textContent=c;b.onclick=()=>go(c);chips.append(b)});
 const r=document.createElement('button');r.type='button';r.className='alt';r.textContent='Reset';r.onclick=()=>{out.innerHTML='';o.reset&&o.reset();P()};chips.append(r);
 P();return{say,go}}
// Saved answers: every .ans element is stored in localStorage under this page's name.
function initAnswers(){const els=$$('.ans');const bar=$('.progressbar i'),pg=$('.progress');
 const n=()=>{const f=els.filter(e=>e.type==='checkbox'?e.checked:e.value.trim()).length;const pc=els.length?Math.round(100*f/els.length):0;if(bar){bar.style.width=pc+'%';bar.parentNode.setAttribute('aria-valuenow',pc)}drawRing(pc);if(pg)pg.textContent=f+' of '+els.length+' boxes filled'};
 els.forEach((e,i)=>{const k='dst:'+PAGE+':'+i,v=mem.get(k);if(v!==null){if(e.type==='checkbox')e.checked=v==='1';else e.value=v}
  e.addEventListener('input',()=>{mem.set(k,e.type==='checkbox'?(e.checked?'1':'0'):e.value);n()})});
 const c=$('#clear');if(c)c.onclick=()=>{if(confirm('Erase every answer on this page? This cannot be undone.')){els.forEach((e,i)=>{if(e.type==='checkbox')e.checked=false;else e.value='';mem.set('dst:'+PAGE+':'+i,e.type==='checkbox'?'0':'')});renderCode();n()}};n()}
// ---- Answer checker. KEYS holds one entry per keyed item: m "t" compares key terms, m "c" asks the student to compare. ----
const norm=s=>s.toLowerCase().replace(/[`"'\u201c\u201d]/g,'').replace(/\s+/g,' ').trim();
const answerOf=li=>$$('.ans',li).filter(e=>e.type!=='checkbox').map(e=>e.value.trim()).filter(Boolean);
function grade(k,vals){const a=norm(vals.join(' '));if(!a)return'blank';if(k.m==='c')return'compare';
 const n=k.t.filter(t=>a.includes(norm(t))).length;return n/k.t.length>=.5?'ok':n?'part':'no'}
const LABEL={ok:'Matches the key',part:'Partly there',no:'Not yet',compare:'Compare with the key',blank:'Blank'};
// Word-level longest common subsequence, so changed words can be marked inside a -/+ pair.
function wdiff(a,b){const A=a.split(/\s+/).filter(Boolean),B=b.split(/\s+/).filter(Boolean),n=A.length,m=B.length,N=A.map(norm),M=B.map(norm);
 const L=Array.from({length:n+1},()=>new Array(m+1).fill(0));
 for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)L[i][j]=N[i]===M[j]?L[i+1][j+1]+1:Math.max(L[i+1][j],L[i][j+1]);
 const da=A.map(()=>true),db=B.map(()=>true);let i=0,j=0;
 while(i<n&&j<m){if(N[i]===M[j]){da[i]=db[j]=false;i++;j++}else if(L[i+1][j]>=L[i][j+1])i++;else j++}
 return{A,B,da,db}}
function el(tag,cls,text){const e=document.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e}
function words(parent,toks,flags){toks.forEach((t,i)=>{const w=el('span',flags[i]?'chg':'',t);parent.append(w,' ')})}
function diffLine(sign,toks,flags){const d=el('div','dl '+(sign==='-'?'del':sign==='+'?'add':'ctx')),g=el('span','sg',sign);g.setAttribute('aria-label',sign==='-'?'key':sign==='+'?'your answer':'');
 const t=el('span','tx');words(t,toks,flags);d.append(g,t);return d}
function review(){
 const rev=$('#review');if(!rev)return;rev.textContent='';rev.hidden=false;
 const rows=$$('li[data-key]').map(li=>{const k=KEYS[li.dataset.key],vals=answerOf(li);return{li,k,vals,st:grade(k,vals)}});
 rows.forEach(r=>{const v=$('.verdict',r.li);v.textContent='';if(r.st!=='blank'){const p=el('span','pill '+(r.st==='ok'?'ok':r.st==='compare'?'idle':'bad'),(r.st==='ok'?'\u2713 ':'')+LABEL[r.st]);v.append(p)}});
 const c=x=>rows.filter(r=>r.st===x).length,differ=c('part')+c('no'),auto=c('ok')+differ;
 const sum=c('ok')+' match, '+differ+' differ, '+c('compare')+' to compare, '+c('blank')+' blank';
 $$('.score').forEach(e=>e.textContent=rows.every(r=>r.st==='blank')?'Nothing to check yet. Fill in a few boxes first.':c('ok')+' of '+auto+' checked answers match. '+(c('compare')?c('compare')+' more to compare yourself.':''));
 const head=el('div','review-head'),h=el('h3','','Review of Your Answers'),x=el('button','alt','Close');x.type='button';x.onclick=()=>{rev.hidden=true};
 head.append(h,el('span','mute',sum),x);rev.append(head);
 if(rows.every(r=>r.st==='blank')){rev.append(el('p','mute','Every box with a key is blank. Answer a few items, then check again. The key is shown only for items you answered.'));rev.focus();return}
 const stat=el('div','stat');rev.append(stat);
 const parts=[...new Set(rows.map(r=>r.k.p))].map(p=>{const rs=rows.filter(r=>r.k.p===p);return{part:p,ok:rs.filter(r=>r.st==='ok').length,differ:rs.filter(r=>r.st==='part'||r.st==='no').length,compare:rs.filter(r=>r.st==='compare').length,blank:rs.filter(r=>r.st==='blank').length}});
 parts.forEach(d=>d.total=d.ok+d.differ+d.compare+d.blank);drawStat(stat,parts);
 const diff=el('div','diff');diff.setAttribute('role','group');diff.setAttribute('aria-label','Differences between the key and your answers');
 diff.append(el('div','dl meta','diff --answers a/key b/yours'),el('div','dl meta','--- a/key'),el('div','dl meta','+++ b/yours'));
 rows.filter(r=>r.st!=='blank').forEach(r=>{
  const hh=el('button','hunk','@@ Part '+r.k.p+', item '+r.k.i+' @@ '+r.k.q+(r.st==='compare'?'  (compare yourself)':''));hh.type='button';
  hh.onclick=()=>{r.li.scrollIntoView({behavior:'smooth',block:'center'});const f=$('.ans',r.li);if(f)f.focus({preventScroll:true})};diff.append(hh);
  const yours=r.vals.join(' ');
  if(r.st==='ok'){diff.append(diffLine(' ',yours.split(/\s+/),[]),el('div','dl ok-note','\u2713 unchanged: your answer matches the key'));return}
  const d=wdiff(r.k.a,yours);diff.append(diffLine('-',d.A,d.da),diffLine('+',d.B,d.db))});
 const blank=c('blank');if(blank)diff.append(el('div','dl meta','\\ '+blank+' keyed item'+(blank>1?'s':'')+' left blank, key not shown'));
 rev.append(diff);rev.focus();rev.scrollIntoView({behavior:'smooth',block:'nearest'})}
// d3 stacked bars, one row per part, like git diff --stat. Redrawn when the box is resized.
function drawStat(box,data){if(!window.d3)return;if(box._ro)box._ro.disconnect();
 const draw=()=>{const w=Math.max(box.clientWidth,220),rh=24,h=data.length*rh+6,lab=64,keys=['ok','differ','compare','blank'];
  const x=d3.scaleLinear().domain([0,d3.max(data,d=>d.total)||1]).range([0,w-lab-8]);
  const svg=d3.select(box).selectAll('svg').data([0]).join('svg').attr('viewBox','0 0 '+w+' '+h).attr('width','100%').attr('height',h).attr('role','img')
   .attr('aria-label','Answers by part: '+data.map(d=>'part '+d.part+': '+d.ok+' match, '+d.differ+' differ').join('; '));
  const g=svg.selectAll('g.row').data(data,d=>d.part).join('g').attr('class','row').attr('transform',(d,i)=>'translate(0,'+i*rh+')');
  g.selectAll('text').data(d=>[d]).join('text').attr('class','lbl').attr('y',16).text(d=>'Part '+d.part);
  g.selectAll('rect').data(d=>{let x0=0;return keys.map(k=>{const r={k,x0,v:d[k]};x0+=d[k];return r})}).join('rect')
   .attr('class',d=>'c-'+d.k).attr('x',d=>lab+x(d.x0)).attr('y',3).attr('height',17).attr('width',d=>Math.max(0,x(d.v)-1))};
 draw();box._ro=new ResizeObserver(draw);box._ro.observe(box)}
// Sidebar ring of boxes filled. Drawn again after d3 has loaded.
let lastPc=0;
function drawRing(pc){lastPc=pc;const b=$('#ring');if(!b||!window.d3)return;const r=44,arc=d3.arc().innerRadius(r-11).outerRadius(r-3).startAngle(0);
 const svg=d3.select(b).selectAll('svg').data([0]).join('svg').attr('viewBox','0 0 88 88').attr('width',88).attr('height',88);
 const g=svg.selectAll('g').data([0]).join('g').attr('transform','translate(44,44)');
 g.selectAll('path.bg').data([0]).join('path').attr('class','bg').attr('d',arc.endAngle(2*Math.PI)());
 g.selectAll('path.fg').data([pc]).join('path').attr('class','fg').attr('d',d=>arc.endAngle(2*Math.PI*d/100)());
 g.selectAll('text').data([pc]).join('text').attr('text-anchor','middle').attr('dy','.35em').text(d=>d+'%')}
function initChecker(){const btns=$$('.check-btn');btns.forEach(b=>b.addEventListener('click',review));
 $$('li[data-key]').forEach(li=>li.addEventListener('input',()=>{$('.verdict',li).textContent=''}))}
// Contents list: mark the section in view.
function spy(){const links=$$('.toc a'),secs=links.map(a=>$(a.getAttribute('href')));if(!('IntersectionObserver' in window))return;
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.removeAttribute('aria-current'));links[secs.indexOf(e.target)].setAttribute('aria-current','true')}}),{rootMargin:'-15% 0px -75% 0px'});
 secs.forEach(s=>s&&io.observe(s))}
function startPage(){[initCode,initCodeBoxes,initAnswers,initChecker,spy].forEach(f=>{try{f()}catch(e){console.error(f.name,e);
  const m=$('main');if(m&&!$('.fail')){const b=el('p','fail','Part of this page did not load ('+f.name+': '+e.message+'). Reload the page. The questions still work.');b.setAttribute('role','alert');m.prepend(b)}}});
 addEventListener('load',()=>drawRing(lastPc))}
// Syntax highlighting for code answers only. One regex per language, groups: comment, string, keyword, number, function or flag.
const LANGS={
 python:{f:'g',com:'#.*',kw:'\\b(?:def|return|import|from|as|if|elif|else|for|while|in|not|and|or|with|raise|assert|class|try|except|lambda|pass|None|True|False)\\b',fn:'\\b(?:print|len|sum|float|int|str|list|range|open|max|min|sorted|pytest)\\b|\\b[A-Za-z_]\\w*(?=\\()'},
 sql:{f:'gi',com:'--.*',kw:'\\b(?:SELECT|FROM|WHERE|GROUP BY|ORDER BY|LIMIT|INNER JOIN|LEFT JOIN|JOIN|ON|AS|DESC|ASC|AND|OR|NOT|IN|LIKE|DISTINCT|HAVING)\\b',fn:'\\b(?:COUNT|AVG|SUM|MIN|MAX)(?=\\s*\\()'},
 bash:{f:'g',com:'#.*',kw:'(?:^|[;&|]\\s*|\\n)(?:git|cd|ls|cp|mkdir|cat|grep|head|pwd|python3?|pip|docker|ssh|scp|tmux|source|sudo|nano|echo|man|exit|deactivate|pytest|sleep|date|wsl|code|gh|tmux)\\b',fn:'(?:\\s)--?[A-Za-z][\\w-]*|\\$\\w+|\\$\\(.*?\\)'}};
const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function highlight(src,lang){const L=LANGS[lang];if(!L)return esc(src);
 const re=new RegExp('('+L.com+')|("(?:[^"\\\\\\n]|\\\\.)*"?|\'(?:[^\'\\\\\\n]|\\\\.)*\'?)|('+L.kw+')|(\\b\\d+(?:\\.\\d+)?\\b)|('+L.fn+')',L.f+'m');
 let o='',i=0,m;while((m=re.exec(src))){if(m[0]==='')break;o+=esc(src.slice(i,m.index));const c=m[1]?'com':m[2]?'str':m[3]?'kw':m[4]?'num':'fn';
  if(c==='kw'&&lang==='bash'){const lead=m[0].match(/^[^A-Za-z]*/)[0];o+=esc(lead)+'<span class="s-kw">'+esc(m[0].slice(lead.length))+'</span>'}
  else o+='<span class="s-'+c+'">'+esc(m[0])+'</span>';i=m.index+m[0].length}
 return o+esc(src.slice(i))}
function initCodeBoxes(){$$('textarea.code').forEach(t=>{const w=document.createElement('div'),p=document.createElement('pre');w.className='codebox';p.setAttribute('aria-hidden','true');
  t.replaceWith(w);w.append(p,t);t.rows=1;t.spellcheck=false;t.setAttribute('autocapitalize','off');
  const draw=()=>{p.innerHTML=highlight(t.value,t.dataset.lang)+'\n'};t._draw=draw;t.addEventListener('input',draw);draw()})}
function renderCode(){$$('textarea.code').forEach(t=>t._draw&&t._draw())}
