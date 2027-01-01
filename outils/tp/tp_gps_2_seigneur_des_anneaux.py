from commun import *
from itertools import permutations

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Neuf voyageurs marchent sur une crête au coucher du soleil, vers une tour lointaine">' + ciel('#f08a4b', '#ffe3ad') + '''
<circle cx="480" cy="92" r="40" fill="#fff3cf"/><path d="M0 100l90-46 70 36 90-58 110 64 90-34 110 40 100-60 110 56 90-36 100 40v68H0z" fill="#b9694a" opacity=".65"/>
<g fill="#6a3a3a"><path d="M800 112V44l6-14 4 12h10l4-12 6 14v68z"/><path d="M806 30l-4-14 9 10zM826 30l4-14-9 10z"/></g><circle cx="815" cy="34" r="6" fill="#ffcf4a"/><path d="M815 29v10" stroke="#6a1b12" stroke-width="2.5"/>
<path d="M0 138q140-26 300-14t330-4 330 10v40H0z" fill="#3d2626"/>
<g fill="#2a1717"><path d="M160 126l6-34q7-10 14 0l6 34zM173 92a7 7 0 1 1 .1 0zM166 84l7-20 7 20z"/><path d="M190 64v62" stroke="#2a1717" stroke-width="3"/><path d="M222 124l5-22q5-8 10 0l5 22zM232 102a6 6 0 1 1 .1 0z"/><path d="M262 123l5-22q5-8 10 0l5 22zM272 101a6 6 0 1 1 .1 0z"/><path d="M302 124l6-34q7-10 14 0l6 34zM315 90a7 7 0 1 1 .1 0z"/><path d="M344 125l5-22q5-8 10 0l5 22zM354 103a6 6 0 1 1 .1 0z"/><path d="M384 125l5-22q5-8 10 0l5 22zM394 103a6 6 0 1 1 .1 0z"/><path d="M424 124l7-24q7-8 14 0l7 24zM438 101a7 7 0 1 1 .1 0z"/><path d="M476 122l6-36q7-10 14 0l6 36zM489 86a7 7 0 1 1 .1 0z"/><path d="M506 70q14 24 0 50" fill="none" stroke="#2a1717" stroke-width="3"/><path d="M530 121l6-34q7-10 14 0l6 34zM543 87a7 7 0 1 1 .1 0z"/></g>
<g fill="none" stroke="#ffe3ad" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"><path d="M40 152q200-22 400-10t420-8"/></g></svg>'''

LIEUX = ['Bree', 'Fondcombe', 'Moria', 'Lorien', 'Isengard', 'Edoras', 'Osgiliath', 'Erebor', 'Hobbitebourg', 'Fangorn', 'Mordor', 'Dunharrow']
NUITS = ['Bree', 'Fondcombe']

def graphe(r, n, m, noms=None):
    g = noms or r.sample(LIEUX, n); l = [(g[i], r.choice(g[max(0, i - 3):i])) for i in range(1, n)]
    while len(l) < m:
        a, b = r.sample(g, 2)
        if (a, b) not in l and (b, a) not in l: l.append((a, b))
    k = r.sample(range(12, 95), m); d = {x: {} for x in g}
    for (a, b), w in zip(l, k): d[a][b] = w; d[b][a] = w
    return d
def aff(d): return '{\n    ' + ',\n    '.join(f'{k!r}: {v!r}' for k, v in d.items()) + '\n}'
def affl(l): return '[\n    ' + ',\n    '.join(map(repr, l)) + '\n]'
def dij(g, a):
    d = {a: 0}; f = {}; o = {a: None}
    while len(f) < len(g):
        x = min((y for y in d if y not in f), key=d.get); f[x] = d[x]
        for y in g[x]:
            if d[x] + g[x][y] < d.get(y, 10 ** 9): d[y] = d[x] + g[x][y]; o[y] = x
    return f, o
def chem(o, b): return (chem(o, o[b]) if o[b] else []) + [b]
def L(g, t): return sum(g[a][b] for a, b in zip(t, t[1:]))
def tous(g, a, b, v=()):
    if a == b: return [[b]]
    return [[a] + c for x in g[a] if x not in v for c in tous(g, x, b, v + (a,))]
def glou(g, a):
    t = [a]
    while len(t) < len(g): t.append(min((x for x in g if x not in t), key=g[t[-1]].get))
    return t

def d1(r):
    while True:
        g = graphe(r, 5, 6, r.sample(list('ABCDE'), 5)); g = {k: g[k] for k in sorted(g)}; t = [(a, b, c) for a in g for b in g[a] for c in g[b] if c != a]
        if t: a, b, c = r.choice(t); return dict(g=g, aff=aff(g), a=a, b=b, c=c)
def d2(r):
    while True:
        g = graphe(r, 8, 11); a, b = r.sample(list(g), 2); t = [c for c in tous(g, a, b) if 5 <= len(c) <= 7]
        if t: return dict(g=g, aff=aff(g), t=r.choice(t))
