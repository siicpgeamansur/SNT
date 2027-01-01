from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Un stade, un podium et deux créatures face à face">' + ciel('#4b6fc4', '#b9d4f7') + '''
<path d="M0 78q480-70 960 0v40H0z" fill="#33477a"/><g fill="#ffd66b"><circle cx="70" cy="86" r="3"/><circle cx="130" cy="80" r="3"/><circle cx="190" cy="88" r="3"/><circle cx="250" cy="76" r="3"/><circle cx="320" cy="84" r="3"/><circle cx="640" cy="84" r="3"/><circle cx="710" cy="76" r="3"/><circle cx="770" cy="88" r="3"/><circle cx="830" cy="80" r="3"/><circle cx="890" cy="88" r="3"/></g><g fill="#f28b82"><circle cx="100" cy="94" r="3"/><circle cx="160" cy="96" r="3"/><circle cx="224" cy="98" r="3"/><circle cx="290" cy="94" r="3"/><circle cx="670" cy="96" r="3"/><circle cx="740" cy="96" r="3"/><circle cx="800" cy="98" r="3"/><circle cx="860" cy="96" r="3"/></g>
<path d="M0 112h960v58H0z" fill="#6cb36a"/><ellipse cx="480" cy="146" rx="360" ry="20" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/>
<g><path d="M444 72h72v78h-72z" fill="#f2c23d"/><path d="M372 98h72v52h-72z" fill="#c4ccd6"/><path d="M516 112h72v38h-72z" fill="#cd8b4f"/><g font-family="system-ui,sans-serif" font-size="26" font-weight="800" fill="#33302a" text-anchor="middle"><text x="480" y="122">1</text><text x="408" y="134">2</text><text x="552" y="142">3</text></g><path d="M464 24h32v12q0 20-16 22-16-2-16-22z" fill="#ffe27a" stroke="#9a7413" stroke-width="2"/><path d="M464 28h-9q0 16 12 17M496 28h9q0 16-12 17" stroke="#9a7413" stroke-width="3" fill="none"/><path d="M477 58h6v8h-6zM468 66h24v5h-24z" fill="#9a7413"/></g>
<g><ellipse cx="220" cy="120" rx="34" ry="28" fill="#f2793a"/><path d="M196 100l-10-28 24 16zM244 100l10-28-24 16z" fill="#f2793a"/><circle cx="210" cy="114" r="5" fill="#26160a"/><circle cx="232" cy="114" r="5" fill="#26160a"/><path d="M214 126q7 5 14 0" stroke="#26160a" stroke-width="2.5" fill="none"/><path d="M188 128q-34 2-34-26 10 8 14 2 4 14 24 14z" fill="#ffb53d"/></g>
<g><ellipse cx="740" cy="120" rx="36" ry="28" fill="#57b873"/><path d="M740 94q-4-30 22-32-2 24-22 32zM740 94q0-26-22-28 4 22 22 28z" fill="#2f8a4d"/><circle cx="728" cy="116" r="5" fill="#122a19"/><circle cx="750" cy="116" r="5" fill="#122a19"/><path d="M732 128q7 5 14 0" stroke="#122a19" stroke-width="2.5" fill="none"/></g></svg>'''

NOMS = ['Pikachu', 'Salameche', 'Carapuce', 'Bulbizarre', 'Evoli', 'Miaouss', 'Psykokwak', 'Racaillou', 'Ponyta', 'Goupix', 'Mystherbe', 'Ptitard', 'Magneti', 'Caninos', 'Tentacool', 'Rondoudou']
GENS = ['Sacha', 'Ondine', 'Pierre', 'Flora', 'Aurore', 'Regis', 'Iris', 'Serena']
VILLES = ['Azuria', 'Argenta', 'Safrania', 'Lavanville', 'Parmanie', 'Jadielle', 'Carmin', 'Celadopole']
def aff(l): return '[\n    ' + ',\n    '.join(map(repr, l)) + '\n]'

def d1(r):
    while True:
        l = [str(x) for x in r.sample(range(2, 10), 2) + r.sample(range(11, 99), 2) + [r.randint(100, 250)]]; r.shuffle(l)
        if sorted(l) != sorted(l, key=int) and sorted(l) != l: return dict(l=l)
def d2(r):
    l = [dict(nom=n, attaque=a, vitesse=v) for n, a, v in zip(r.sample(NOMS, 8), r.sample(range(30, 130), 8), r.sample(range(30, 130), 8))]; return dict(l=l, aff=aff(l))
def d3(r):
    while True:
        l = [dict(nom=n, victoires=r.randint(3, 7)) for n in r.sample(GENS, 7)]; q = sorted(l, key=lambda d: (-d['victoires'], d['nom'])); v = [d['victoires'] for d in q]; f = sorted(l, key=lambda d: -d['victoires'])
        if v[0] == v[1] or v[1] == v[2]:
            if [d['nom'] for d in f][:3] != [d['nom'] for d in q][:3]: return dict(l=l, aff=aff(l))
def tables(r, orph=0):
    i = r.sample(range(11, 99), 5); g = [dict(id=a, nom=b, ville=c) for a, b, c in zip(i, r.sample(GENS, 5), r.sample(VILLES, 5))]
    n = r.sample(NOMS, 11); ids = i + [r.choice(i) for _ in range(6)]
    for k in range(orph): ids[-1 - k] = r.choice([x for x in range(11, 99) if x not in i])
    p = [dict(nom=a, niveau=r.randint(5, 60), dresseur=b) for a, b in zip(n, ids)]; r.shuffle(p); return g, p
def d4(r):
    g, p = tables(r); return dict(g=g, p=p, affg=aff(g), affp=aff(p), n=r.choice(p)['nom'])
def d5(r):
    while True:
        g, p = tables(r, r.randint(2, 3)); k = r.choice(g)
        if 2 <= sum(x['dresseur'] == k['id'] for x in p) <= 4: return dict(g=g, p=p, affg=aff(g), affp=aff(p), n=k['nom'])
def d6(r):
    while True:
        g, p = tables(r); t = {x['id']: sum(y['niveau'] for y in p if y['dresseur'] == x['id']) for x in g}; s = sorted(t.values())
        if s[-1] > s[-2]: return dict(g=g, p=p, affg=aff(g), affp=aff(p))
def d7(r):
    n = r.sample(NOMS, 9); a = [(x, r.randint(5, 60)) for x in n[:6]]; b = [(x, r.randint(5, 60)) for x in n[3:]]; r.shuffle(b); return dict(a=a, b=b)
def d8(r):
    while True:
        g = r.sample(GENS, 4); m = [(a, b, r.randint(0, 4), r.randint(0, 4)) for i, a in enumerate(g) for b in g[i + 1:]]; r.shuffle(m); t = {x: [0, 0] for x in g}
        for a, b, x, y in m:
            t[a][1] += x - y; t[b][1] += y - x
            if x > y: t[a][0] += 3
            elif x < y: t[b][0] += 3
            else: t[a][0] += 1; t[b][0] += 1
        c = sorted(t.values(), reverse=True)
        if c[0][0] == c[1][0] and c[0][1] != c[1][1] and c[1] != c[2] and any(x == y for _, _, x, y in m) and (c[1][0] > c[2][0]): return dict(m=m, g=g, aff=aff(m))
def d9(r):
    while True:
        l = r.sample(range(3, 99), 7); k = r.randint(2, 4); t = l[:]
        for i in range(k): j = t.index(min(t[i:]), i); t[i], t[j] = t[j], t[i]
        if t != sorted(t) and t != l and t != sorted(l[:k]) + l[k:]: return dict(l=l, k=k)
def d10(r):
    l = r.sample(range(3, 99), 12); return dict(l=l)
def d11(r):
    x = r.sample(range(5, 99), 13); return dict(a=sorted(x[:6]), b=sorted(x[6:]))
def d12(r):
    while True:
        l = [(r.randint(20, 60), r.randint(50, 100), 'feu') for _ in range(5)] + [(r.randint(40, 90), r.randint(25, 70), 'eau') for _ in range(5)]; r.shuffle(l); x, y = r.randint(40, 65), r.randint(45, 75)
        d = sorted(((a - x) ** 2 + (b - y) ** 2, t) for a, b, t in l)
        if len({q[0] for q in d}) == 10 and d[0][1] != max(('feu', 'eau'), key=[t for _, t in d[:5]].count): return dict(l=l, x=x, y=y, aff=aff(l))

TP = dict(
    numero=2, label='TP Données 2', titre='Le tournoi de la Ligue', univers='Pokémon', court='TPD2',
    desc='TP de Python en ligne pour la seconde, dans l’univers de Pokémon : trier, croiser deux tables et établir un classement, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>La Ligue organise son grand tournoi. Il faut <b>trier</b> les participants, retrouver à qui appartient chaque Pokémon en <b>croisant deux tables</b>, puis établir le classement final. Derrière chaque classement sportif, chaque résultat de recherche et chaque fil d’actualité, il y a un tri. Les notions viennent de l’atelier <a href="activite_snt_donnees_structurees.html">Données structurées</a>.</p>',
    notions=['Trier une liste : `sorted`', 'Choisir le critère de tri avec une fonction : `key=`', 'Départager les égalités', '<b>Croiser deux tables</b> grâce à un identifiant', 'Établir un classement complet'],
    acquis=['liste de dictionnaires', 'fonctions', 'dictionnaires de totaux', 'filtres'],
    parties=[
        dict(t='Trier', blocs=[
            lecon('sorted', '<p>`sorted(liste)` renvoie une <b>nouvelle</b> liste triée dans l’ordre croissant. Avec `reverse=True`, l’ordre est décroissant. Les textes sont triés comme dans un dictionnaire, caractère par caractère.</p>',
                  'l = [30, 4, 12]\nprint(sorted(l))\nprint(sorted(l, reverse=True))\nprint(sorted(["eau", "air", "feu"]))', "[4, 12, 30]\n[30, 12, 4]\n['air', 'eau', 'feu']"),
            question('q1', 'Le tri surprise', '''<p>Les scores ont été lus dans un fichier CSV. Regardez bien les guillemets. <b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'l = «l»\nprint(sorted(l))',
                     ['Ces valeurs sont-elles des nombres ou des textes ?', 'Les textes se comparent caractère par caractère : "1…" passe avant "2…", quelle que soit la suite.', 'Erreur classique : trier comme des nombres. Pour des textes, "100" vient avant "9".'],
                     depart='l = «l»\nprint(sorted(l))', mode='tete', min=4, format='La liste, avec ou sans les crochets et les guillemets', donnees=d1,
                     erreurs=[('print(sorted(«l», key=int))', 'C’est l’ordre des nombres. Mais ce sont des textes : ils sont triés selon leur premier caractère, puis le deuxième…')],
                     apres='Voilà pourquoi des fichiers nommés « photo10 » et « photo9 » apparaissent parfois dans le mauvais ordre. Il faut convertir avec `int` avant de trier.'),
            lecon('Choisir le critère', '<p>Pour trier des dictionnaires, il faut dire <b>sur quoi</b>. On écrit une fonction qui renvoie la valeur à comparer, et on la transmet avec `key=`, sans parenthèses après son nom.</p>',
                  'def pv(p):\n    return p["pv"]\n\nl = [{"nom": "Evoli", "pv": 55}, {"nom": "Ptitard", "pv": 40}]\nt = sorted(l, key=pv)\nprint(t[0]["nom"])', 'Ptitard'),
            question('q2', 'Le podium', '''<p>Affichez les noms des <b>trois</b> Pokémon qui ont la plus grande <b>attaque</b>, du premier au troisième, séparés par des espaces.</p>''',
                     'table = «l»\n\ndef attaque(p):\n    return p["attaque"]\n\nt = sorted(table, key=attaque, reverse=True)\nprint(t[0]["nom"], t[1]["nom"], t[2]["nom"])',
                     ['Écrivez la fonction qui renvoie l’attaque d’un Pokémon, puis triez.', '`sorted(table, key=attaque, reverse=True)`, et affichez les noms des indices 0, 1 et 2.', 'Erreur classique : oublier `reverse=True`. On obtiendrait les plus faibles.'],
                     depart='table = «!aff»\n\ndef attaque(p):\n    return ...\n\nt = sorted(...)\nprint(t[0]["nom"], ..., ...)', bug=True, min=5, format='Trois noms, séparés par des espaces', donnees=d2,
                     erreurs=[('t = sorted(«l», key=lambda p: p["attaque"])\nprint(*[p["nom"] for p in t[:3]])', 'Ce sont les plus faibles attaques : ajoutez `reverse=True`.'), ('t = sorted(«l», key=lambda p: -p["vitesse"])\nprint(*[p["nom"] for p in t[:3]])', 'Vous avez trié selon la vitesse.')],
                     apres='La liste `table` n’a pas changé : `sorted` en a créé une autre.'),
            question('q3', 'Ex æquo', '''<p>Le classement se fait selon le nombre de <b>victoires</b>, du plus grand au plus petit. En cas d’égalité, c’est l’<b>ordre alphabétique</b> des noms qui départage.</p><p>Quand la fonction renvoie un couple `(a, b)`, Python trie selon a, puis selon b si les a sont égaux. Pour obtenir l’ordre décroissant sur un nombre, on prend son <b>opposé</b>.</p><p>Affichez les noms des trois premiers.</p>''',
                     'table = «l»\n\ndef critere(d):\n    return (-d["victoires"], d["nom"])\n\nt = sorted(table, key=critere)\nprint(t[0]["nom"], t[1]["nom"], t[2]["nom"])',
                     ['La fonction doit renvoyer un couple : le critère principal, puis celui qui départage.', '`return (-d["victoires"], d["nom"])`, et pas de `reverse`.', 'Erreur classique : utiliser `reverse=True`. Les noms seraient alors aussi classés à l’envers.'],
                     depart='table = «!aff»\n\ndef critere(d):\n    return (..., ...)\n\nt = sorted(table, key=critere)\nprint(t[0]["nom"], t[1]["nom"], t[2]["nom"])', bug=True, min=6, format='Trois noms, séparés par des espaces', donnees=d3,
                     erreurs=[('t = sorted(«l», key=lambda d: -d["victoires"])\nprint(*[d["nom"] for d in t[:3]])', 'Les égalités ne sont pas départagées : ajoutez le nom comme second critère.'), ('t = sorted(«l», key=lambda d: (d["victoires"], d["nom"]), reverse=True)\nprint(*[d["nom"] for d in t[:3]])', 'Avec `reverse=True`, les noms sont aussi dans l’ordre inverse. Prenez plutôt l’opposé des victoires.')],
                     apres='C’est le second critère de tri de l’atelier, et celui de tous les classements sportifs.'),
        ]),
        dict(t='Croiser deux tables', blocs=[
            lecon('Pourquoi deux tables ?', '<p>Recopier la ville du dresseur à côté de chacun de ses Pokémon serait long et risqué. On fait donc <b>deux tables</b>. Chaque dresseur a un <b>identifiant</b> unique (`id`), et chaque Pokémon garde seulement l’identifiant de son dresseur.</p><p>Retrouver les informations dans l’autre table s’appelle une <b>jointure</b>.</p>',
                  'dresseurs = [{"id": 7, "nom": "Flora"}, {"id": 9, "nom": "Regis"}]\np = {"nom": "Evoli", "dresseur": 9}\nfor d in dresseurs:\n    if d["id"] == p["dresseur"]:\n        print(p["nom"], "appartient à", d["nom"])', 'Evoli appartient à Regis'),
            question('q4', 'À qui est ce Pokémon ?', '''<p>Écrivez la fonction `chercher(table, cle, valeur)`, qui renvoie la première ligne dont la colonne `cle` contient `valeur`. Utilisez-la <b>deux fois</b> pour trouver le nom et la ville du dresseur de <b>«!n»</b>.</p>''',
                     'dresseurs = «g»\npokemons = «p»\n\ndef chercher(table, cle, valeur):\n    for ligne in table:\n        if ligne[cle] == valeur:\n            return ligne\n\np = chercher(pokemons, "nom", "«!n»")\nd = chercher(dresseurs, "id", p["dresseur"])\nprint(d["nom"], d["ville"])',
                     ['D’abord trouver la ligne du Pokémon, puis lire l’identifiant de son dresseur.', 'Dans la fonction : parcourir la table, et renvoyer la ligne dès que `ligne[cle] == valeur`.', 'Erreur classique : écrire `ligne["cle"]`. Ici, `cle` est un paramètre, sans guillemets.'],
                     depart='dresseurs = «!affg»\npokemons = «!affp»\n\ndef chercher(table, cle, valeur):\n    # À compléter\n    ...\n\np = chercher(pokemons, "nom", "«!n»")\n# À compléter\n', min=7, format='Un nom et une ville, séparés par une espace', donnees=d4,
                     apres='Si un dresseur déménage, une seule case est à modifier.'),
            question('q5', 'L’équipe et les abandonnés', '''<p>Affichez la liste des Pokémon de <b>«!n»</b>, puis, sur la même ligne, le nombre de Pokémon <b>sans dresseur connu</b> : leur identifiant n’existe pas dans la table des dresseurs.</p>''',
                     'dresseurs = «g»\npokemons = «p»\nequipe = []\nperdus = 0\nfor p in pokemons:\n    nom = ""\n    for d in dresseurs:\n        if d["id"] == p["dresseur"]:\n            nom = d["nom"]\n    if nom == "«!n»":\n        equipe.append(p["nom"])\n    if nom == "":\n        perdus = perdus + 1\nprint(equipe, perdus)',
                     ['Pour chaque Pokémon, cherchez son dresseur : deux boucles imbriquées.', 'Avant la boucle intérieure, mettez `nom = ""`. S’il est encore vide après, c’est que personne n’a été trouvé.', 'Erreur classique : compter un abandonné à chaque dresseur qui ne correspond pas. Il faut attendre la fin de la boucle intérieure.'],
                     depart='dresseurs = «!affg»\npokemons = «!affp»\nequipe = []\nperdus = 0\nfor p in pokemons:\n    nom = ""\n    # À compléter\n\nprint(equipe, perdus)', min=8, format='Une liste puis un nombre', donnees=d5,
                     erreurs=[('g = «g»\ni = [d["id"] for d in g if d["nom"] == "«!n»"][0]\nq = «p»\nprint([p["nom"] for p in q if p["dresseur"] == i], sum(d["id"] != p["dresseur"] for p in q for d in g))', 'L’équipe est juste. Mais le compteur augmente à chaque dresseur qui ne correspond pas : attendez la fin de la boucle intérieure.')],
                     apres='Une ligne sans correspondance signale souvent une erreur dans les données. Les bases de données refusent de telles lignes.'),
            question('q6', 'La meilleure équipe', '''<p>La force d’une équipe est la <b>somme des niveaux</b> de ses Pokémon. Affichez le <b>nom</b> du dresseur qui a la meilleure équipe, puis sa force.</p>''',
                     'dresseurs = «g»\npokemons = «p»\nforce = {}\nfor d in dresseurs:\n    force[d["id"]] = 0\nfor p in pokemons:\n    i = p["dresseur"]\n    force[i] = force[i] + p["niveau"]\n\nm = dresseurs[0]\nfor d in dresseurs:\n    if force[d["id"]] > force[m["id"]]:\n        m = d\nprint(m["nom"], force[m["id"]])',
                     ['Un dictionnaire de totaux, dont les clés sont les identifiants.', 'Préparez `force[d["id"]] = 0` pour chaque dresseur, puis parcourez les Pokémon. Cherchez enfin le maximum dans la table des dresseurs.', 'Erreur classique : afficher l’identifiant du dresseur. On veut son nom, qui est dans l’autre table.'],
                     depart='dresseurs = «!affg»\npokemons = «!affp»\nforce = {}\nfor d in dresseurs:\n    force[d["id"]] = 0\n# 1. calculer la force de chaque équipe\n\n# 2. chercher la meilleure\n', min=8, format='Un nom et un nombre, séparés par une espace', donnees=d6,
                     erreurs=[('f = {}\nfor p in «p»: f[p["dresseur"]] = f.get(p["dresseur"], 0) + p["niveau"]\ni = max(f, key=f.get)\nprint(i, f[i])', 'La force est juste, mais vous affichez l’identifiant. Cherchez le nom dans la table des dresseurs.')],
                     apres='Parcourir chaque table une seule fois est bien plus rapide que deux boucles imbriquées.'),
        ]),
        dict(t='La finale', blocs=[
            question('q7', 'Fusionner deux Pokédex', '''<p>Deux dresseurs réunissent leurs fichiers, des listes de couples `(nom, niveau)`. Si un Pokémon est dans les deux, on garde son <b>plus grand</b> niveau.</p><p>Affichez le nombre de Pokémon différents, puis la somme des niveaux gardés.</p>''',
                     'a = «a»\nb = «b»\nniveaux = {}\nfor nom, n in a + b:\n    if nom not in niveaux or n > niveaux[nom]:\n        niveaux[nom] = n\nprint(len(niveaux), sum(niveaux.values()))',
                     ['Un dictionnaire évite les doublons : chaque nom n’y figure qu’une fois.', '`for nom, n in a + b:` parcourt les deux listes bout à bout. On range n si le nom est nouveau, ou si n est plus grand.', 'Erreur classique : toujours remplacer. On garderait le niveau du second fichier, même s’il est plus petit.'],
                     depart='a = «a»\nb = «b»\nniveaux = {}\nfor nom, n in a + b:\n    # À compléter\n    ...\nprint(len(niveaux), sum(niveaux.values()))', min=5, format='Deux nombres, séparés par une espace', donnees=d7,
                     erreurs=[('d = dict(«a» + «b»)\nprint(len(d), sum(d.values()))', 'Vous gardez toujours le niveau du second fichier, même s’il est plus petit.'), ('print(len(«a» + «b»), sum(n for _, n in «a» + «b»))', 'Les Pokémon présents dans les deux fichiers sont comptés deux fois.')],
                     apres='`nom not in niveaux or n > niveaux[nom]` : si le premier test est vrai, Python ne regarde pas le second. Heureusement, car la clé n’existe pas encore.'),
            question('q8', 'Le classement final', '''<p>Chaque match est de la forme `(dresseur 1, dresseur 2, score 1, score 2)`. Une victoire rapporte 3 points, un match nul 1 point à chacun, une défaite 0.</p><p>Classement : les <b>points</b> d’abord, puis la <b>différence</b> (scores marqués − scores encaissés). Affichez le nom du <b>premier</b>, celui du <b>deuxième</b>, puis le <b>nombre de points</b> du premier.</p>''',
                     'matchs = «m»\npoints = {}\ndiff = {}\nfor d in «g»:\n    points[d] = 0\n    diff[d] = 0\nfor a, b, x, y in matchs:\n    diff[a] = diff[a] + x - y\n    diff[b] = diff[b] + y - x\n    if x > y:\n        points[a] = points[a] + 3\n    elif y > x:\n        points[b] = points[b] + 3\n    else:\n        points[a] = points[a] + 1\n        points[b] = points[b] + 1\n\ndef critere(d):\n    return (points[d], diff[d])\n\nt = sorted(points, key=critere, reverse=True)\nprint(t[0], t[1], points[t[0]])',
                     ['Deux dictionnaires, `points` et `diff`, remplis en parcourant les matchs. Affichez-les avant de trier.', 'Le tri porte sur les noms : `sorted(points, key=critere, reverse=True)`, avec `return (points[d], diff[d])`.', 'Erreur classique : oublier de mettre à jour les <b>deux</b> dresseurs à chaque match.'],
                     depart='matchs = «!aff»\npoints = {}\ndiff = {}\nfor d in «g»:\n    points[d] = 0\n    diff[d] = 0\nfor a, b, x, y in matchs:\n    # À compléter\n    ...\n\ndef critere(d):\n    return (..., ...)\n\n# À compléter : trier et afficher\n', bug=True, min=12, format='Deux noms et un nombre, séparés par des espaces', donnees=d8,
                     erreurs=[('P = {d: 0 for d in «g»}\nD = {d: 0 for d in «g»}\nfor a, b, x, y in «m»:\n    D[a] += x - y\n    D[b] += y - x\n    if x > y: P[a] += 3\n    elif y > x: P[b] += 3\n    else:\n        P[a] += 1\n        P[b] += 1\nt = sorted(P, key=lambda d: (-P[d], D[d]))\nprint(t[0], t[1], P[t[0]])', 'Les deux premiers sont à égalité de points. C’est la plus <b>grande</b> différence qui l’emporte.'), ('P = {d: 0 for d in «g»}\nD = {d: 0 for d in «g»}\nfor a, b, x, y in «m»:\n    D[a] += x - y\n    D[b] += y - x\n    if x > y: P[a] += 3\n    elif y > x: P[b] += 3\nt = sorted(P, key=lambda d: (P[d], D[d]), reverse=True)\nprint(t[0], t[1], P[t[0]])', 'Les matchs nuls rapportent 1 point à chacun.')],
                     apres='Vous avez programmé un vrai championnat. Changez la règle (2 points par victoire, par exemple), et tout se recalcule.'),
        ]),
        dict(t='La salle des maîtres', plus=True, blocs=[
            question('q9', '★ Trier soi-même', '''<p>Le <b>tri par sélection</b> : on cherche le plus petit élément et on l’échange avec le premier. On recommence avec le reste de la liste, à partir du deuxième, et ainsi de suite.</p><p>Affichez la liste «l» après <b>«k» échanges</b>. Pour échanger deux cases : `l[i], l[j] = l[j], l[i]`.</p>''',
                     'l = «l»\nfor i in range(«k»):\n    j = i\n    for m in range(i + 1, len(l)):\n        if l[m] < l[j]:\n            j = m\n    l[i], l[j] = l[j], l[i]\nprint(l)',
                     ['Une boucle pour la position i à remplir, une autre pour chercher l’indice du minimum à partir de i.', 'Partez de `j = i`, puis parcourez les indices suivants. Après la boucle intérieure, échangez `l[i]` et `l[j]`.', 'Erreur classique : échanger à l’intérieur de la recherche, au lieu d’attendre d’avoir trouvé le minimum.'],
                     depart='l = «l»\nfor i in range(«k»):\n    j = i       # indice du minimum provisoire\n    # À compléter\n\nprint(l)', min=7, format='La liste affichée, avec ou sans les crochets', donnees=d9,
                     erreurs=[('print(sorted(«l»))', 'La liste est entièrement triée. On ne demande que «k» échanges.'), ('l = «l»\nfor i in range(«k»):\n    l.insert(i, l.pop(l.index(min(l[i:]), i)))\nprint(l)', 'Il faut <b>échanger</b> les deux cases, et non décaler toutes les autres.')],
                     apres='Trier n éléments ainsi demande environ n²/2 comparaisons : la complexité est <b>quadratique</b>.'),
            question('q10', '★ Le joueur de cartes', '''<p>Le <b>tri par insertion</b> : on prend les éléments un par un, et on fait reculer chacun tant que son voisin de gauche est plus grand, comme on range des cartes dans sa main.</p><p>Triez la liste «l», et affichez le <b>nombre total d’échanges</b> entre voisins.</p>''',
                     'l = «l»\nnb = 0\nfor i in range(1, len(l)):\n    j = i\n    while j > 0 and l[j - 1] > l[j]:\n        l[j - 1], l[j] = l[j], l[j - 1]\n        j = j - 1\n        nb = nb + 1\nprint(nb)',
                     ['Une boucle `for` pour choisir l’élément, et un `while` pour le faire reculer.', 'La condition est double : `j > 0 and l[j - 1] > l[j]`. Dans la boucle : échanger, diminuer j, compter.', 'Erreur classique : oublier `j > 0`. Python comparerait avec `l[-1]`, le dernier élément.'],
                     depart='l = «l»\nnb = 0\nfor i in range(1, len(l)):\n    j = i\n    # À compléter\n\nprint(l)\nprint(nb)', min=7, donnees=d10,
                     apres='Si la liste est presque triée, il y a très peu d’échanges. Le tri de Python exploite cette idée.'),
            question('q11', '★ Fusionner en une passe', '''<p>Voici deux listes <b>déjà triées</b>. Pour les fusionner, on compare leurs premiers éléments restants, on prend le plus petit, et on avance dans sa liste. On s’arrête de comparer quand l’une des deux est épuisée, puis on ajoute le reste de l’autre.</p><p>Affichez l’élément d’<b>indice 6</b> de la liste fusionnée, puis le <b>nombre de comparaisons</b> effectuées.</p>''',
                     'a = «a»\nb = «b»\ni = 0\nj = 0\nnb = 0\nf = []\nwhile i < len(a) and j < len(b):\n    nb = nb + 1\n    if a[i] < b[j]:\n        f.append(a[i])\n        i = i + 1\n    else:\n        f.append(b[j])\n        j = j + 1\nf = f + a[i:] + b[j:]\nprint(f[6], nb)',
                     ['Deux indices, i et j, un par liste. Ils avancent séparément.', 'La boucle continue tant que `i < len(a) and j < len(b)`. Après la boucle : `f = f + a[i:] + b[j:]`.', 'Erreur classique : oublier d’ajouter le reste de la liste qui n’est pas épuisée.'],
                     depart='a = «a»\nb = «b»\ni = 0\nj = 0\nnb = 0\nf = []\n# À compléter\n\nprint(f)\n', min=7, format='Deux nombres, séparés par une espace', donnees=d11,
                     apres='C’est le cœur du <b>tri fusion</b> : couper en deux, trier chaque moitié, fusionner. Pour un million d’éléments, 20 millions de comparaisons au lieu de 500 milliards.'),
            question('q12', '★ Deviner le type', '''<p>Un Pokémon inconnu a une vitesse de «x» et une attaque de «y». Pour deviner son type, on regarde les <b>5 Pokémon connus les plus proches</b>, et on prend le type majoritaire. La table contient des triplets `(vitesse, attaque, type)`.</p><p>La proximité se mesure par `(v - «x») ** 2 + (a - «y») ** 2`. Affichez le type deviné, puis le nombre de voisins de ce type, parmi les 5.</p>''',
                     'table = «l»\n\ndef ecart(p):\n    return (p[0] - «x») ** 2 + (p[1] - «y») ** 2\n\nproches = sorted(table, key=ecart)[:5]\nfeu = 0\nfor p in proches:\n    if p[2] == "feu":\n        feu = feu + 1\nif feu > 2:\n    print("feu", feu)\nelse:\n    print("eau", 5 - feu)',
                     ['Triez la table selon l’écart avec le Pokémon inconnu, puis gardez les 5 premiers.', '`sorted(table, key=ecart)[:5]`. Comptez ensuite chaque type.', 'Erreur classique : prendre seulement le plus proche. Ici, il donnerait la mauvaise réponse.'],
                     depart='table = «!aff»\n\ndef ecart(p):\n    return ...\n\n# À compléter\n', min=8, format='Un type et un nombre, séparés par une espace', donnees=d12,
                     apres='C’est l’algorithme des <b>k plus proches voisins</b>, l’une des méthodes les plus simples de l’apprentissage automatique. Il sert à recommander un film ou à reconnaître un chiffre écrit à la main.'),
        ]),
    ],
    cours=[
        cours('sorted', 'Trier avec Python', '''<table><thead><tr><th>Écriture</th><th>Effet</th></tr></thead><tbody><tr><td>`sorted(l)`</td><td>nouvelle liste, ordre croissant</td></tr><tr><td>`sorted(l, reverse=True)`</td><td>ordre décroissant</td></tr><tr><td>`sorted(l, key=f)`</td><td>trie selon la valeur de f</td></tr></tbody></table><pre>def pv(p):
    return p["pv"]

t = sorted(table, key=pv, reverse=True)</pre><div class="retain"><b>À retenir.</b> Des nombres lus dans un fichier sont des textes : convertissez-les avant de les trier.</div>'''),
        cours('egalite', 'Départager les égalités', '''<p>La fonction de tri peut renvoyer un couple. Python compare d’abord les premiers éléments, puis les seconds en cas d’égalité.</p><pre>def critere(d):
    return (-d["victoires"], d["nom"])</pre><p>Le signe moins met les plus grands nombres en tête, tout en gardant l’ordre alphabétique pour les noms.</p>'''),
        cours('jointure', 'Croiser deux tables', '''<p>Chaque table a un <b>identifiant</b> unique par ligne. L’autre table y fait référence.</p><table><thead><tr><th>id</th><th>nom</th></tr></thead><tbody><tr><td>7</td><td>Flora</td></tr><tr><td>9</td><td>Regis</td></tr></tbody></table><table><thead><tr><th>pokemon</th><th>dresseur</th></tr></thead><tbody><tr><td>Evoli</td><td>9</td></tr><tr><td>Ptitard</td><td>7</td></tr></tbody></table><p>On relie `dresseur` à `id`. Un nom ne convient pas comme identifiant : deux personnes peuvent porter le même.</p>'''),
        cours('deux', 'Parcourir des couples', '''<p>Si une liste contient des couples, la boucle peut les séparer directement :</p><pre>for nom, niveau in [("Evoli", 12), ("Ptitard", 8)]:
    print(nom, niveau)</pre>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Tri par sélection, tri par insertion</b> : complexité quadratique.</li><li><b>Tri fusion</b> : environ n × log₂(n) comparaisons.</li><li><b>k plus proches voisins</b> : deviner une catégorie à partir des exemples les plus proches.</li><li>Les bases de données font filtres, tris et jointures avec le langage <b>SQL</b>.</li></ul>'''),
    ],
    quiz=[
        quiz('Que donne `sorted(["10", "9", "2"])` ?', ["['2', '9', '10']", "['10', '2', '9']", "['9', '2', '10']", 'Une erreur'], 1, 'Ce sont des textes : "1" vient avant "2" et "9".'),
        quiz('Après `t = sorted(l)`, la liste `l`…', ['est triée', 'n’a pas changé', 'est vide', 'est à l’envers'], 1, '`sorted` crée une nouvelle liste.'),
        quiz('À quoi sert `key=f` ?', ['À choisir sur quoi trier', 'À filtrer', 'À trier à l’envers', 'À chiffrer'], 0, 'f renvoie la valeur à comparer.'),
        quiz('Une jointure sert à…', ['trier une table', 'relier deux tables grâce à une colonne commune', 'supprimer les doublons', 'additionner deux colonnes'], 1, 'On associe les lignes qui ont le même identifiant.'),
        quiz('Pourquoi ne pas utiliser le nom comme identifiant ?', ['Il est trop long', 'Deux personnes peuvent avoir le même nom', 'Python l’interdit', 'Il contient des lettres'], 1, 'Un identifiant doit être unique.'),
        quiz('Avec `key=critere` et `return (-d["pts"], d["nom"])`, qui arrive en premier ?', ['Celui qui a le moins de points', 'Celui qui a le plus de points', 'Le premier par ordre alphabétique', 'Le dernier inscrit'], 1, 'L’opposé du plus grand nombre est le plus petit.'),
        quiz('Dans `for a, b in l`, chaque élément de l doit être…', ['un nombre', 'un couple', 'un texte', 'un dictionnaire'], 1, 'Python sépare les deux valeurs.'),
        quiz('L’adresse d’un club change. Avec deux tables reliées, combien de cases faut-il modifier ?', ['Une seule', 'Une par membre', 'Toutes', 'Aucune'], 0, 'L’adresse n’est écrite qu’une fois, dans la table des clubs.'),
        quiz('★ Doubler la taille d’une liste multiplie la durée d’un tri par sélection par environ…', ['2', '4', '8', '16'], 1, 'Sa complexité est quadratique.'),
    ])
