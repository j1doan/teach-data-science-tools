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
// Fuzzy matching: words only, punctuation ignored. A term matches exactly as a substring, or as a run of
// words within 1 edit (5 to 9 characters) or 2 edits (10 or more). Short terms and terms with digits match exactly.
const words=s=>s.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
function lev(a,b){let p=Array.from({length:b.length+1},(_,j)=>j);for(let i=1;i<=a.length;i++){const c=[i];for(let j=1;j<=b.length;j++)c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));p=c}return p[b.length]}
function has(ans,term){const na=words(ans),nt=words(term);if(!nt)return norm(ans).includes(norm(term))?2:0;
 if(na.includes(nt))return 2;if(nt.length<5||/\d/.test(nt))return 0;
 const d=nt.length>=10?2:1,w=nt.split(' ').length,A=na.split(' ');
 for(let i=0;i+w<=A.length;i++)if(Math.abs(A.slice(i,i+w).join(' ').length-nt.length)<=d&&lev(A.slice(i,i+w).join(' '),nt)<=d)return 1;return 0}
function grade(k,vals){const a=vals.join(' ');if(!norm(a))return'blank';if(k.m==='c')return'compare';
 const h=k.t.map(t=>has(a,t)),n=h.filter(Boolean).length;if(n/k.t.length<.5)return n?'part':'no';return h.includes(1)?'close':'ok'}
function el(tag,cls,text){const e=document.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e}
// One check per section: each keyed item gets a green, amber or red result, like a w3schools exercise.
// Open items (m "c") have no key terms, so the student marks them after Show answer.
function checkPart(n){let ok=0,seen=0;
 $$('li[data-key]').filter(li=>KEYS[li.dataset.key].p===n).forEach(li=>{const k=KEYS[li.dataset.key],st=grade(k,answerOf(li)),v=$('.verdict',li);v.textContent='';v.className='verdict';
  if(st==='blank'){v.classList.add('idle');v.textContent='Answer this one first.';return}
  seen++;
  if(st==='ok'||st==='close'||li.dataset.self==='1'){ok++;v.classList.add(st==='close'?'near':'good');
   v.textContent=st==='close'?'\u2713 Correct. Check the spelling against the key.':st==='ok'?'\u2713 Correct. Your answer matches the key.':'\u2713 Marked as matching the model answer.';return}
  const open=st==='compare';v.classList.add(open?'idle':'bad');
  const a=el('div','ans-key','Model answer: '+k.a),sh=el('button','alt','Show answer');a.hidden=true;sh.type='button';
  sh.onclick=()=>{a.hidden=!a.hidden;sh.textContent=a.hidden?'Show answer':'Hide answer'};
  v.append(el('span','',open?'Write your answer, then compare it with the model answer. ':'Not yet. Found '+k.t.filter(t=>has(answerOf(li).join(' '),t)).length+' of '+k.t.length+' key parts. Run the command again and reread the output. '),sh);
  if(open){const y=el('button','alt','Mine matches');y.type='button';y.onclick=()=>{li.dataset.self='1';checkPart(n)};v.append(y)}
  v.append(a)});
 const s=$('.score[data-part="'+n+'"]');if(s)s.textContent=seen?ok+' of '+seen+' correct':'Answer at least one item first.'}
// Sidebar ring of boxes filled. Drawn again after d3 has loaded.
let lastPc=0;
function drawRing(pc){lastPc=pc;const b=$('#ring');if(!b||!window.d3)return;const r=44,arc=d3.arc().innerRadius(r-11).outerRadius(r-3).startAngle(0);
 const svg=d3.select(b).selectAll('svg').data([0]).join('svg').attr('viewBox','0 0 88 88').attr('width',88).attr('height',88);
 const g=svg.selectAll('g').data([0]).join('g').attr('transform','translate(44,44)');
 g.selectAll('path.bg').data([0]).join('path').attr('class','bg').attr('d',arc.endAngle(2*Math.PI)());
 g.selectAll('path.fg').data([pc]).join('path').attr('class','fg').attr('d',d=>arc.endAngle(2*Math.PI*d/100)());
 g.selectAll('text').data([pc]).join('text').attr('text-anchor','middle').attr('dy','.35em').text(d=>d+'%')}
function initChecker(){$$('.check-btn').forEach(b=>b.addEventListener('click',()=>checkPart(+b.dataset.part)));
 $$('li[data-key]').forEach(li=>li.addEventListener('input',()=>{const v=$('.verdict',li);v.textContent='';v.className='verdict';delete li.dataset.self}))}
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