def d3(r):
    while True:
        g = graphe(r, 7, 11); a, b = r.sample(list(g), 2); t = [c for c in tous(g, a, b) if len(c) >= 4]
        if len(t) < 3: continue
        k = r.sample(t, 3); f = k[0][:1] + r.sample([x for x in g if x not in (a, b)], 2) + k[0][-1:]
        if any(y not in g[x] for x, y in zip(f, f[1:])): k.insert(r.randint(0, 3), f); return dict(g=g, aff=aff(g), t=k, afft=affl(k))
def d4(r):
    while True:
        n = r.sample(LIEUX, 6); t = [[n[0]] + r.sample(n[1:5], r.randint(1, 3)) + [n[5]] for _ in range(3)]
        g = {}
        for c in t:
            for a, b in zip(c, c[1:]): g.setdefault((a, b), (r.randint(10, 60), r.choice([3, 4, 5, 8, 10])))
        km = [sum(g[x][0] for x in zip(c, c[1:])) for c in t]; h = [sum(g[x][0] / g[x][1] for x in zip(c, c[1:])) for c in t]; s = sorted(h)
        if len({tuple(c) for c in t}) == 3 and km.index(min(km)) != h.index(s[0]) and s[1] - s[0] > .5: return dict(g=g, t=t, aff=aff(g), afft=affl(t))
