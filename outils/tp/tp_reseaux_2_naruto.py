from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="La nuit, une rumeur se propage de toit en toit sous la pleine lune">' + ciel('#1f2450', '#6a5a9c') + '''
<circle cx="760" cy="50" r="34" fill="#fff2c9"/><g fill="#fff"><circle cx="80" cy="30" r="1.8"/><circle cx="180" cy="52" r="1.5"/><circle cx="300" cy="22" r="1.8"/><circle cx="420" cy="42" r="1.4"/><circle cx="560" cy="20" r="1.8"/><circle cx="650" cy="58" r="1.5"/><circle cx="890" cy="28" r="1.8"/></g>
<path d="M0 128h960v42H0z" fill="#171a38"/>
<g fill="#2b2f5c"><path d="M30 108h110v62H30zM220 116h110v54H220zM420 104h120v66H420zM630 114h110v56H630zM820 104h110v66H820z"/></g>
<g fill="#8e3b46"><path d="M16 110q69-36 138 0zM206 118q69-34 138 0zM404 106q76-38 152 0zM616 116q69-34 138 0zM806 106q69-36 138 0z"/></g>
<g fill="#ffd66b"><path d="M50 124h18v16H50zM98 124h18v16H98zM246 130h18v16h-18zM446 120h20v18h-20zM494 120h20v18h-20zM656 128h18v16h-18zM842 120h18v16h-18zM890 120h18v16h-18z"/></g>
<g><path d="M78 92l8-30h14l8 30z" fill="#f07c24"/><circle cx="93" cy="54" r="13" fill="#ffd9ae"/><path d="M79 52l3-16 7 6 5-10 6 10 7-6 2 16z" fill="#ffd23c"/><path d="M80 50h27v5H80z" fill="#20345e"/></g>
<g fill="none" stroke="#ffcf5a" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="2 9"><path d="M116 60Q190 20 268 84"/><path d="M290 84Q380 30 470 72"/><path d="M492 72Q590 32 680 84"/><path d="M704 82Q790 40 872 72"/></g>
<g fill="#fff"><path d="M176 20h42a8 8 0 0 1 8 8v12a8 8 0 0 1-8 8h-28l-10 9v-9h-4a8 8 0 0 1-8-8V28a8 8 0 0 1 8-8zM366 22h42a8 8 0 0 1 8 8v12a8 8 0 0 1-8 8h-28l-10 9v-9h-4a8 8 0 0 1-8-8V30a8 8 0 0 1 8-8zM572 22h42a8 8 0 0 1 8 8v12a8 8 0 0 1-8 8h-28l-10 9v-9h-4a8 8 0 0 1-8-8V30a8 8 0 0 1 8-8z"/></g><g font-family="system-ui,sans-serif" font-size="18" font-weight="800" fill="#c0392b" text-anchor="middle"><text x="197" y="41">!</text><text x="387" y="43">!!</text><text x="593" y="43">!!!</text></g></svg>'''

GENS = ['Naruto', 'Sasuke', 'Sakura', 'Kakashi', 'Hinata', 'Shikamaru', 'Ino', 'Choji', 'Kiba', 'Shino', 'Neji', 'Lee', 'Tenten', 'Gaara', 'Temari']

def graphe(r, n, m, noms=None):
    g = noms or r.sample(GENS, n); l = [(g[i], r.choice(g[max(0, i - 4):i])) for i in range(1, n)]
    while len(l) < m:
        a, b = r.sample(g, 2)
        if (a, b) not in l and (b, a) not in l: l.append((a, b))
    r.shuffle(l); d = {x: [] for x in g}
    for a, b in l: d[a].append(b); d[b].append(a)
    return d
def aff(d): return '{\n    ' + ',\n    '.join(f'{k!r}: {v!r}' for k, v in d.items()) + '\n}'
def affl(l): return '[\n    ' + ',\n    '.join(map(repr, l)) + '\n]'
def dist(g, x):
    d = {x: 0}; f = [x]
    for a in f:
        for b in g[a]:
            if b not in d: d[b] = d[a] + 1; f.append(b)
    return d
def nchem(g, a, b):
    d = dist(g, a); n = {a: 1}
    for x in sorted(d, key=d.get):
        if x != a: n[x] = sum(n[y] for y in g[x] if d[y] == d[x] - 1)
    return d[b], n[b]

def d1(r):
    g = graphe(r, 5, 6, list('ABCDE')); return dict(g=g, aff=aff(g))
def d2(r):
    while True:
        g = graphe(r, 9, 11); x = r.choice(list(g)); d = dist(g, x); k = [a for a in d if d[a] == 2]
        if 2 <= len(k) <= 4 and len(g[x]) > 1: return dict(g=g, aff=aff(g), x=x)
def d3(r):
    while True:
        g = graphe(r, 10, 18); x = r.choice(list(g)); c = sorted(len(set(g[x]) & set(g[a])) for a in g if a != x and a not in g[x])
        if len(c) > 2 and c[-1] > c[-2] and c[-1] > 1: return dict(g=g, aff=aff(g), x=x)
def d4(r):
    while True:
        g = graphe(r, 12, 14); x = r.choice(list(g)); m = max(dist(g, x).values())
        if 3 <= m <= 5: return dict(g=g, aff=aff(g), x=x)
def d5(r):
    while True:
        g = graphe(r, 11, 12); x = r.choice(list(g)); c = r.sample([a for a in g if a != x], 2); inf = [x]
        for a in inf:
            if a not in c: inf += [b for b in g[a] if b not in inf]
        e = [a for a in g if a not in inf]
        if 2 <= len(e) <= 4: return dict(g=g, aff=aff(g), x=x, c=c)
def d6(r):
    while True:
        a = r.sample(GENS, 4); l = [dict(id=i, auteur=r.choice(GENS), likes=r.randint(0, 60), com=r.randint(0, 15), part=r.randint(0, 8)) for i in range(1, 9)]
        s = lambda p: p['likes'] + 3 * p['com'] + 5 * p['part'] + (30 if p['auteur'] in a else 0)
        v = sorted(map(s, l), reverse=True); q = lambda f: [p['id'] for p in sorted(l, key=f, reverse=True)][:3]
        if len(set(v)) == 8 and q(s) != q(lambda p: s(p) - (30 if p['auteur'] in a else 0)) and q(s) != q(lambda p: p['likes']): return dict(l=l, aff=affl(l), a=a)
def d7(r):
    T = ['combat', 'cuisine', 'nature', 'musique']
    while True:
        g = {t: r.randint(4, 6) for t in T}; l = [r.choice(T) for _ in range(20)]; h = dict(g); n = 0
        for t in l:
            if h[t] >= 5: h[t] += 1; n += 1
            else: h[t] -= 1
        k = sum(v >= 5 for v in h.values())
        if 0 < k < 4: return dict(g=g, l=l)
def d8(r):
    c = ['manga', 'sport', 'musique', 'cuisine']
    while True:
        l = [dict(nom=n, age=r.randint(13, 40), gouts=r.sample(c, 2), minutes=10 * r.randint(2, 15)) for n in r.sample(GENS, 11)]; a = r.randint(14, 18); b = a + r.randint(9, 14); t = r.choice(c)
        k = [p for p in l if a <= p['age'] <= b and t in p['gouts']]
        if 3 <= len(k) <= 6 and any(p['age'] in (a, b) for p in k): return dict(l=l, aff=affl(l), a=a, b=b, t=t, p=r.choice([3, 4, 6]))
def d9(r):
    while True:
        g = graphe(r, 12, 14); a, b = r.sample(list(g), 2); d, n = nchem(g, a, b)
        if d >= 4 and n == 1: return dict(g=g, aff=aff(g), a=a, b=b)
def d10(r):
    n = r.sample(GENS, 13); t = r.choice([(6, 4, 2, 1), (5, 4, 3, 1), (7, 3, 2, 1), (6, 3, 3, 1), (5, 5, 2, 1), (8, 2, 2, 1), (4, 4, 3, 2), (7, 4, 1, 1), (6, 5, 1, 1), (5, 3, 3, 2)]); g = {}; i = 0
    for k in t: g.update(graphe(r, k, min(k * (k - 1) // 2, k), n[i:i + k])); i += k
    l = list(g); r.shuffle(l); g = {x: g[x] for x in l}; return dict(g=g, aff=aff(g))
def d11(r):
    while True:
        g = graphe(r, 11, 14); s = {x: sum(dist(g, x).values()) for x in g}; v = sorted(s.values()); m = min(s, key=s.get)
        if v[0] < v[1] and len(g[m]) < max(map(len, g.values())): return dict(g=g, aff=aff(g))
def d12(r):
    while True:
        n = r.sample(GENS, 7); g = {x: r.sample([y for y in n if y != x], r.randint(1, 3)) for x in n}; s = {x: 1 / 7 for x in n}
        for _ in range(50):
            t = {x: .15 / 7 for x in n}
            for x in n:
                for y in g[x]: t[y] += .85 * s[x] / len(g[x])
            s = t
        v = sorted(s.values()); m = max(s, key=s.get); ab = {x: sum(x in g[y] for y in n) for x in n}
        if v[-1] - v[-2] > .01 and abs((v[-1] * 100) % 1 - .5) > .05 and ab[m] < max(ab.values()): return dict(g=g, aff=aff(g))

TP = dict(
    numero=2, label='TP Réseaux sociaux 2', titre='La rumeur du village', univers='Naruto', court='TPR2',
    desc='TP de Python en ligne pour la seconde, dans l’univers de Naruto : recommander des amis, simuler une rumeur et programmer un fil d’actualité, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Une fausse nouvelle circule dans le village : « Ichiraku ferme définitivement ! » Combien de temps faut-il pour que tout le monde la reçoive ? Qui peut l’arrêter ? Vous allez <b>simuler</b> sa propagation, puis programmer ce qui fait tourner un réseau social : les recommandations, le fil d’actualité et la publicité ciblée. Les notions viennent de l’atelier <a href="activite_snt_reseaux_sociaux.html">Réseaux sociaux</a>.</p>',
    notions=['Les <b>boucles imbriquées</b> sur un graphe', 'Recommander un compte selon les amis communs', '<b>Simuler</b> une propagation, étape par étape', 'Programmer un score et un fil d’actualité', 'Estimer une audience et un revenu publicitaire'],
    acquis=['graphe en dictionnaire de listes', 'boucle `while`', 'tri avec `key`', 'filtres et fonctions'],
    parties=[
        dict(t='Les amis de mes amis', blocs=[
            lecon('Une boucle dans une boucle', '<p>Pour examiner tous les liens, il faut deux boucles : l’une sur les comptes, l’autre sur les amis de chacun. La boucle <b>intérieure</b> recommence entièrement à chaque tour de la boucle extérieure.</p>',
                  'g = {"Lee": ["Neji", "Tenten"],\n     "Neji": ["Lee"],\n     "Tenten": ["Lee"]}\nfor a in g:\n    for b in g[a]:\n        print(a, "→", b)', 'Lee → Neji\nLee → Tenten\nNeji → Lee\nTenten → Lee'),
            question('q1', 'Dérouler les boucles', '''<p>Ici, les comptes sont désignés par des lettres. `a < b` est vrai si a vient avant b dans l’alphabet. <b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'g = «g»\ns = ""\nfor a in g:\n    for b in g[a]:\n        if a < b:\n            s = s + a + b + " "\nprint(s)',
                     ['Commencez par a = A, et parcourez toute sa liste avant de passer à B.', 'On n’ajoute le couple que si a vient avant b : « BA » est donc écarté, puisque « AB » a déjà été ajouté.', 'Erreur classique : oublier la condition, et noter chaque lien deux fois.'],
                     depart='g = «!aff»\ns = ""\nfor a in g:\n    for b in g[a]:\n        if a < b:\n            s = s + a + b + " "\nprint(s)', mode='tete', min=4, format='Des couples de lettres, séparés par des espaces', donnees=d1,
                     erreurs=[('g = «g»\nprint(*[a + b for a in g for b in g[a]])', 'Vous avez oublié la condition : chaque lien apparaît deux fois.'), ('g = «g»\nprint(*sorted(a + b for a in g for b in g[a] if a < b))', 'Les couples sont justes, mais pas leur ordre. Suivez l’ordre de chaque liste, sans la trier.')],
                     apres='La condition `a < b` est une astuce classique pour ne voir chaque lien qu’une seule fois.'),
            question('q2', 'Peut-être les connaissez-vous ?', '''<p>Affichez la liste des <b>amis d’amis</b> de <b>«!x»</b>, sans doublon, sans «!x» lui-même, et sans ceux qui sont déjà ses amis. Gardez l’ordre dans lequel on les rencontre.</p>''',
                     'g = «g»\nmoi = "«!x»"\nl = []\nfor ami in g[moi]:\n    for x in g[ami]:\n        if x != moi and x not in g[moi] and x not in l:\n            l.append(x)\nprint(l)',
                     ['Première boucle : les amis de «!x». Seconde boucle : les amis de chacun d’eux.', 'Trois conditions à relier par `and` : ce n’est pas moi, ce n’est pas déjà mon ami, il n’est pas encore dans la liste.', 'Erreur classique : oublier que «!x» figure dans la liste de chacun de ses amis.'],
                     depart='g = «!aff»\nmoi = "«!x»"\nl = []\nfor ami in g[moi]:\n    # À compléter\n    ...\nprint(l)', min=6, format='La liste affichée, avec ou sans les crochets', donnees=d2,
                     erreurs=[('g = «g»\nl = []\nfor a in g["«!x»"]:\n    for x in g[a]:\n        if x not in l: l.append(x)\nprint(l)', 'Retirez «!x» lui-même, et ceux qui sont déjà ses amis.'), ('g = «g»\nl = []\nfor a in g["«!x»"]:\n    for x in g[a]:\n        if x != "«!x»" and x not in l: l.append(x)\nprint(l)', 'Certains sont déjà des amis de «!x». Il faut les écarter.')],
                     apres='Ces comptes sont à <b>distance 2</b> dans le graphe.'),
            question('q3', 'La meilleure suggestion', '''<p>Le réseau suggère en premier le compte qui a le plus d’<b>amis communs</b> avec vous. Parmi les ninjas qui ne sont pas encore amis avec <b>«!x»</b>, affichez la meilleure suggestion, puis le nombre d’amis communs.</p>''',
                     'g = «g»\nmoi = "«!x»"\nmeilleur = ""\nmaxi = -1\nfor nom in g:\n    if nom != moi and nom not in g[moi]:\n        n = 0\n        for ami in g[nom]:\n            if ami in g[moi]:\n                n = n + 1\n        if n > maxi:\n            maxi = n\n            meilleur = nom\nprint(meilleur, maxi)',
                     ['Pour chaque candidat : comptez les amis communs, puis comparez au champion provisoire.', 'Le compteur `n` repart de 0 pour chaque candidat. La comparaison se fait après la boucle intérieure.', 'Erreur classique : oublier d’écarter «!x» et ses amis actuels.'],
                     depart='g = «!aff»\nmoi = "«!x»"\nmeilleur = ""\nmaxi = -1\nfor nom in g:\n    if nom != moi and nom not in g[moi]:\n        n = 0\n        # À compléter\n\nprint(meilleur, maxi)', min=8, format='Un nom et un nombre, séparés par une espace', donnees=d3,
                     erreurs=[('g = «g»\ns = set(g["«!x»"])\nm = max((x for x in g if x != "«!x»"), key=lambda x: len(s & set(g[x])))\nprint(m, len(s & set(g[m])))', 'Ce compte est déjà un ami de «!x». Écartez ses amis actuels.'), ('g = «g»\ns = set(g["«!x»"])\nm = max((x for x in g if x != "«!x»" and x not in s), key=lambda x: len(g[x]))\nprint(m, len(g[m]))', 'C’est le candidat le plus populaire. On veut le plus d’amis <b>communs</b>.')],
                     apres='Les vraies plateformes ajoutent d’autres indices : lieux, carnets d’adresses, centres d’intérêt…'),
        ]),
        dict(t='La rumeur', blocs=[
            lecon('Simuler par étapes', '<p>À chaque étape, tous ceux qui viennent d’apprendre la rumeur la répètent à leurs amis. On garde deux listes : `informes`, tous ceux qui savent, et `nouveaux`, ceux qui viennent d’apprendre. Quand `nouveaux` est vide, c’est terminé.</p>',
                  'g = {"Lee": ["Neji"], "Neji": ["Lee", "Ino"], "Ino": ["Neji"]}\ninformes = ["Lee"]\nnouveaux = ["Lee"]\nsuivants = []\nfor a in nouveaux:\n    for b in g[a]:\n        if b not in informes:\n            informes.append(b)\n            suivants.append(b)\nnouveaux = suivants\nprint(informes, nouveaux)', "['Lee', 'Neji'] ['Neji']"),
            question('q4', 'La vague', '''<p>La rumeur part de <b>«!x»</b>. À l’étape 0, une seule personne est informée. Affichez, sous forme de liste, le nombre total de personnes informées à l’étape 0, puis 1, puis 2, etc., jusqu’à la dernière étape où quelqu’un apprend la rumeur.</p><p>L’exemple de la leçon donnerait `[1, 2, 3]`.</p>''',
                     'g = «g»\ninformes = ["«!x»"]\nnouveaux = ["«!x»"]\nbilan = []\nwhile len(nouveaux) > 0:\n    bilan.append(len(informes))\n    suivants = []\n    for a in nouveaux:\n        for b in g[a]:\n            if b not in informes:\n                informes.append(b)\n                suivants.append(b)\n    nouveaux = suivants\nprint(bilan)',
                     ['Reprenez le code de la leçon, et placez-le dans une boucle `while`.', 'À chaque tour : notez `len(informes)` dans le bilan, préparez une liste `suivants` vide, faites les deux boucles, puis remplacez `nouveaux`.', 'Erreur classique : oublier `nouveaux = suivants`. La boucle ne s’arrêterait jamais.'],
                     depart='g = «!aff»\ninformes = ["«!x»"]\nnouveaux = ["«!x»"]\nbilan = []\nwhile len(nouveaux) > 0:\n    bilan.append(len(informes))\n    # À compléter\n\n    nouveaux = []     # à remplacer\nprint(bilan)', min=9, format='La liste affichée, avec ou sans les crochets', donnees=d4,
                     erreurs=[('g = «g»\ni = ["«!x»"]\nn = i[:]\nb = []\nwhile n:\n    b.append(len(n))\n    s = []\n    for x in n:\n        for y in g[x]:\n            if y not in i:\n                i.append(y)\n                s.append(y)\n    n = s\nprint(b)', 'Ce sont les <b>nouveaux</b> informés à chaque étape. On veut le total : `len(informes)`.')],
                     apres='La courbe monte lentement, puis très vite, puis se stabilise. C’est aussi la forme d’une épidémie.'),
            question('q5', 'Les vérificateurs', '''<p>Deux ninjas, <b>«!c»</b>, vérifient leurs sources. Ils reçoivent la rumeur, mais ne la <b>répètent pas</b>. Elle part toujours de <b>«!x»</b>.</p><p>Affichez la liste des ninjas qui ne la recevront <b>jamais</b>, dans l’ordre du dictionnaire.</p>''',
                     'g = «g»\nverif = «c»\ninformes = ["«!x»"]\nnouveaux = ["«!x»"]\nwhile len(nouveaux) > 0:\n    suivants = []\n    for a in nouveaux:\n        if a not in verif:\n            for b in g[a]:\n                if b not in informes:\n                    informes.append(b)\n                    suivants.append(b)\n    nouveaux = suivants\n\nepargnes = []\nfor nom in g:\n    if nom not in informes:\n        epargnes.append(nom)\nprint(epargnes)',
                     ['Reprenez la simulation. Une seule condition est à ajouter.', 'Avant de parcourir les amis de a, vérifiez que `a not in verif`.', 'Erreur classique : empêcher les vérificateurs de <b>recevoir</b> la rumeur. Ils la reçoivent, donc ils ne sont pas épargnés.'],
                     depart='g = «!aff»\nverif = «c»\ninformes = ["«!x»"]\nnouveaux = ["«!x»"]\n# 1. simuler\n\n# 2. chercher qui n’est pas informé\nepargnes = []\n\nprint(epargnes)', min=8, format='La liste affichée, avec ou sans les crochets', donnees=d5,
                     erreurs=[('g = «g»\ni = ["«!x»"]\nfor a in i:\n    for b in g[a]:\n        if b not in i and b not in «c»: i.append(b)\nprint([n for n in g if n not in i])', 'Les vérificateurs reçoivent la rumeur : ils ne font pas partie des épargnés.')],
                     apres='Deux personnes attentives, bien placées, suffisent à protéger tout un groupe. Avant de partager, vérifiez : qui parle, quand, avec quelles preuves ?'),
        ]),
        dict(t='Dans la tête du réseau', blocs=[
            question('q6', 'Le fil d’actualité', '''<p>Une plateforme classe les publications selon un <b>score</b> : 1 point par « j’aime », 3 par commentaire, 5 par partage, et <b>30 points de plus</b> si l’auteur est un ami. Affichez les numéros (`id`) des <b>trois</b> premières publications du fil.</p>''',
                     'pubs = «l»\namis = «a»\n\ndef score(p):\n    s = p["likes"] + 3 * p["com"] + 5 * p["part"]\n    if p["auteur"] in amis:\n        s = s + 30\n    return s\n\nfil = sorted(pubs, key=score, reverse=True)\nprint(fil[0]["id"], fil[1]["id"], fil[2]["id"])',
                     ['Écrivez une fonction `score(p)`, puis utilisez-la pour trier, comme au TP Données 2.', 'Dans la fonction : calculez la somme, puis ajoutez 30 si `p["auteur"] in amis`.', 'Erreur classique : oublier `reverse=True`. Les publications les moins appréciées seraient en tête.'],
                     depart='pubs = «!aff»\namis = «a»\n\ndef score(p):\n    s = 0\n    # À compléter\n\n    return s\n\n# À compléter : trier, puis afficher trois numéros\n', min=7, format='Trois numéros, séparés par des espaces', donnees=d6,
                     erreurs=[('t = sorted(«l», key=lambda p: -(p["likes"] + 3 * p["com"] + 5 * p["part"]))\nprint(*[p["id"] for p in t[:3]])', 'Vous avez oublié le bonus des amis.'), ('t = sorted(«l», key=lambda p: -p["likes"])\nprint(*[p["id"] for p in t[:3]])', 'Vous n’avez compté que les « j’aime ».'), ('a = «a»\nt = sorted(«l», key=lambda p: p["likes"] + 3 * p["com"] + 5 * p["part"] + 30 * (p["auteur"] in a))\nprint(*[p["id"] for p in t[:3]])', 'Ce sont les trois derniers : triez dans l’ordre décroissant.')],
                     apres='Ce sont les concepteurs qui choisissent les coefficients. Donner beaucoup de poids aux commentaires met en avant ce qui fait réagir, pas forcément ce qui est vrai.'),
            question('q7', 'La bulle', '''<p>L’algorithme attribue une note à chaque thème. Pour chaque publication, dans l’ordre :</p><ul><li>si la note de son thème est <b>supérieure ou égale à 5</b>, elle est montrée, et la note <b>augmente</b> de 1 ;</li><li>sinon, elle est cachée, et la note <b>diminue</b> de 1.</li></ul><p>Affichez le nombre de publications <b>montrées</b>, puis la liste des thèmes qui ont encore une note d’au moins 5, dans l’ordre du dictionnaire.</p>''',
                     'notes = «g»\npubs = «l»\nvues = 0\nfor t in pubs:\n    if notes[t] >= 5:\n        vues = vues + 1\n        notes[t] = notes[t] + 1\n    else:\n        notes[t] = notes[t] - 1\n\nrestants = []\nfor t in notes:\n    if notes[t] >= 5:\n        restants.append(t)\nprint(vues, restants)',
                     ['`pubs` est une liste de thèmes. Pour chacun, lisez et modifiez `notes[t]`.', 'Un `if … else` dans la première boucle. Ensuite, une seconde boucle sur les thèmes.', 'Erreur classique : écrire `> 5`. Une note de 5 suffit.'],
                     depart='notes = «g»\npubs = «l»\nvues = 0\n# À compléter\n', min=7, format='Un nombre puis une liste', donnees=d7,
                     erreurs=[('n = «g»\nv = 0\nfor t in «l»:\n    if n[t] > 5:\n        v += 1\n        n[t] += 1\n    else: n[t] -= 1\nprint(v, [t for t in n if n[t] > 5])', 'Une note de 5 suffit : la condition est `>= 5`.')],
                     apres='Au départ, presque rien ne distingue les thèmes. À la fin, certains ont disparu. C’est une <b>bulle de filtres</b> : on ne voit plus que ce que l’on aimait déjà.'),
            question('q8', 'Combien vaut votre attention ?', '''<p>Un vendeur veut toucher les comptes de <b>«a» à «b» ans</b> (inclus) qui aiment le thème <b>«!t»</b>. Un compte voit <b>une publicité toutes les 5 minutes</b>. Le vendeur paie <b>«p» ryôs pour 1 000 affichages</b>.</p><p>Affichez la taille de l’<b>audience</b>, puis le <b>revenu</b> de la plateforme pour <b>100 jours</b>, arrondi à une décimale. `minutes` est le temps passé chaque jour.</p>''',
                     'comptes = «l»\naudience = 0\naffichages = 0\nfor c in comptes:\n    if «a» <= c["age"] <= «b» and "«!t»" in c["gouts"]:\n        audience = audience + 1\n        affichages = affichages + c["minutes"] // 5\nrevenu = affichages * 100 / 1000 * «p»\nprint(audience, round(revenu, 1))',
                     ['D’abord le filtre : l’âge <b>et</b> le goût. Affichez les noms retenus pour vérifier.', 'Chaque compte retenu voit `c["minutes"] // 5` publicités par jour. Ajoutez-les, puis multipliez par 100 jours.', 'Erreur classique : compter le prix pour <b>un</b> affichage. Il est donné pour 1 000.'],
                     depart='comptes = «!aff»\naudience = 0\naffichages = 0      # par jour\n# À compléter\n', min=9, format='Deux nombres, séparés par une espace. Exemple : 4 23.2', donnees=d8,
                     erreurs=[('l = [c for c in «l» if «a» <= c["age"] <= «b»]\nprint(len(l), round(sum(c["minutes"] // 5 for c in l) * 100 / 1000 * «p», 1))', 'Vous avez oublié le centre d’intérêt.'), ('l = [c for c in «l» if «a» < c["age"] < «b» and "«!t»" in c["gouts"]]\nprint(len(l), round(sum(c["minutes"] // 5 for c in l) * 100 / 1000 * «p», 1))', 'Les âges limites sont inclus : utilisez `<=`.'), ('l = [c for c in «l» if «a» <= c["age"] <= «b» and "«!t»" in c["gouts"]]\nprint(len(l), round(sum(c["minutes"] // 5 for c in l) / 1000 * «p», 1))', 'C’est le revenu d’une seule journée. Il en faut 100.')],
                     apres='Le service est gratuit, parce que votre temps et vos données sont ce que l’on vend. Plus vous restez, plus la plateforme gagne.'),
        ]),
        dict(t='Techniques interdites', plus=True, blocs=[
            question('q9', '★ La chaîne de connaissances', '''<p>«!a» veut joindre «!b» en passant d’ami en ami, par le chemin le plus <b>court</b>. Pendant la propagation, notez pour chaque ninja <b>qui l’a informé</b>, dans un dictionnaire `origine`. Il suffit ensuite de remonter depuis «!b».</p><p>Affichez la chaîne complète, de «!a» à «!b», sous forme de liste. Il n’y a qu’un seul chemin le plus court.</p>''',
                     'g = «g»\norigine = {"«!a»": None}\nfile = ["«!a»"]\nfor a in file:\n    for b in g[a]:\n        if b not in origine:\n            origine[b] = a\n            file.append(b)\n\nchemin = []\nx = "«!b»"\nwhile x != None:\n    chemin = [x] + chemin\n    x = origine[x]\nprint(chemin)',
                     ['Le dictionnaire `origine` remplace la liste `informes` : un ninja informé est une clé de ce dictionnaire.', 'Quand a informe b : `origine[b] = a`. Pour remonter : `x = origine[x]`, jusqu’au départ.', 'Erreur classique : afficher le chemin à l’envers. Ajoutez chaque nom au <b>début</b> : `chemin = [x] + chemin`.'],
                     depart='g = «!aff»\norigine = {"«!a»": None}\nfile = ["«!a»"]\nfor a in file:      # la liste s’allonge pendant le parcours\n    # À compléter\n    ...\n\nchemin = []\nx = "«!b»"\n# À compléter : remonter jusqu’au départ\n\nprint(chemin)', min=8, format='La liste affichée, avec ou sans les crochets', donnees=d9,
                     erreurs=[('g = «g»\no = {"«!a»": None}\nf = ["«!a»"]\nfor a in f:\n    for b in g[a]:\n        if b not in o:\n            o[b] = a\n            f.append(b)\nc = []\nx = "«!b»"\nwhile x != None:\n    c.append(x)\n    x = o[x]\nprint(c)', 'Le chemin est juste, mais à l’envers.')],
                     apres='En 1967, le psychologue Stanley Milgram a étudié ces chaînes avec des lettres. On parle depuis des « six degrés de séparation ».'),
            question('q10', '★ Les clans séparés', '''<p>Ce réseau est formé de plusieurs <b>groupes</b> sans aucun lien entre eux. La fonction <b>récursive</b> `explorer(nom)` marque un compte comme vu, puis explore chacun de ses amis non vus.</p><p>Affichez la taille de chaque groupe, du plus grand au plus petit, sous forme de liste.</p>''',
                     'g = «g»\nvus = []\n\ndef explorer(nom):\n    vus.append(nom)\n    for ami in g[nom]:\n        if ami not in vus:\n            explorer(ami)\n\ntailles = []\nfor nom in g:\n    if nom not in vus:\n        avant = len(vus)\n        explorer(nom)\n        tailles.append(len(vus) - avant)\nprint(sorted(tailles, reverse=True))',
                     ['Une exploration découvre tout un groupe. Lancez-en une nouvelle depuis chaque compte pas encore vu.', 'La taille d’un groupe est l’augmentation de `len(vus)` pendant l’exploration.', 'Erreur classique : explorer sans vérifier que l’ami n’a pas été vu. L’exploration tournerait en rond.'],
                     depart='g = «!aff»\nvus = []\n\ndef explorer(nom):\n    vus.append(nom)\n    # À compléter\n\ntailles = []\n# À compléter\n\nprint(sorted(tailles, reverse=True))', min=8, format='La liste affichée, avec ou sans les crochets', donnees=d10,
                     apres='C’est un <b>parcours en profondeur</b>. Les groupes s’appellent les <b>composantes connexes</b> du graphe.'),
            question('q11', '★ Le meilleur point de départ', '''<p>Le Hokage veut diffuser une <b>vraie</b> information le plus vite possible. À quel ninja la confier en premier ? Celui pour qui la <b>somme des distances</b> à tous les autres est la plus petite.</p><p>Affichez son nom, puis cette somme.</p>''',
                     'g = «g»\n\ndef somme(depart):\n    d = {depart: 0}\n    file = [depart]\n    for a in file:\n        for b in g[a]:\n            if b not in d:\n                d[b] = d[a] + 1\n                file.append(b)\n    return sum(d.values())\n\nmeilleur = ""\nmini = 10 ** 9\nfor nom in g:\n    if somme(nom) < mini:\n        mini = somme(nom)\n        meilleur = nom\nprint(meilleur, mini)',
                     ['Écrivez d’abord une fonction qui calcule la somme des distances depuis un compte donné.', 'Dans la propagation, `d[b] = d[a] + 1` donne la distance. Cherchez ensuite le minimum sur tous les comptes.', 'Erreur classique : choisir le ninja qui a le plus d’amis. Ce n’est pas toujours le mieux placé, et ce n’est pas le cas ici.'],
                     depart='g = «!aff»\n\ndef somme(depart):\n    d = {depart: 0}\n    file = [depart]\n    # À compléter\n\n    return sum(d.values())\n\n# À compléter : chercher le minimum\n', min=8, format='Un nom et un nombre, séparés par une espace', donnees=d11,
                     erreurs=[('g = «g»\ndef s(x):\n    d = {x: 0}\n    f = [x]\n    for a in f:\n        for b in g[a]:\n            if b not in d:\n                d[b] = d[a] + 1\n                f.append(b)\n    return sum(d.values())\nm = max(g, key=lambda x: len(g[x]))\nprint(m, s(m))', 'C’est le ninja le plus populaire, mais pas le mieux placé.')],
                     apres='Cette mesure est la <b>centralité de proximité</b>. Elle sert aussi à placer une caserne ou un entrepôt.'),
            question('q12', '★ La vraie influence', '''<p>Ce graphe est orienté : `suit[a]` est la liste des comptes suivis par a. Être suivi par un compte influent vaut mieux qu’être suivi par dix inconnus. Chaque compte part avec l’influence 1/7. À chaque tour :</p><ul><li>chacun reçoit d’abord 0,15/7 ;</li><li>puis chaque compte a distribue 85 % de son influence, en parts égales, aux comptes qu’il suit.</li></ul><p>Après <b>50 tours</b>, affichez le nom du plus influent, puis son influence en pourcentage entier : `round(100 * …)`.</p>''',
                     'suit = «g»\ns = {}\nfor nom in suit:\n    s[nom] = 1 / 7\nfor tour in range(50):\n    t = {}\n    for nom in suit:\n        t[nom] = 0.15 / 7\n    for a in suit:\n        part = 0.85 * s[a] / len(suit[a])\n        for b in suit[a]:\n            t[b] = t[b] + part\n    s = t\n\nm = max(s, key=s.get)\nprint(m, round(100 * s[m]))',
                     ['À chaque tour, calculez les nouvelles influences dans un <b>nouveau</b> dictionnaire `t`.', 'La part donnée par a est `0.85 * s[a] / len(suit[a])`. À la fin du tour : `s = t`.', 'Erreur classique : modifier `s` pendant que l’on s’en sert encore pour calculer.'],
                     depart='suit = «!aff»\ns = {}\nfor nom in suit:\n    s[nom] = 1 / 7\nfor tour in range(50):\n    t = {}\n    # À compléter\n\n\nm = max(s, key=s.get)     # la clé dont la valeur est la plus grande\nprint(m, round(100 * s[m]))', min=9, format='Un nom et un nombre, séparés par une espace', donnees=d12,
                     apres='C’est <b>PageRank</b>, l’algorithme à l’origine de Google. Les pages web y remplacent les ninjas, et les liens les abonnements.'),
        ]),
    ],
    cours=[
        cours('imbriquees', 'Boucles imbriquées', '''<pre>for a in g:
    for b in g[a]:
        print(a, b)</pre><p>Pour chaque valeur de a, la boucle intérieure est exécutée <b>entièrement</b>. Un compteur propre à a doit être remis à 0 entre les deux `for`.</p>'''),
        cours('simulation', 'Simuler une propagation', '''<pre>informes = [depart]
nouveaux = [depart]
while len(nouveaux) > 0:
    suivants = []
    for a in nouveaux:
        for b in g[a]:
            if b not in informes:
                informes.append(b)
                suivants.append(b)
    nouveaux = suivants</pre><div class="retain"><b>À retenir.</b> Le numéro de l’étape où un compte est informé est sa <b>distance</b> au point de départ.</div>'''),
        cours('fil', 'Le fil d’actualité', '''<p>Un fil n’est pas neutre : il est trié par un <b>score</b>, dont les règles sont choisies par la plateforme. Le but est en général de garder l’utilisateur le plus longtemps possible.</p><p>La <b>bulle de filtres</b> apparaît quand l’algorithme ne montre plus que ce qui plaît déjà.</p>'''),
        cours('argent', 'Le modèle économique', '''<ul><li>L’utilisateur ne paie pas, mais il laisse des données et du temps.</li><li>L’annonceur choisit une <b>cible</b> : âge, lieu, centres d’intérêt.</li><li>Le prix est souvent fixé <b>pour 1 000 affichages</b>.</li></ul><p>Revenu = affichages ÷ 1 000 × prix.</p>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Parcours en largeur</b> : il donne les plus courts chemins. On garde l’origine de chaque sommet pour reconstituer le trajet.</li><li><b>Parcours en profondeur</b> : une fonction récursive qui va le plus loin possible avant de revenir.</li><li><b>Composante connexe</b> : un groupe dont tous les membres sont reliés, directement ou non.</li><li><b>Centralité</b> : plusieurs façons de mesurer l’importance d’un sommet.</li></ul>'''),
    ],
    quiz=[
        quiz('Combien de fois `print` est-il exécuté ? `for i in range(3):` puis, dedans, `for j in range(4): print(j)`', ['3', '4', '7', '12'], 3, '4 affichages pour chacun des 3 tours.'),
        quiz('Les amis de mes amis sont, au plus, à distance…', ['0', '1', '2', '3'], 2, 'Il faut au plus deux liens pour les atteindre.'),
        quiz('Dans la simulation, quand la rumeur s’arrête-t-elle ?', ['Après 10 étapes', 'Quand il n’y a plus de nouveaux informés', 'Quand tout le monde dort', 'Jamais'], 1, '`nouveaux` est alors une liste vide.'),
        quiz('Un vérificateur, dans cette simulation…', ['ne reçoit rien', 'reçoit la rumeur mais ne la répète pas', 'la répète deux fois', 'supprime les comptes'], 1, 'Il bloque donc certains chemins.'),
        quiz('Qui fixe les coefficients du score d’un fil d’actualité ?', ['Les utilisateurs', 'La plateforme', 'Le hasard', 'La loi'], 1, 'Ce choix oriente ce que l’on voit.'),
        quiz('Une bulle de filtres…', ['protège des virus', 'réduit la variété de ce que l’on voit', 'efface l’historique', 'bloque la publicité'], 1, 'On ne voit plus que des contenus proches de ses goûts.'),
        quiz('Le prix est de 4 € pour 1 000 affichages. Combien rapportent 5 000 affichages ?', ['4 €', '20 €', '5 000 €', '20 000 €'], 1, '5 × 4 = 20.'),
        quiz('Où remettre à 0 un compteur propre à chaque compte ?', ['Avant les deux boucles', 'Au début de la boucle extérieure', 'Dans la boucle intérieure', 'À la fin du programme'], 1, 'Il doit repartir de 0 pour chaque compte, puis augmenter dans la boucle intérieure.'),
        quiz('★ Un parcours en largeur permet de trouver…', ['le chemin le plus court en nombre de liens', 'le chemin le plus long', 'le compte le plus ancien', 'un mot de passe'], 0, 'Il découvre les sommets par distance croissante.'),
    ])
