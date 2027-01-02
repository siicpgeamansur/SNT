#!/usr/bin/env python3
"""Construit les pages de TP (tp_*.html) à partir des fichiers outils/tp/tp_*.py et de gabarit.html.

    python3 outils/tp/construire_tp.py            # tous les TP
    python3 outils/tp/construire_tp.py tp_python_1_harry_potter

Chaque corrigé est réellement exécuté, pour chacun des 36 postes : les réponses attendues viennent
donc de Python, jamais d'une saisie à la main. Les erreurs classiques sont exécutées aussi, pour
que la page reconnaisse la réponse fausse et donne l'explication adaptée.

Écrire un TP : voir le mode d'emploi en tête de commun.py.
"""
import subprocess
import base64, contextlib, importlib.util, io, json, os, random, re, signal, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
sys.path.insert(0, ICI)
POSTES = 36


# ------------------------------------------------- mêmes règles que dans gabarit.html (norme, empreinte)
def norme(s):
    s = re.sub(r'["\'’‘“”«»`]', '', str(s)).strip().lower()
    if re.fullmatch(r'[-+]?\d+,\d+', s): s = s.replace(',', '.')
    s = re.sub(r'[\s,;]+', ' ', s)
    s = re.sub(r'([\[({]) ', r'\1', s); s = re.sub(r' ([\])}:])', r'\1', s)
    s = re.sub(r'(\d)\.0+(?!\d)', r'\1', s)
    return re.sub(r'\.$', '', s).strip()

def empreinte(s):
    h = 0x811c9dc5
    for c in s: h = ((h ^ ord(c)) * 0x01000193) & 0xffffffff
    return f'{h:08x}'


# ------------------------------------------------- exécution
def _stop(*a): raise TimeoutError('programme trop long')

def executer(code):
    signal.signal(signal.SIGALRM, _stop); signal.setitimer(signal.ITIMER_REAL, 3)
    f = io.StringIO()
    try:
        with contextlib.redirect_stdout(f): exec(compile(code, '<eleve>', 'exec'), {'__name__': '__main__'})
    finally: signal.setitimer(signal.ITIMER_REAL, 0)
    return f.getvalue().rstrip('\n')

def remplir(modele, v, code):
    def sub(m):
        k = m.group(1)
        if k.startswith('!'): return str(v[k[1:]])
        return repr(v[k]) if code else str(v[k])
    return re.sub(r'«(!?\w+)»', sub, modele)

def sortie(code, v, cas):
    """résultat attendu : dernière ligne affichée (une par cas, séparées par une espace)"""
    res = []
    for c in cas or [{}]:
        s = executer(remplir(code, {**v, **c}, True))
        res.append(s.split('\n')[-1] if s else '')
    return ' '.join(res)


def curseur(univers):
    """Curseur de souris de l'univers (curseurs.json, dessiné par curseurs.js) : normal, et entouré de doré sur ce qui se clique."""
    c = json.load(open(os.path.join(ICI, 'curseurs.json'), encoding='utf-8'))[univers]
    def r(v):
        u = [f'url(data:image/png;base64,{c[v + n]})' for n in '12']
        return f'cursor:{u[0]} {c["x"]} {c["y"]},auto;cursor:image-set({u[0]} 1x,{u[1]} 2x) {c["x"]} {c["y"]},auto'
    return ('@media (hover:hover) and (pointer:fine) and (prefers-contrast:no-preference){#bCur{display:inline-flex}.cu,.cu body{' + r('n') + '}'
            '.cu :is(a,button:not(:disabled),summary,label,select,input[type=radio],input[type=checkbox],.opt,.qess){' + r('l') + '}}')