def complet(r, n):
    g = r.sample(LIEUX, n); k = iter(r.sample(range(10, 99), n * (n - 1) // 2)); d = {x: {} for x in g}
    for i, a in enumerate(g):
        for b in g[:i]: w = next(k); d[a][b] = w; d[b][a] = w
    return d
def d5(r): g = complet(r, 6); return dict(g=g, aff=aff(g), a=r.choice(list(g)))
def d6(r):
    while True:
        g = complet(r, 7); a, b = r.sample(list(g), 2); q = sorted((g[a][x] + g[x][y] + g[y][b], x, y) for x in g for y in g if len({a, b, x, y}) == 4); x = min((z for z in g if z not in (a, b)), key=g[a].get); y = min((z for z in g if z not in (a, b, x)), key=g[x].get)
        if q[0][0] < q[1][0] and (x, y) != q[0][1:]: return dict(g=g, aff=aff(g), a=a, b=b)
def d7(r):
    while True:
        t = r.randint(6, 9) * 60; k = 0; l = [(t, 0)]; p = 0
        for i in range(9):
            dt = r.choice([10, 15, 20, 30, 40]); dk = r.choice([0, 0, .5, 1, 1.5, 2, 2.5, 3]); t += dt; k += dk; l.append((t, k)); p += dk == 0
        v = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(l, l[1:])]; km = [b[1] - a[1] for a, b in zip(l, l[1:])]
        if 2 <= p <= 4 and v.index(max(v)) != km.index(max(km)): return dict(l=l)
def d8(r):
    while True:
        p = [(r.randint(5, 60), r.randint(5, 60)) for _ in range(3)]; n, j, u = p; l = []
        for h in (23, 2, 5, 22, 0, 3)[:r.randint(4, 6)]: l.append((h, n))
        for h in r.sample(range(8, 20), 8): l.append((h, j))
        for h in (1, 21, 7, 22, 4)[:r.randint(3, 5)]: l.append((h, u))
        r.shuffle(l); c = [q for h, q in l if h >= 22 or h < 6]; i = [q for h, q in l if h >= 22]
        if len(set(p)) == 3 and c.count(n) > c.count(u): return dict(l=l, aff='[\n    ' + ',\n    '.join(', '.join(map(repr, l[i:i + 4])) for i in range(0, len(l), 4)) + '\n]')
def d9(r):
    while True:
        g = graphe(r, 8, 12); a = r.choice(list(g)); f, o = dij(g, a); v = sorted(f.values()); b = max(f, key=f.get)
        if v[-1] > v[-2]: return dict(g=g, aff=aff(g), a=a)
def d10(r):
    while True:
        g = graphe(r, 9, 14); a, b = r.sample(list(g), 2); q = sorted(L(g, c) for c in tous(g, a, b)); c = chem(dij(g, a)[1], b); m = min(map(len, tous(g, a, b)))
        if len(q) > 1 and q[0] < q[1] and len(c) >= 4 and len(c) > m: return dict(g=g, aff=aff(g), a=a, b=b)
def d11(r):
    while True:
        g = complet(r, 6); a = list(g)[0]; o = min(L(g, [a, *p, a]) for p in permutations(list(g)[1:])); t = glou(g, a); k = L(g, t + [a])
        if k > o: return dict(g=g, aff=aff(g), a=a)
def d12(r):
    while True:
        g = graphe(r, 7, 10); a, b = r.sample(list(g), 2); t = tous(g, a, b)
        if 4 <= len(t) <= 20: return dict(g=g, aff=aff(g), a=a, b=b)

LG = 'def longueur(t):\n    total = 0\n    for i in range(len(t) - 1):\n        total = total + g[t[i]][t[i + 1]]\n    return total\n'

TP = dict(
    numero=2, label='TP GPS 2', titre='La route du Mordor', univers='Le Seigneur des Anneaux', court='TPG2',
    desc='TP de Python en ligne pour la seconde, dans l’univers du Seigneur des Anneaux : calculer un itinéraire, comparer des trajets et analyser une trace GPS, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>« On n’entre pas si facilement en Mordor. » Encore faut-il choisir la bonne route ! Les chemins de la Terre du Milieu forment un <b>graphe</b>, avec une distance sur chaque lien. Vous allez programmer un petit calculateur d’itinéraire, puis découvrir tout ce que révèle une <b>trace GPS</b>. Les distances sont inventées pour l’exercice. Les notions viennent de l’atelier <a href="activite_snt_carte_GPS.html">Carte et GPS</a>.</p>',
    notions=['Représenter un réseau de routes par un <b>dictionnaire de dictionnaires</b>', 'Calculer et comparer des trajets', 'Distinguer le plus court du plus rapide', 'Programmer une stratégie simple, et en voir les limites', 'Analyser une trace GPS'],
    acquis=['graphe', 'tuples', 'boucles imbriquées', 'fonctions et minimum'],
    parties=[
        dict(t='Le réseau des routes', blocs=[
            lecon('Un graphe avec des distances', '<p>À chaque lieu, on associe un dictionnaire : ses voisins, avec la distance en km. `g["Bree"]["Moria"]` se lit en deux temps : d’abord le dictionnaire de Bree, puis la valeur associée à Moria.</p>',
                  'g = {"Bree": {"Moria": 40, "Edoras": 75},\n     "Moria": {"Bree": 40},\n     "Edoras": {"Bree": 75}}\nprint(g["Bree"]["Moria"])\nfor lieu in g["Bree"]:\n    print(lieu, g["Bree"][lieu])\nprint("Edoras" in g["Moria"])', '40\nMoria 40\nEdoras 75\nFalse'),
            question('q1', 'Lire le réseau', '''<p><b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'g = «g»\nprint(g["«!a»"]["«!b»"] + g["«!b»"]["«!c»"], len(g["«!b»"]))',
                     ['Cherchez la ligne de «!a», puis la valeur associée à «!b». Faites de même pour la seconde distance.', '`len(g["«!b»"])` est le nombre de voisins de «!b».', 'Erreur classique : additionner aussi les distances des autres voisins.'],
                     depart='g = «!aff»\nprint(g["«!a»"]["«!b»"] + g["«!b»"]["«!c»"], len(g["«!b»"]))', mode='tete', min=4, format='Deux nombres, séparés par une espace', donnees=d1,
                     erreurs=[('g = «g»\nprint(g["«!a»"]["«!b»"] + g["«!b»"]["«!c»"], len(g))', 'La somme est juste. Mais on demande le nombre de voisins de «!b», et non le nombre de lieux.'), ('g = «g»\nprint(sum(g["«!b»"].values()), len(g["«!b»"]))', 'Il ne faut additionner que les deux distances du trajet.')],
                     apres='Ce trajet va de «!a» à «!c» en passant par «!b».'),
            question('q2', 'La longueur d’un trajet', '''<p>Un trajet est une liste de lieux. Écrivez la fonction `longueur(t)`, qui additionne les distances entre deux étapes <b>consécutives</b>. Affichez la longueur de ce trajet.</p>''',
                     'g = «g»\ntrajet = «t»\n\n' + LG + '\nprint(longueur(trajet))',
                     ['Entre n étapes, il y a n − 1 tronçons. Combien de tours de boucle faut-il ?', 'Avec l’indice i, le tronçon va de `t[i]` à `t[i + 1]` : sa longueur est `g[t[i]][t[i + 1]]`.', 'Erreur classique : écrire `range(len(t))`. Au dernier tour, `t[i + 1]` n’existe pas.'],
                     depart='g = «!aff»\ntrajet = «t»\n\ndef longueur(t):\n    total = 0\n    # À compléter\n\n    return total\n\nprint(longueur(trajet))', min=7, donnees=d2,
                     erreurs=[('g = «g»\nt = «t»\nprint(sum(g[t[i]][t[i + 1]] for i in range(len(t) - 2)))', 'Il manque le dernier tronçon.')],
                     apres='Gardez cette fonction, elle sert dans la suite.'),
            question('q3', 'Le bon conseil', '''<p>Quatre voyageurs proposent chacun un trajet. Mais l’un d’eux emprunte une route qui <b>n’existe pas</b> : un voisin absent du dictionnaire.</p><p>Affichez l’<b>indice</b> du trajet possible le plus court, puis sa longueur.</p>''',
                     'g = «g»\ntrajets = «t»\n\ndef longueur(t):\n    total = 0\n    for i in range(len(t) - 1):\n        if t[i + 1] not in g[t[i]]:\n            return 10 ** 9\n        total = total + g[t[i]][t[i + 1]]\n    return total\n\nm = 0\nfor k in range(len(trajets)):\n    if longueur(trajets[k]) < longueur(trajets[m]):\n        m = k\nprint(m, longueur(trajets[m]))',
                     ['Avant de lire une distance, vérifiez que la route existe : `if t[i + 1] not in g[t[i]]`.', 'Si la route n’existe pas, la fonction peut renvoyer un nombre énorme, comme `10 ** 9`. Ce trajet ne sera jamais le plus court.', 'Erreur classique : sauter la route inexistante. Le trajet impossible paraîtrait très court.'],
                     depart='g = «!aff»\ntrajets = «!afft»\n\ndef longueur(t):\n    total = 0\n    for i in range(len(t) - 1):\n        # À compléter\n        ...\n    return total\n\n# À compléter : chercher le minimum\n', min=8, format='Deux nombres, séparés par une espace', donnees=d3,
                     erreurs=[('g = «g»\nl = [sum(g[a].get(b, 0) for a, b in zip(t, t[1:])) for t in «t»]\nprint(l.index(min(l)), min(l))', 'Ce trajet emprunte une route qui n’existe pas.')],
                     apres='Un calculateur d’itinéraire vérifie de même les sens interdits et les routes fermées.'),
        ]),
        dict(t='Choisir sa route', blocs=[
            question('q4', 'Le plus rapide', '''<p>Ici, le dictionnaire a pour clés des <b>couples</b> (départ, arrivée), et pour valeurs des couples (km, vitesse en km/h). La Communauté va plus vite dans la plaine qu’en montagne.</p><p>Affichez la <b>durée</b> du trajet le plus rapide, en heures, arrondie à une décimale, puis la <b>longueur</b> de ce même trajet en km.</p>''',
                     'routes = «g»\ntrajets = «t»\nmini = 10 ** 9\nkm = 0\nfor t in trajets:\n    duree = 0\n    longueur = 0\n    for i in range(len(t) - 1):\n        d, v = routes[(t[i], t[i + 1])]\n        duree = duree + d / v\n        longueur = longueur + d\n    if duree < mini:\n        mini = duree\n        km = longueur\nprint(round(mini, 1), km)',
                     ['Durée d’un tronçon = distance ÷ vitesse. Additionnez les durées, tronçon par tronçon.', '`d, v = routes[(t[i], t[i + 1])]` sépare les deux valeurs. Remettez les deux totaux à 0 pour chaque trajet.', 'Erreur classique : choisir le trajet le plus court. Le plus court n’est pas ici le plus rapide.'],
                     depart='routes = «!aff»\ntrajets = «!afft»\nmini = 10 ** 9\nkm = 0\nfor t in trajets:\n    duree = 0\n    longueur = 0\n    # À compléter\n\nprint(round(mini, 1), km)', min=9, format='Deux nombres, séparés par une espace. Exemple : 18.4 92', donnees=d4,
                     erreurs=[('g = «g»\nl = [(sum(g[x][0] for x in zip(t, t[1:])), sum(g[x][0] / g[x][1] for x in zip(t, t[1:]))) for t in «t»]\nk, h = min(l)\nprint(round(h, 1), k)', 'C’est le trajet le plus <b>court</b>. Comparez les durées.')],
                     apres='C’est l’option « le plus court » ou « le plus rapide » de votre application. Aux heures de pointe, les vitesses changent, et le meilleur trajet aussi.'),
            question('q5', 'Toujours au plus près', '''<p>Gandalf doit prévenir tous les lieux, en partant de <b>«!a»</b>. Sa stratégie : aller à chaque fois au lieu <b>non visité le plus proche</b>. Ici, chaque lieu est relié à tous les autres.</p><p>Affichez la <b>liste</b> des lieux dans l’ordre de visite, départ compris, puis la longueur totale.</p>''',
                     'g = «g»\nvisites = ["«!a»"]\ntotal = 0\nici = "«!a»"\nwhile len(visites) < len(g):\n    mini = 10 ** 9\n    for lieu in g[ici]:\n        if lieu not in visites and g[ici][lieu] < mini:\n            mini = g[ici][lieu]\n            proche = lieu\n    visites.append(proche)\n    total = total + mini\n    ici = proche\nprint(visites, total)',
                     ['Répétez jusqu’à ce que tous les lieux soient visités : une boucle `while`.', 'À chaque tour : cherchez le voisin non visité le plus proche, ajoutez-le, additionnez la distance, puis déplacez-vous : `ici = proche`.', 'Erreur classique : oublier de remettre `mini` à une grande valeur au début de chaque tour.'],
                     depart='g = «!aff»\nvisites = ["«!a»"]\ntotal = 0\nici = "«!a»"\nwhile len(visites) < len(g):\n    mini = 10 ** 9\n    # À compléter\n\nprint(visites, total)', bug=True, min=9, format='Une liste puis un nombre', donnees=d5,
                     erreurs=[('g = «g»\nd = g["«!a»"]\nl = sorted(d, key=d.get)\nt = ["«!a»"] + l\nprint(t, sum(g[x][y] for x, y in zip(t, t[1:])))', 'Vous avez classé les lieux selon leur distance au départ. Il faut mesurer depuis le lieu où l’on <b>se trouve</b>.')],
                     apres='Cette stratégie est dite <b>gloutonne</b> : elle choisit le mieux sur le moment, sans penser à la suite. Elle est rapide, mais pas toujours la meilleure.'),
            question('q6', 'Exactement deux haltes', '''<p>La Communauté va de <b>«!a»</b> à <b>«!b»</b>, avec exactement <b>deux haltes</b> différentes en chemin. Essayez tous les couples de haltes (x, y), et affichez les deux meilleures haltes, dans l’ordre du trajet, puis la longueur totale.</p>''',
                     'g = «g»\na = "«!a»"\nb = "«!b»"\nmini = 10 ** 9\nfor x in g:\n    for y in g:\n        if x != y and x not in (a, b) and y not in (a, b):\n            d = g[a][x] + g[x][y] + g[y][b]\n            if d < mini:\n                mini = d\n                h1 = x\n                h2 = y\nprint(h1, h2, mini)',
                     ['Deux boucles imbriquées sur les lieux, et une recherche de minimum.', 'Écartez les cas où x et y sont égaux, ou égaux au départ ou à l’arrivée. Puis `d = g[a][x] + g[x][y] + g[y][b]`.', 'Erreur classique : choisir d’abord la halte la plus proche du départ. Le début serait court, mais la suite peut-être très longue.'],
                     depart='g = «!aff»\na = "«!a»"\nb = "«!b»"\nmini = 10 ** 9\n# À compléter\n\nprint(h1, h2, mini)', bug=True, min=8, format='Deux noms et un nombre, séparés par des espaces', donnees=d6,
                     erreurs=[('g = «g»\na = "«!a»"\nb = "«!b»"\nx = min((z for z in g if z not in (a, b)), key=g[a].get)\ny = min((z for z in g if z not in (a, b, x)), key=g[x].get)\nprint(x, y, g[a][x] + g[x][y] + g[y][b])', 'C’est la stratégie « au plus près ». Il faut essayer <b>tous</b> les couples.')],
                     apres='Tout essayer donne à coup sûr la meilleure solution. Mais avec 20 haltes, il y aurait trop de possibilités, même pour un ordinateur.'),
        ]),
        dict(t='La trace de l’Anneau', blocs=[
            question('q7', 'Lire une trace', '''<p>Une trace GPS est une liste de couples (heure en <b>minutes</b>, kilomètres parcourus depuis le départ). Un groupe est en <b>pause</b> quand les kilomètres n’augmentent pas entre deux points.</p><p>Affichez la plus grande <b>vitesse</b> entre deux points consécutifs, en km/h, arrondie à une décimale, puis la durée totale des pauses, en minutes.</p>''',
                     'trace = «l»\nvmax = 0\npauses = 0\nfor i in range(len(trace) - 1):\n    t1, k1 = trace[i]\n    t2, k2 = trace[i + 1]\n    if k1 == k2:\n        pauses = pauses + t2 - t1\n    v = (k2 - k1) / (t2 - t1) * 60\n    if v > vmax:\n        vmax = v\nprint(round(vmax, 1), pauses)',
                     ['Comparez chaque point au suivant, comme pour la longueur d’un trajet.', 'Vitesse en km/h = écart des km ÷ écart des minutes × 60.', 'Erreur classique : oublier le × 60. La vitesse serait en km par minute.'],
                     depart='trace = «l»\nvmax = 0\npauses = 0\nfor i in range(len(trace) - 1):\n    t1, k1 = trace[i]\n    t2, k2 = trace[i + 1]\n    # À compléter\n\nprint(round(vmax, 1), pauses)', min=7, format='Deux nombres, séparés par une espace. Exemple : 6.0 35', donnees=d7,
                     erreurs=[('t = «l»\nz = list(zip(t, t[1:]))\nprint(round(max((b[1] - a[1]) / (b[0] - a[0]) for a, b in z), 1), sum(b[0] - a[0] for a, b in z if a[1] == b[1]))', 'La vitesse est en km par minute. Multipliez par 60.'), ('t = «l»\nz = list(zip(t, t[1:]))\nprint(round(max((b[1] - a[1]) / (b[0] - a[0]) * 60 for a, b in z), 1), sum(a[1] == b[1] for a, b in z))', 'Vous avez compté les pauses. On veut leur durée totale.')],
                     apres='Les applications de trafic font ce calcul avec des milliers de téléphones : si tout le monde ralentit, c’est un bouchon.'),
            question('q8', 'Ce que voit Sauron', '''<p>Sauron a obtenu des positions de Frodon, sans son nom : des couples (heure, position). Il cherche l’endroit où Frodon <b>dort</b>. C’est la position la plus fréquente <b>entre 22 h et 6 h</b> : heure supérieure ou égale à 22, ou strictement inférieure à 6.</p><p>Affichez cette position, puis le nombre de fois où elle apparaît la nuit.</p>''',
                     'points = «l»\nnb = {}\nfor h, p in points:\n    if h >= 22 or h < 6:\n        if p not in nb:\n            nb[p] = 0\n        nb[p] = nb[p] + 1\nmaxi = 0\nfor p in nb:\n    if nb[p] > maxi:\n        maxi = nb[p]\n        lieu = p\nprint(lieu, maxi)',
                     ['D’abord le filtre sur l’heure, puis le comptage avec un dictionnaire. Une position est un tuple : elle peut servir de clé.', 'La nuit passe minuit : il faut `h >= 22 or h < 6`.', 'Erreur classique : écrire `and`. Aucune heure n’est à la fois supérieure à 22 et inférieure à 6.'],
                     depart='points = «!aff»\nnb = {}\n# À compléter\n', min=10, format='Une position puis un nombre. Exemple : (12, 30) 4', donnees=d8,
                     erreurs=[('l = [p for h, p in «l»]\nm = max(l, key=l.count)\nprint(m, l.count(m))', 'C’est le lieu le plus fréquent, jour et nuit. Filtrez les heures.'), ('l = [p for h, p in «l» if h >= 22]\nm = max(l, key=l.count)\nprint(m, l.count(m))', 'Vous avez oublié les heures après minuit.')],
                     apres='Quelques points suffisent à trouver un domicile, même sans nom. C’est pourquoi la position est une donnée personnelle <b>sensible</b>. Vérifiez quelles applications y ont accès sur votre téléphone.'),
        ]),
        dict(t='Le palantír', plus=True, blocs=[
            question('q9', '★ L’algorithme de Dijkstra', '''<p>Comment trouver la distance la plus courte vers <b>tous</b> les lieux ? On part avec une distance de 0 pour le départ. Puis on répète :</p><ol><li>choisir, parmi les lieux atteints et non traités, celui dont la distance est la plus <b>petite</b> ;</li><li>regarder si passer par lui raccourcit la distance de ses voisins ;</li><li>le marquer comme traité.</li></ol><p>En partant de <b>«!a»</b>, affichez le lieu le plus <b>éloigné</b>, puis sa distance la plus courte.</p>''',
                     'g = «g»\nd = {"«!a»": 0}\ntraites = []\nwhile len(traites) < len(g):\n    mini = 10 ** 9\n    for lieu in d:\n        if lieu not in traites and d[lieu] < mini:\n            mini = d[lieu]\n            x = lieu\n    for v in g[x]:\n        if v not in d or d[x] + g[x][v] < d[v]:\n            d[v] = d[x] + g[x][v]\n    traites.append(x)\n\nm = "«!a»"\nfor lieu in d:\n    if d[lieu] > d[m]:\n        m = lieu\nprint(m, d[m])',
                     ['Une boucle `while` qui contient deux boucles `for`, l’une après l’autre : choisir x, puis mettre à jour ses voisins.', 'Pour un voisin v : la nouvelle distance est `d[x] + g[x][v]`. On la garde si v n’est pas encore dans d, ou si elle est plus petite.', 'Erreur classique : ne pas mettre à jour un lieu déjà atteint. Une route plus longue au départ peut être meilleure au total.'],
                     depart='g = «!aff»\nd = {"«!a»": 0}\ntraites = []\nwhile len(traites) < len(g):\n    # 1. choisir x\n\n    # 2. mettre à jour ses voisins\n\n    traites.append(x)\n\n# À compléter : le lieu le plus éloigné\n', bug=True, min=12, format='Un nom et un nombre, séparés par une espace', donnees=d9,
                     erreurs=[('g = «g»\nd = {"«!a»": 0}\nf = ["«!a»"]\nfor x in f:\n    for v in g[x]:\n        if v not in d:\n            d[v] = d[x] + g[x][v]\n            f.append(v)\nm = max(d, key=d.get)\nprint(m, d[m])', 'Vous ne mettez pas à jour les lieux déjà atteints, alors qu’un meilleur trajet peut exister.')],
                     apres='Edsger Dijkstra a inventé cet algorithme en 1956. Il est encore au cœur des GPS et des routeurs d’Internet.'),
            question('q10', '★ La route complète', '''<p>Il ne suffit pas de connaître la distance : il faut le <b>trajet</b>. Ajoutez un dictionnaire `origine` : quand x améliore la distance de v, notez `origine[v] = x`. Puis remontez depuis l’arrivée.</p><p>Affichez la liste des lieux du trajet le plus court de <b>«!a»</b> à <b>«!b»</b>.</p>''',
                     'g = «g»\nd = {"«!a»": 0}\norigine = {"«!a»": None}\ntraites = []\nwhile len(traites) < len(g):\n    mini = 10 ** 9\n    for lieu in d:\n        if lieu not in traites and d[lieu] < mini:\n            mini = d[lieu]\n            x = lieu\n    for v in g[x]:\n        if v not in d or d[x] + g[x][v] < d[v]:\n            d[v] = d[x] + g[x][v]\n            origine[v] = x\n    traites.append(x)\n\nchemin = []\nx = "«!b»"\nwhile x != None:\n    chemin = [x] + chemin\n    x = origine[x]\nprint(chemin)',
                     ['Reprenez le programme précédent. Une seule ligne s’ajoute dans la boucle.', 'La remontée est celle de la « chaîne de connaissances » du TP Réseaux sociaux 2.', 'Erreur classique : noter l’origine seulement à la première découverte. Elle doit changer à chaque amélioration.'],
                     depart='g = «!aff»\nd = {"«!a»": 0}\norigine = {"«!a»": None}\n# À compléter : Dijkstra, avec les origines\n\nchemin = []\nx = "«!b»"\nwhile x != None:\n    chemin = [x] + chemin\n    x = origine[x]\nprint(chemin)', bug=True, min=7, format='La liste affichée, avec ou sans les crochets', donnees=d10,
                     erreurs=[('g = «g»\no = {"«!a»": None}\nf = ["«!a»"]\nfor x in f:\n    for v in g[x]:\n        if v not in o:\n            o[v] = x\n            f.append(v)\nc = []\nx = "«!b»"\nwhile x != None:\n    c = [x] + c\n    x = o[x]\nprint(c)', 'Ce trajet a le moins d’<b>étapes</b>, mais pas le moins de kilomètres.')],
                     apres='Vous avez programmé un vrai calculateur d’itinéraire.'),
            question('q11', '★ Le tour de Gandalf', '''<p>Gandalf part de <b>«!a»</b>, visite chaque lieu une fois, et <b>revient</b> au départ. `permutations(liste)` donne tous les ordres possibles, sous forme de tuples.</p><p>Affichez la longueur du <b>meilleur</b> tour, puis celle du tour obtenu en allant toujours <b>au plus près</b>, retour compris.</p>''',
                     'from itertools import permutations\ng = «g»\na = "«!a»"\n\n' + LG + '''
autres = []
for lieu in g:
    if lieu != a:
        autres.append(lieu)

mini = 10 ** 9
for p in permutations(autres):
    l = longueur([a] + list(p) + [a])
    if l < mini:
        mini = l

t = [a]
while len(t) < len(g):
    proche = ""
    for lieu in g[t[-1]]:
        if lieu not in t and (proche == "" or g[t[-1]][lieu] < g[t[-1]][proche]):
            proche = lieu
    t.append(proche)
print(mini, longueur(t + [a]))''',
                     ['Première partie : essayez toutes les permutations des autres lieux, avec le départ ajouté au début et à la fin.', '`longueur([a] + list(p) + [a])` donne la longueur d’un tour. Seconde partie : reprenez la question 5.', 'Erreur classique : oublier le retour au point de départ.'],
                     depart='from itertools import permutations\ng = «!aff»\na = "«!a»"\n\n# À compléter : la fonction longueur(t)\n\n# À compléter : le meilleur tour\n\n# À compléter : le tour « au plus près »\n', min=9, format='Deux nombres, séparés par une espace', donnees=d11,
                     erreurs=[('from itertools import permutations\ng = «g»\na = "«!a»"\nf = lambda t: sum(g[x][y] for x, y in zip(t, t[1:]))\nt = [a]\nwhile len(t) < len(g): t.append(min((x for x in g if x not in t), key=g[t[-1]].get))\nprint(min(f([a, *p]) for p in permutations([x for x in g if x != a])), f(t))', 'Il manque le retour au point de départ.')],
                     apres='C’est le problème du <b>voyageur de commerce</b>. Avec 20 lieux, il y a plus de 10¹⁷ ordres possibles. On ne connaît aucune méthode à la fois exacte et rapide dans tous les cas.'),
            question('q12', '★ Tous les chemins', '''<p>Combien y a-t-il de trajets de <b>«!a»</b> à <b>«!b»</b>, sans passer deux fois au même endroit ? Une fonction <b>récursive</b> fait merveille : depuis un lieu, on explore chaque voisin qui n’est pas déjà dans le chemin.</p><p>Affichez le <b>nombre</b> de trajets, puis la longueur du plus <b>long</b>.</p>''',
                     'g = «g»\nlongueurs = []\n\ndef explorer(chemin, total):\n    ici = chemin[-1]\n    if ici == "«!b»":\n        longueurs.append(total)\n    else:\n        for v in g[ici]:\n            if v not in chemin:\n                explorer(chemin + [v], total + g[ici][v])\n\nexplorer(["«!a»"], 0)\nprint(len(longueurs), max(longueurs))',
                     ['Cas simple : le chemin est arrivé. On note sa longueur, et on ne va pas plus loin.', 'Sinon, pour chaque voisin v absent du chemin : `explorer(chemin + [v], total + g[ici][v])`.', 'Erreur classique : utiliser `chemin.append(v)`. La liste serait partagée entre toutes les explorations.'],
                     depart='g = «!aff»\nlongueurs = []\n\ndef explorer(chemin, total):\n    ici = chemin[-1]\n    # À compléter\n\nexplorer(["«!a»"], 0)\nprint(len(longueurs), max(longueurs))', bug=True, min=8, format='Deux nombres, séparés par une espace', donnees=d12,
                     erreurs=[('g = «g»\nl = []\ndef e(c, t):\n    if c[-1] == "«!b»": l.append(t)\n    else:\n        for v in g[c[-1]]:\n            if v not in c: e(c + [v], t + g[c[-1]][v])\ne(["«!a»"], 0)\nprint(len(l), min(l))', 'Le nombre est juste, mais c’est la longueur du plus court.')],
                     apres='Cette exploration avec retour en arrière sert aussi à résoudre un labyrinthe ou un sudoku.'),
        ]),
    ],
    cours=[
        cours('pondere', 'Le graphe pondéré', '''<pre>g = {"Bree": {"Moria": 40, "Edoras": 75},
     "Moria": {"Bree": 40},
     "Edoras": {"Bree": 75}}</pre><table><thead><tr><th>Écriture</th><th>Sens</th></tr></thead><tbody><tr><td>`g["Bree"]`</td><td>les voisins de Bree, avec leurs distances</td></tr><tr><td>`g["Bree"]["Moria"]`</td><td>la distance de Bree à Moria</td></tr><tr><td>`"Moria" in g["Bree"]`</td><td>la route existe-t-elle ?</td></tr></tbody></table>'''),
        cours('longueur', 'La longueur d’un trajet', '<pre>' + LG + '</pre><p>Un trajet de n étapes compte n − 1 tronçons.</p>'),
        cours('choix', 'Plus court ou plus rapide ?', '''<p>La durée d’un tronçon est sa distance divisée par la vitesse. Un détour par l’autoroute peut être plus long en kilomètres, et plus court en temps.</p><div class="retain"><b>À retenir.</b> Le « meilleur » itinéraire dépend du critère choisi : distance, durée, prix, pollution…</div>'''),
        cours('trace', 'Ce que dit une trace', '''<ul><li>La <b>vitesse</b> entre deux points, donc le moyen de transport.</li><li>Les <b>pauses</b>, donc les lieux visités.</li><li>Le lieu où l’on passe ses <b>nuits</b>, donc le domicile.</li></ul><p>On peut refuser la localisation à une application, ou ne l’autoriser que pendant son utilisation.</p>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Algorithme glouton</b> : il fait à chaque étape le meilleur choix immédiat.</li><li><b>Dijkstra</b> : il calcule les plus courts trajets depuis un départ, quand toutes les distances sont positives.</li><li><b>Voyageur de commerce</b> : trouver le meilleur tour. Le nombre de possibilités explose.</li><li><b>Retour en arrière</b> : une exploration récursive de toutes les solutions.</li></ul>'''),
    ],
    quiz=[
        quiz('`g = {"A": {"B": 7}, "B": {"A": 7}}`. Que vaut `g["A"]["B"]` ?', ['"B"', '7', '{"B": 7}', 'Une erreur'], 1, 'D’abord le dictionnaire de A, puis la valeur associée à B.'),
        quiz('Un trajet comporte 6 étapes. Combien a-t-il de tronçons ?', ['5', '6', '7', '12'], 0, 'Un de moins que le nombre d’étapes.'),
        quiz('12 km à 4 km/h durent…', ['48 h', '3 h', '8 h', '20 min'], 1, 'Durée = distance ÷ vitesse.'),
        quiz('Le trajet le plus court est-il toujours le plus rapide ?', ['Oui', 'Non, cela dépend des vitesses', 'Seulement la nuit', 'Seulement à pied'], 1, 'Une route plus longue peut être bien plus rapide.'),
        quiz('Une stratégie gloutonne…', ['essaie toutes les solutions', 'fait le meilleur choix immédiat', 'trouve toujours la meilleure solution', 'choisit au hasard'], 1, 'Elle est rapide, mais pas toujours la meilleure.'),
        quiz('Entre 10 h 00 et 10 h 30, on parcourt 3 km. Quelle est la vitesse ?', ['3 km/h', '6 km/h', '0,1 km/h', '90 km/h'], 1, '3 km en une demi-heure, donc 6 km en une heure.'),
        quiz('Quelle condition décrit la nuit, de 22 h à 6 h ?', ['`h >= 22 and h < 6`', '`h >= 22 or h < 6`', '`h > 6 and h < 22`', '`h == 22`'], 1, 'Une heure ne peut pas vérifier les deux conditions à la fois.'),
        quiz('Une trace GPS sans nom…', ['ne révèle rien', 'peut révéler le domicile', 'est toujours fausse', 'est interdite'], 1, 'Le lieu des nuits suffit souvent à identifier une personne.'),
        quiz('★ Dijkstra choisit à chaque étape…', ['le lieu non traité le plus proche du départ', 'un lieu au hasard', 'le lieu le plus éloigné', 'le premier lieu de la liste'], 0, 'Sa distance est alors définitive.'),
    ])
