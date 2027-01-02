#!/usr/bin/env python3
"""Construit la page d'accueil SNT (siicpgeamansur.github.io/SNT/) et son index de recherche.

Source unique : catalogue.json (à la racine du dépôt). Pour ajouter une page, ajouter une
entrée dans catalogue.json puis relancer ce script :

    python3 outils/construire.py

Produit index.html (cartes), search-index.json (texte de chaque page du dépôt) et sitemap.xml (plan du site
pour Google). Le script s'arrête si une page n'a pas de titre, de description ou d'adresse canonique.
Ce dépôt est autonome : il ne dépend pas du catalogue CPGE. Aucune bibliothèque à installer (Python 3.8+).
"""
import datetime, html, json, os, re, subprocess, sys, unicodedata
from html.parser import HTMLParser

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M5 12h14M12 5l7 7-7 7"/></svg>'
BASE = 'https://siicpgeamansur.github.io/SNT/'
MAX_TEXTE = 9000          # caractères de texte conservés par page (pour les extraits)


# ---------------------------------------------------------------- extraction du texte
class Texte(HTMLParser):
    """Texte visible du balisage + chaînes de caractères « en français » des scripts
    (les pages construisent souvent leur cours, leurs activités et leurs quiz en JavaScript)."""
    SKIP = {'style', 'noscript', 'template'}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.stack, self.titre = [], [], ''
    def handle_starttag(self, tag, attrs):
        self.stack.append(tag)
        if tag in ('p', 'div', 'li', 'br', 'h1', 'h2', 'h3', 'h4', 'tr', 'section', 'article', 'summary', 'legend', 'label', 'button', 'option', 'td', 'th'):
            self.parts.append('\n')
        a = dict(attrs)
        for k in ('title', 'aria-label', 'placeholder', 'alt'):
            if a.get(k) and len(a[k]) > 3: self.parts.append(' ' + a[k] + ' ')
    def handle_endtag(self, tag):
        while self.stack and self.stack.pop() != tag: pass
    def handle_data(self, data):
        cur = self.stack[-1] if self.stack else ''
        if cur in self.SKIP: return
        if cur == 'title': self.titre += data; return
        if cur == 'script': self.parts.append('\n' + chaines_js(data) + '\n'); return
        self.parts.append(data)

def litteraux(js):
    """chaînes '…', "…" et `…` d'un script (commentaires et expressions régulières ignorés)"""
    i, n, prev = 0, len(js), ''
    while i < n:
        c = js[i]
        if c in '\'"`':
            j, buf = i + 1, []
            while j < n and js[j] != c:
                if js[j] == '\\': buf.append(js[j:j + 2]); j += 2; continue
                if c != '`' and js[j] == '\n': break
                buf.append(js[j]); j += 1
            yield ''.join(buf); i, prev = j + 1, c; continue
        if c == '/' and js[i + 1:i + 2] == '/':
            k = js.find('\n', i); i = n if k < 0 else k; continue
        if c == '/' and js[i + 1:i + 2] == '*':
            k = js.find('*/', i + 2); i = n if k < 0 else k + 2; continue
        if c == '/' and (prev == '' or prev in '(,=:[!&|?{};+-*%<>~^'):
            j, cls = i + 1, False
            while j < n and js[j] != '\n':
                if js[j] == '\\': j += 2; continue
                if js[j] == '[': cls = True
                elif js[j] == ']': cls = False
                elif js[j] == '/' and not cls: break
                j += 1
            i, prev = j + 1, '/'; continue
        if not c.isspace(): prev = c
        i += 1

def chaines_js(js):
    out = []
    for s in litteraux(js):
        if len(s) < 6: continue
        s = re.sub(r'\$\{[^}]*\}', ' ', s)
        s = s.replace('\\n', ' ').replace("\\'", "'").replace('\\"', '"')
        s = re.sub(r'\\u([0-9a-fA-F]{4})', lambda k: chr(int(k.group(1), 16)), s)
        s = re.sub(r'<[^>]+>', ' ', s)
        s = html.unescape(s)
        mots = re.findall(r"[A-Za-zÀ-ÿœŒ']{2,}", s)
        if len(mots) < 2: continue                                   # identifiants, sélecteurs…
        if re.search(r'=>|[{};=<>|&]|\bfunction\b|\bconst\b|\breturn\b|\buse strict\b|\w\.\w+\(|\b[a-z]+[A-Z]\w*\(|px\b|rgba?\(|#[0-9a-f]{3,6}\b|\s\+\s*$|^\s*\+|^[\s,:.)(]|[,(]\s*$', s): continue
        if re.fullmatch(r'[a-z0-9-]+(?:\s[a-z0-9-]+)?', s.strip()) and '-' in s: continue
        if sum(c.isalpha() for c in s) < 0.55 * len(s.replace(' ', '')): continue
        out.append(s)
    return '\n'.join(out)