def construire(nom):
    spec = importlib.util.spec_from_file_location(nom, os.path.join(ICI, nom + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    tp, avert, tests, nq = m.TP, [], [], 0
    parties = []
    for p in tp['parties']:
        blocs = []
        for b in p['blocs']:
            if b['genre'] != 'question': blocs.append(b); continue
            nq += 1; i = b['id']; vs, hs, es, vus = [], [], [], set()
            for poste in range(1, POSTES + 1):
                r = random.Random(f'{nom}-{i}-{poste}')
                v = b['donnees'](r) if b['donnees'] else {}
                cas = v.pop('cas', None)
                base = {**v, **(cas[0] if cas else {})}
                try: att = sortie(b['solution'], base, cas)
                except BaseException as x: sys.exit(f'{nom} {i} poste {poste} : le corrigé échoue : {x!r}\n{remplir(b["solution"], base, True)}')
                if not att or len(att) > 90: sys.exit(f'{nom} {i} poste {poste} : réponse vide ou trop longue : {att!r}')
                n = norme(att); vus.add(n); hs.append(empreinte(f'{i}|{poste}|{n}'))
                tests.append({'nom': f'{nom} {i} poste {poste}', 'codes': [remplir(b['solution'], {**base, **c}, True) for c in (cas or [{}])], 'att': att})
                er = {}
                for k, (faux, _) in enumerate(b['erreurs']):
                    try: f = norme(sortie(faux, base, cas))
                    except BaseException as x: f = norme(type(x).__name__)
                    if f and f != n: er.setdefault(empreinte(f'{i}|{poste}|{f}'), k)
                es.append(er)
                dep = b['depart'] and remplir(b['depart'], base, True)
                if dep and not b['bug']:
                    try: compile(dep, 'depart', 'exec')
                    except SyntaxError as x: sys.exit(f'{nom} {i} : code de départ invalide : {x}\n{dep}')
                if dep and b['mode'] == 'code' and not b['direct'] and not b['bug'] and 'while ...' not in dep:   # « while ... » ne s’arrête jamais
                    try: s = norme(sortie(b['depart'], base, cas))
                    except BaseException: s = ''
                    if s == n: avert.append(f'{i} poste {poste} : le code de départ donne déjà la réponse')
                # variables utilisées dans la page : texte et écriture Python
                utiles = set(re.findall(r'«!?(\w+)»', ' '.join([b['texte'], b['depart'] or '', b['solution'], b['apres'], *b['indices'], *(t for _, t in b['erreurs'])])))
                vs.append({k: ([str(x)] if str(x) == repr(x) else [str(x), repr(x)]) for k, x in base.items() if k in utiles})
            for k, (faux, t) in enumerate(b['erreurs']):
                c = sum(k in e.values() for e in es)
                if c < POSTES * .6: avert.append(f'{i} : erreur classique {k + 1} distinguée sur {c}/{POSTES} postes seulement')
            if b['donnees'] and len(vus) < 8: avert.append(f'{i} : seulement {len(vus)} réponses différentes')
            if len(b['indices']) != 3: sys.exit(f'{i} : il faut 3 indices')
            blocs.append({'genre': 'question', 'id': i, 't': b['titre'], 'min': b['min'], 'mode': b['mode'], 'x': b['texte'], 'dep': b['depart'], 'sol': base64.b64encode(b['solution'].encode()).decode(),
                          'ind': b['indices'], 'err': [t for _, t in b['erreurs']], 'ap': b['apres'], 'fmt': b['format'], 'v': vs if b['donnees'] else [vs[0]], 'h': hs, 'e': es})
        parties.append({'t': p['t'], 'plus': bool(p.get('plus')), 'intro': p.get('intro', ''), 'blocs': blocs})
    for p in tp['parties']:
        mn = sum(b.get('min', 0) for b in p['blocs']); print(f'   {p["t"]:<38} {sum(b["genre"] == "question" for b in p["blocs"])} questions, {mn} min')
    data = {k: tp[k] for k in ('numero', 'titre', 'univers', 'court', 'notions', 'acquis', 'recit', 'cours', 'quiz')}
    label = tp.get('label', f'TP Python {tp["numero"]}')
    data.update(id=nom, label=label, postes=POSTES, parties=parties)
    html = open(os.path.join(ICI, 'gabarit.html'), encoding='utf-8').read()
    html = (html.replace('<!--TITRE-->', f'{label} : {tp["titre"]} ({tp["univers"]}) — SNT seconde').replace('<!--DESC-->', tp['desc']).replace('<!--FICHIER-->', nom + '.html')
            .replace('<!--COURT-->', label).replace('/*CURSEUR*/', curseur(tp['univers'])).replace('<!--DESSIN-->', tp['dessin']).replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')))
    open(os.path.join(RACINE, nom + '.html'), 'w', encoding='utf-8').write(html)
    print(f'{nom}.html : {nq} questions, {len(html) // 1024} Ko')
    for a in avert: print('   à vérifier —', a)
    return tests


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    noms = args or sorted(f[:-3] for f in os.listdir(ICI) if f.startswith('tp_') and f.endswith('.py'))
    T = [t for n in noms for t in construire(n)]
    subprocess.run([sys.executable, os.path.join(RACINE, 'outils', 'ponts.py')], check=True)   # liens vers les pages Culture
    if '--tests' in sys.argv: json.dump(T, open('/tmp/tests_tp' + ('_' + args[0] if args else '') + '.json', 'w', encoding='utf-8'), ensure_ascii=False)   # pour rejouer les corrigés ailleurs (Pyodide)
