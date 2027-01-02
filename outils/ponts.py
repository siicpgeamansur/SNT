"""Ponts entre les pages « Culture scientifique » et les pages des thèmes.

    python3 outils/ponts.py

Lit outils/ponts.json et met à jour, entre deux repères, la fin de chaque page concernée :
- page Culture : un panneau « Réutiliser le cours » par onglet (rappel, exercice, liens) ;
- TP : encadré « Pour aller plus loin, en culture scientifique » dans le Bilan ;
- page de thème : ouverture directe d'un chapitre (#cours-<chapitre>) et renvoi vers la page Culture.
On peut le relancer autant de fois que l'on veut. Une page reconstruite doit repasser par ce script.
Dans ponts.json, « _tp » ajoute des liens à certains TP : [page#onglet, phrase].
Champs : sel (onglet), n (notion), r (rappel), c (thème#chapitre), tp, v (phrase du lien retour),
q, a (la première réponse est la bonne) ou rep (nombre), u (unité), e (explication), x (lien en plus), h (ancre).
"""
import json,re,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D='<!-- ponts:debut -->';F='<!-- ponts:fin -->'
lire=lambda f:open(os.path.join(R,f),encoding='utf-8').read()
P=json.loads(lire('outils/ponts.json'));noms={};cat=json.loads(lire('catalogue.json'))
for r in cat['rubriques']:
    for p in r['pages']: noms.setdefault(p['u'],p['t'])
themes={}
apres={p['u'] for r in cat['rubriques'] if r['id']=='apres' for p in r['pages']}      # ces pages ne sont pas dans « Culture »
def chapitre(c):
    t,i=c.split('#');f=f'activite_snt_{t}.html'
    if f not in themes: themes[f]=dict(re.findall(r"COURSE\.push\(\{ id: '(\w+)', t: '([^']*)'",lire(f)))
    return f,i,themes[f][i]          # KeyError : chapitre inconnu
def nb(t): return ''.join(x if x.startswith('<') else re.sub(r'(\d) (\d{3})\b','\\1\u202f\\2',re.sub(r' ([:;?!»%€])','\u00a0\\1',x).replace('« ','«\u00a0')) for x in re.split(r'(<code>.*?</code>|<[^>]*>)',t))
def injecte(f,bloc):
    s=lire(f);s=re.sub(re.escape(D)+'.*?'+re.escape(F)+r'\n?','',s,flags=re.S);i=s.rindex('</body>')
    open(os.path.join(R,f),'w',encoding='utf-8').write(s[:i]+D+bloc+F+'\n'+s[i:])