def replie(s):
    s = unicodedata.normalize('NFD', s.replace('œ', 'oe').replace('Œ', 'oe').replace('æ', 'ae'))
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()

def texte_page(source):
    source = re.sub(r'<script type="application/ld\+json">.*?</script>', '', source, flags=re.S)      # données pour Google, pas du texte de cours
    p = Texte(); p.feed(source)
    brut = html.unescape(''.join(p.parts))
    vus, lignes = set(), []
    for l in re.split(r'\n+', brut):
        l = re.sub(r'\s+', ' ', l).strip()
        if len(l) < 3 or l in vus: continue
        vus.add(l); lignes.append(l)
    return p.titre.strip(), lignes

def texte_tp(source):
    """TP en ligne (outils/tp) : leçons, énoncés, cours et quiz, sans les corrigés ni les indices"""
    d = json.loads(re.search(r'const TP = (.*);\n', source).group(1)); l = [d['univers'], d['titre'], d['recit'], *d['notions']]
    for p in d['parties']: l += [p['t'], p['intro'], *(x for b in p['blocs'] for x in (b['t'], b['x']))]
    l += [x for c in d['cours'] for x in (c['t'], c['h'])] + [q['q'] for q in d['quiz']]
    l = [html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'«!?\w+»', '…', x).replace('`', ''))) for x in l]
    return [x for x in (re.sub(r'\s+', ' ', x).strip() for x in l) if x]

def finaliser(lignes, communes):
    texte = ' · '.join(l for l in lignes if l not in communes)
    mots = sorted(set(re.findall(r"[a-z0-9]{2,}", replie(texte))))
    return texte, mots


# ---------------------------------------------------------------- page d'accueil
def e(s): return html.escape(s or '', quote=True)

STATUT = '<button class="st" type="button" data-s="" aria-label="Marquer comme faite"></button>'
COEUR = ('<button class="fav" type="button" aria-pressed="false" aria-label="Ajouter aux favoris"><svg viewBox="0 0 24 24" aria-hidden="true">'
          '<path d="M12 20.3C6.2 16 3 12.700 3 8.900A4.900 4.900 0 0 1 12 6.200 4.900 4.900 0 0 1 21 8.900c0 3.800-3.200 7.100-9 11.400z"/></svg></button>')

def verifier(cat, motifs):
    """Arrête la construction si le catalogue renvoie à un fichier ou à un motif inexistant."""
    pb = []
    for r in cat['rubriques']:
        for p in r['pages']:
            if not os.path.exists(os.path.join(RACINE, p['u'].split('#')[0])): pb.append(f'{p["u"]} : fichier introuvable')
            if p['motif'] not in motifs: pb.append(f'{p["u"]} : motif inconnu « {p["motif"]} »')
    connues = {p['u'] for r in cat['rubriques'] for p in r['pages']}
    for q in cat['parcours']:
        if 'groupes' in q: q['etapes'] = [x for g in q['groupes'] for x in g['pages']]      # parcours long, rangé par groupes
        if q['motif'] not in motifs: pb.append(f'parcours {q["id"]} : motif inconnu « {q["motif"]} »')
        pb += [f'parcours {q["id"]} : page introuvable {x}' for x in q['etapes'] if x not in connues]
    if pb: sys.exit('catalogue.json à corriger :\n  ' + '\n  '.join(pb))

def carte(r, p):
    return (f'<article class="card" data-k="{e(p["u"])}" data-disc="{r["id"]}">'
            f'<svg class="mo" viewBox="0 0 64 64" aria-hidden="true"><use href="#m-{p["motif"]}"/></svg>'
            f'<div class="meta"><span class="tag d"><span aria-hidden="true">{p["icone"]}</span> {e(p["type"])}</span><span class="tag">{e(p["repere"])}</span></div>'
            f'<h4><a class="lk" href="{e(p["u"])}">{e(p["t"])}</a></h4><p>{e(p["d"])}</p><div class="hit"></div>'
            f'<div class="go"><span class="act">{e(p["action"])}{ARROW}</span>{COEUR}{STATUT}</div></article>')