js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
CULT='''<style>.pont{grid-column:1/-1;border-left:4px solid var(--accent)!important}.pont .pg{display:grid;grid-template-columns:1fr 1fr;gap:8px 26px}.pont h3{margin-top:0}.pont p{margin:0 0 9px}.pont code{font-family:var(--font-mono);font-size:.92em;background:var(--panel2);padding:1px 4px;border-radius:4px}.pont .pl{display:flex;flex-wrap:wrap;gap:4px 16px;margin:0;font-size:14px}.pont .pl a{color:var(--accent-ink)}.pont .pr{display:flex;flex-wrap:wrap;gap:7px;align-items:center}.pont .pr .btn{white-space:normal;height:auto;text-align:left}.pont input{width:112px;padding:7px 9px;font:inherit;border:1px solid var(--line);border-radius:6px;background:var(--field);color:var(--fg)}.pont .pe{margin:9px 0 0;padding:8px 10px;border-radius:7px;background:var(--accent-soft)}.pont .pe.ok{border-left:4px solid var(--ok)}.pont .pe.non{border-left:4px solid var(--bad)}@media(max-width:820px){.pont .pg{grid-template-columns:minmax(0,1fr)}}</style>
<script>(function(){const P=__P__,fait=new Set;
P.forEach((p,i)=>{const z=document.querySelector(p.s);if(!z)return;const d=document.createElement('div');d.className='panel pont';
d.innerHTML='<h3>📘 Réutiliser le cours : '+p.n+'</h3><div class="pg"><div><p>'+p.r+'</p><p class="pl">'+p.l.map(l=>'<a href="'+l[0]+'" target="_blank" rel="noopener">'+l[1]+'</a>').join('')+'</p></div><div><p><b>À vous.</b> '+p.q+'</p><div class="pr"></div><div class="pe" role="status" hidden></div></div></div>';
const r=d.querySelector('.pr'),e=d.querySelector('.pe'),dit=(ok,t)=>{e.hidden=false;e.className='pe '+(ok?'ok':'non');e.innerHTML=t;if(ok){fait.add(i);maj()}},bouton=t=>{const b=document.createElement('button');b.type='button';b.className='btn';b.textContent=t;r.append(b);return b};
if(p.a){const k=(i*7+p.q.length)%p.a.length,o=p.a.map((_,j)=>(j+k)%p.a.length);if(k===0&&i%2)o.reverse();o.forEach(j=>{const b=bouton(p.a[j]);b.onclick=()=>dit(j===0,j===0?'<b>Exact.</b> '+p.e:'<b>Pas tout à fait.</b> Relisez le rappel, puis essayez encore.')})}
else{const t=document.createElement('input');t.type='text';t.inputMode='decimal';t.autocomplete='off';t.setAttribute('aria-label','Votre réponse');r.append(t);if(p.u)r.append(p.u);let n=0;const f=()=>{const v=parseFloat(t.value.replace(/[\\s\\u202f\\u00a0]/g,'').replace(',','.').replace('−','-'));if(isNaN(v))return dit(false,'Écrivez un nombre.');if(Math.abs(v-p.rep)<1e-6)dit(true,'<b>Exact.</b> '+p.e);else{n++;dit(false,n<2?'<b>Pas tout à fait.</b> Relisez le rappel, puis essayez encore.':'<b>La réponse :</b> '+p.e)}};bouton('Vérifier').onclick=f;t.onkeydown=ev=>{ev.stopPropagation();if(ev.key==='Enter')f()}}
z.append(d)});
function maj(){const a=document.querySelector('#act'),g=a&&a.querySelector('[data-go="quiz"]');if(!g)return;let x=a.querySelector('.pont-suivi');if(!x){x=document.createElement('p');x.className='pont-suivi';g.before(x)}const t=P.length>1?'Au bas des onglets, répondez aux questions « 📘 Réutiliser le cours ». Réussies : '+fait.size+' sur '+P.length+'.':'';if(x.dataset.t!==t){x.dataset.t=t;x.innerHTML='<b>Et le cours ?</b> '+t}}
const a=document.querySelector('#act');if(a){new MutationObserver(maj).observe(a,{childList:true});maj()}})()</script>'''
THEME='''<style>.pont-c{margin:20px 0 4px;padding:11px 14px;border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:8px}.cbody .pont-c a{color:var(--accent)}.cbody .pont-c p{margin:0 0 4px}.cbody .pont-c ul{margin:0}</style>
<script>(function(){const P=__P__;if(typeof COURSE==='undefined'||typeof openCourse!=='function')return;
for(const s of COURSE)if(P[s.id])s.h+='<div class="pont-c"><p><b>🔭 Pour voir cette notion autrement</b></p><ul>'+P[s.id].map(l=>'<li><a href="'+l[0]+'" target="_blank" rel="noopener">'+l[1]+'</a> : '+l[2]+'.</li>').join('')+'</ul></div>';
const ouvre=()=>{const m=/^#cours-(\\w+)$/.exec(location.hash);if(m&&COURSE.some(s=>s.id===m[1]))openCourse(m[1])};addEventListener('hashchange',ouvre);ouvre()})()</script>'''
TP='''<style>.pont-t{margin:14px 0;padding:11px 14px;border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:8px}.pont-t p{margin:0 0 4px}.pont-t ul{margin:0;padding-left:20px}.pont-t li{margin:3px 0}</style>
<script>(function(){const P=__P__,z=document.querySelector('#tp>div');if(!z)return;
const pose=()=>{const o=document.querySelector('#seg [aria-selected="true"]');if(!o||o.textContent!=='Bilan'||z.querySelector('.pont-t'))return;const r=z.querySelector('.fb.ok')||z.querySelector('.pbar');if(!r)return;const d=document.createElement('div');d.className='pont-t noprint';d.innerHTML='<p><b>🔭 __T__</b></p><ul>'+P.map(l=>'<li><a href="'+l[0]+'" target="_blank" rel="noopener">'+l[1]+'</a> : '+l[2]+'.</li>').join('')+'</ul>';r.after(d)};
new MutationObserver(pose).observe(z,{childList:true});pose()})()</script>'''
PLUS=P.pop('_tp',{})
retour={};vers={}
for f,L in P.items():
    o=[];nom=noms[f+'.html']
    for p in L:
        t,i,titre=chapitre(p['c']);assert f"{p['tp']}.html" in noms,p['tp']
        l=[[f'{t}#cours-{i}','Revoir le cours : '+titre.replace(' ★','')],[p['tp']+'.html','Refaire le TP : '+noms[p['tp']+'.html']]]+([p['x']] if 'x' in p else [])
        q={k:([nb(z) for z in p[k]] if k=='a' else nb(p[k]) if isinstance(p[k],str) else p[k]) for k in('n','r','q','a','rep','u','e') if k in p}
        o.append({'s':p['sel'] if p['sel'][0]=='#' else '#v_'+p['sel'],'l':l,**q})
        h=p.get('h',p['sel'] if p['sel'][0]!='#' else '');h='' if h=='main' else h
        vers.setdefault(p['tp'],[]).append([f+('#'+h if h else ''),p['v']])
        retour.setdefault(t,{}).setdefault(i,[]).append([f'{f}.html'+('#'+h if h else ''),nb(nom),nb(p['v'])])
    injecte(f+'.html',CULT.replace('__P__',js(o)))
for t,d in retour.items(): injecte(t,THEME.replace('__P__',js(d)))
for t,L in PLUS.items(): vers.setdefault(t,[]).extend(L)
for t,L in vers.items():            # au plus trois pages par TP, les plus liées d'abord
    pages=[l[0].split('#')[0] for l in L];choix={}
    for l in L: choix.setdefault(l[0].split('#')[0],l)
    o=[]
    for g in sorted(choix,key=lambda g:-pages.count(g))[:3]:
        u,_,h=choix[g][0].partition('#');o.append([u+'.html'+('#'+h if h else ''),nb(noms[u+'.html']),nb(choix[g][1])])
    injecte(t+'.html',TP.replace('__T__','Pour aller plus loin' if any(x[0].split('#')[0] in apres for x in o) else 'Pour aller plus loin, en culture scientifique').replace('__P__',js(o)))
print(f'ponts.py : {sum(map(len,P.values()))} ponts, {len(P)} pages Culture, {len(retour)} pages de thème, {len(vers)} TP')