LECTURE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>'

def ligne(r, p):
    """épisode de podcast : une ligne de liste de lecture (comme sur l'accueil CPGE)"""
    num = p.get('num') or p['u'].split('#ep')[-1]
    return (f'<div class="card row" data-k="{e(p["u"])}" data-disc="{r["id"]}" style="--c:{e(p.get("couleur") or r["couleur"])}">'
            f'<span class="play">{LECTURE}</span><span class="num">{e(num)}</span>'
            f'<div class="rt"><h4><a class="lk" href="{e(p["u"])}" title="{e(p["t"])}">{e(p["t"])}</a></h4><p>{e(p["d"])}</p><div class="hit"></div></div>'
            f'<span class="tag d">{e(p.get("theme", ""))}</span><span class="dur">{e(p["repere"])}</span>{COEUR}{STATUT}</div>')

def rendu_parcours(cat):
    pages = {p['u']: p for r in cat['rubriques'] for p in r['pages']}
    h = ['<section class="dom" id="parcours" style="--c:#0F766E"><details class="grp" data-id="parcours" open><summary><h2>Parcours guidés</h2>'
         '<span class="sd">Un objectif, les pages à faire, dans l’ordre.</span></summary><div class="packs">']
    for q in cat['parcours']:
        ol = lambda l: '<ol>' + ''.join(f'<li data-k="{e(x)}"><a href="{e(x)}"><span aria-hidden="true">{pages[x]["icone"]}</span><span>{"Atelier : " if "groupes" in q and x.startswith("activite_") else ""}{e(pages[x]["t"])}</span><i aria-hidden="true"></i></a></li>' for x in l) + '</ol>'
        liste = '<div class="gs">' + ''.join(f'<section><h3>{k}. {e(g["t"])}</h3>{ol(g["pages"])}</section>' for k, g in enumerate(q['groupes'], 1)) + '</div>' if 'groupes' in q else ol(q['etapes'])
        h.append(f'<details class="pack{" long" if "groupes" in q else ""}" id="p-{q["id"]}" data-p="{q["id"]}" style="--c:{q["couleur"]}"><summary><svg class="mo" viewBox="0 0 64 64" aria-hidden="true"><use href="#m-{q["motif"]}"/></svg>'
                 f'<span class="pk"><span aria-hidden="true">{q["icone"]}</span> {e(q["nom"])}</span><span class="pt"><b>{e(q["t"])}</b><small><span class="pn">{len(q["etapes"])} étapes</span></small></span>'
                 f'<span class="pb" aria-hidden="true"><i></i></span></summary><p>{e(q["d"])}</p>{liste}<button class="link plink" type="button">Copier le lien du parcours</button></details>')
    return '\n'.join(h) + '</div></details></section>'

def rendu(cat):
    modele = open(os.path.join(ICI, 'modele.html'), encoding='utf-8').read()
    verifier(cat, set(re.findall(r'<symbol id="m-([^"]+)"', modele)))
    nav = ['<button class="nl" type="button" data-disc="all" aria-pressed="true">Tout</button>']
    sauts, cartes, disc = ['<a href="#parcours" style="--c:#0F766E">Parcours</a>'], [rendu_parcours(cat)], {'all': ['Activités interactives', '#2E7D32']}
    for r in cat['rubriques']:
        i, t, c, n = r['id'], e(r['titre']), r['couleur'], len(r['pages'])
        disc[i] = [r['titre'], c]
        nav.append(f'<button class="nl" type="button" data-disc="{i}" aria-pressed="false">{e(r["court"])}</button>')
        sauts.append(f'<a href="#{i}" style="--c:{c}">{t}</a>')
        cartes.append(f'<section class="dom" id="{i}" data-disc="{i}" style="--c:{c}"><details class="grp" data-id="{i}" style="--c:{c}" open>'
                      f'<summary><h2>{t}</h2><span class="sd">{e(r["desc"])}</span></summary>'
                      f'<div class="prog"><span class="pbar" aria-hidden="true"><i class="v"></i><i class="f"></i></span><span class="ptxt">0 / {n} exploré</span></div>'
                      + ('<div class="list">\n' + '\n'.join(ligne(r, p) for p in r['pages']) if r['id'] == 'podcasts' else
                       '<div class="grid">\n' + '\n'.join(carte(r, p) for p in r['pages'])) + '\n</div></details></section>')
    total = sum(len(r['pages']) for r in cat['rubriques'])
    out = (modele.replace('<!--NAV-->', ''.join(nav)).replace('<!--SAUTS-->', ''.join(sauts)).replace('<!--CARDS-->', '\n'.join(cartes))
           .replace('/*DISC*/{}', json.dumps(disc, ensure_ascii=False))
           .replace('<!--STAMP-->', f'{total} pages · mis à jour le {datetime.date.today().strftime("%d/%m/%Y")}'))
    open(os.path.join(RACINE, 'index.html'), 'w', encoding='utf-8').write(out)
    return total


# ---------------------------------------------------------------- référencement Google
def referencement(cat):
    """Contrôle les balises lues par Google, ajoute le fil d'Ariane s'il manque, puis écrit sitemap.xml.
    Une page en « noindex » (podcasts, évaluation) reste volontairement hors du plan du site."""
    titres = {}
    for r in cat['rubriques']:
        for p in r['pages']: titres.setdefault(p['u'].split('#')[0], p['t'])
    plan = os.path.join(RACINE, 'sitemap.xml')
    deja = [u for u in re.findall(r'<loc>' + re.escape(BASE) + r'([^<]+)</loc>', open(plan, encoding='utf-8').read())]      # pages hors catalogue (jeux de la LAN)
    pages, pb = [''], []
    for f in dict.fromkeys(list(titres) + deja):
        chemin = os.path.join(RACINE, f)
        if not f.endswith('.html') or not os.path.exists(chemin): continue
        s = open(chemin, encoding='utf-8').read()
        if re.search(r'<meta name="robots" content="[^"]*noindex', s): continue
        for nom, motif in (('titre', r'<title>[^<]{10,}</title>'), ('description', r'<meta name="description" content="[^"]{50,}"'),
                           ('adresse canonique', r'<link rel="canonical" href="' + re.escape(BASE + f) + '"')):
            if not re.search(motif, s): pb.append(f'{f} : {nom} absent ou incorrect')
        if f in titres and 'BreadcrumbList' not in s:
            fil = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'SNT en seconde', 'item': BASE}, {'@type': 'ListItem', 'position': 2, 'name': titres[f], 'item': BASE + f}]}
            s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(fil, ensure_ascii=False).replace('</', '<\\/') + '</script>\n</head>', 1)
            open(chemin, 'w', encoding='utf-8').write(s)
        pages.append(f)
    if pb: sys.exit('Référencement à corriger :\n  ' + '\n  '.join(pb))
    def date(f):
        git = lambda *a: subprocess.run(['git', '-C', RACINE, *a, '--', f or 'index.html'], capture_output=True, text=True).stdout.strip()
        return datetime.date.today().isoformat() if git('status', '--porcelain') else git('log', '-1', '--format=%cs') or datetime.date.today().isoformat()
    with open(plan, 'w', encoding='utf-8') as x:
        x.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + ''.join(f'  <url>\n    <loc>{BASE}{f}</loc>\n    <lastmod>{date(f)}</lastmod>\n  </url>\n' for f in pages) + '</urlset>\n')
    return len(pages)


def main():
    cat = json.load(open(os.path.join(RACINE, 'catalogue.json'), encoding='utf-8'))
    print(f'index.html : {rendu(cat)} cartes')
    print(f'sitemap.xml : {referencement(cat)} adresses, balises contrôlées')
    brutes = []
    for r in cat['rubriques']:
        for p in r['pages']:
            brutes.append((p['u'], [p['texte']] if p.get('texte') else        # PDF : texte fourni dans le catalogue
                           (texte_tp if p['u'].startswith('tp_') else lambda s: texte_page(s)[1])(open(os.path.join(RACINE, p['u']), encoding='utf-8', errors='replace').read())))
    freq = {}
    for _, lignes in brutes:
        for l in set(lignes): freq[l] = freq.get(l, 0) + 1
    communes = {l for l, n in freq.items() if n >= 4}                          # libellés d'interface répétés partout
    pages = []
    for u, lignes in brutes:
        texte, mots = finaliser(lignes, communes)
        pages.append({'u': u, 'x': texte[:MAX_TEXTE], 'w': ' '.join(mots)})
    json.dump({'date': datetime.date.today().isoformat(), 'pages': pages}, open(os.path.join(RACINE, 'search-index.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))
    print(f'search-index.json : {len(pages)} pages')


if __name__ == '__main__':
    main()
