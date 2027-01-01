from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Une petite créature à côté d’un grand tableau de données, dans un laboratoire">' + ciel('#cfe8f7', '#f4fbff') + '''
<path d="M0 138h960v32H0z" fill="#9db8c6"/><path d="M0 138h960v5H0z" fill="#7f9dad"/>
<g><rect x="330" y="18" width="300" height="106" rx="8" fill="#fff" stroke="#37566b" stroke-width="4"/><path d="M332 22h296v20H332z" fill="#c9302c"/><path d="M332 62h296M332 82h296M332 102h296M420 42v80M500 42v80M566 42v80" stroke="#b9cbd6" stroke-width="2"/><path d="M332 83h296v18H332z" fill="#ffe27a" opacity=".7"/>
<g fill="#fff"><rect x="344" y="29" width="44" height="6" rx="3"/><rect x="432" y="29" width="40" height="6" rx="3"/><rect x="512" y="29" width="32" height="6" rx="3"/><rect x="578" y="29" width="32" height="6" rx="3"/></g><g fill="#5d7483"><rect x="344" y="49" width="56" height="6" rx="3"/><rect x="432" y="49" width="38" height="6" rx="3"/><rect x="512" y="49" width="22" height="6" rx="3"/><rect x="578" y="49" width="26" height="6" rx="3"/><rect x="344" y="69" width="44" height="6" rx="3"/><rect x="432" y="69" width="46" height="6" rx="3"/><rect x="512" y="69" width="28" height="6" rx="3"/><rect x="578" y="69" width="20" height="6" rx="3"/><rect x="344" y="89" width="60" height="6" rx="3"/><rect x="432" y="89" width="30" height="6" rx="3"/><rect x="512" y="89" width="24" height="6" rx="3"/><rect x="578" y="89" width="30" height="6" rx="3"/><rect x="344" y="109" width="40" height="6" rx="3"/><rect x="432" y="109" width="44" height="6" rx="3"/><rect x="512" y="109" width="26" height="6" rx="3"/><rect x="578" y="109" width="24" height="6" rx="3"/></g></g>
<g><ellipse cx="210" cy="112" rx="40" ry="34" fill="#5aaee0"/><path d="M178 92l-22-24 34 8zM242 92l22-24-34 8z" fill="#5aaee0"/><ellipse cx="210" cy="124" rx="24" ry="20" fill="#e9f6fd"/><circle cx="196" cy="102" r="6" fill="#16303f"/><circle cx="224" cy="102" r="6" fill="#16303f"/><circle cx="198" cy="100" r="2" fill="#fff"/><circle cx="226" cy="100" r="2" fill="#fff"/><path d="M203 113q7 6 14 0" stroke="#16303f" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M248 122q34 4 30-26 18 30-10 42z" fill="#3a86bb"/></g>
<g><path d="M716 54h22v34l26 44h-74l26-44z" fill="#e8f7ee" stroke="#4c7a68" stroke-width="3"/><path d="M704 108h46l14 24h-74z" fill="#5fc48d"/><path d="M710 54h34" stroke="#4c7a68" stroke-width="6" stroke-linecap="round"/><path d="M800 68h18v58a9 9 0 0 1-18 0z" fill="#f7eefd" stroke="#6b4a86" stroke-width="3"/><path d="M802 98h14v28a7 7 0 0 1-14 0z" fill="#b07ad6"/><path d="M838 68h18v58a9 9 0 0 1-18 0z" fill="#fff4e3" stroke="#9a6a2a" stroke-width="3"/><path d="M840 86h14v40a7 7 0 0 1-14 0z" fill="#f2a33a"/></g></svg>'''

ESPECES = dict(feu='Salameche Ponyta Goupix Caninos Magmar Feunard'.split(), eau='Carapuce Psykokwak Ptitard Tentacool Stari Magicarpe'.split(),
               plante='Bulbizarre Mystherbe Chetiflor Saquedeneu Herbizarre Ortide'.split(), electrik='Pikachu Magneti Voltorbe Elektek Raichu'.split())
TYPES = list(ESPECES)
TYPE = {n: t for t in TYPES for n in ESPECES[t]}   # les vrais types : les élèves les connaissent
NOMS = list(TYPE)

def lignes(r, n, k=4):
    return [(x, TYPE[x], r.randint(30, 99), r.randint(20, 120)) for x in r.sample([y for y in NOMS if TYPE[y] in TYPES[:k]], n)]
def csv(l, tete='nom;type;pv;attaque'): return tete + '\n' + '\n'.join(';'.join(map(str, x)) for x in l)
def bloc(t): return '"""' + t + '"""'
def dicos(l): return [dict(zip(('nom', 'type', 'pv', 'attaque'), x)) for x in l]
def aff(l): return '[\n    ' + ',\n    '.join(map(repr, l)) + '\n]'

def d1(r):
    l = lignes(r, 4); return dict(b=bloc(csv(l)), i=r.randint(1, 3), j=r.randint(0, 3))
def d2(r): return dict(b=bloc(csv(lignes(r, 8))))
def d3(r):
    l = lignes(r, 6); k = r.sample(range(4), 4); tete = ['nom', 'type', 'pv', 'attaque']
    return dict(b=bloc(csv([tuple(x[i] for i in k) for x in l], ';'.join(tete[i] for i in k))), i=r.randint(2, 4))
def d4(r):
    while True:
        l = lignes(r, 10, 3); t = r.choice(TYPES[:3]); q = [x for x in l if x[1] == t]; s = r.randint(40, 90)
        k = [x for x in q if x[3] > s]
        if 2 <= len(k) < len(q): break
    l = dicos(l); return dict(l=l, aff=aff(l), t=t, s=s)
def d5(r):
    l = lignes(r, 9); m = r.sample(range(9), r.randint(2, 3)); return dict(b=bloc(csv([(a, b, '' if i in m else c, d) for i, (a, b, c, d) in enumerate(l)])))
def d6(r):
    while True:
        l = lignes(r, 10, 3); t = r.choice(TYPES[:3]); q = sorted((x[3] for x in l if x[1] == t), reverse=True)
        if len(q) > 2 and q[0] > q[1] and max(x[3] for x in l) > q[0]: break
    l = dicos(l); return dict(l=l, aff=aff(l), t=t)
def d7(r):
    while True:
        l = lignes(r, 12, 3); g = {t: [x[2] for x in l if x[1] == t] for t in TYPES[:3]}
        if min(map(len, g.values())) < 2: continue
        m = sorted((sum(v) / len(v) for v in g.values()), reverse=True)
        if m[0] - m[1] > 2 and max(g, key=lambda t: sum(g[t])) != max(g, key=lambda t: sum(g[t]) / len(g[t])): break
    l = dicos(l); return dict(l=l, aff=aff(l))
def d8(r):
    l = [list(x) for x in lignes(r, 9)]; ok = l[:6]; l[6][3] = r.choice([0, -5, 999, 2500]); l[7] = l[7][:3]; l[8][3] = r.choice([-20, 400, 7000])
    l = ok + l[6:] + r.sample(ok, 2); r.shuffle(l); return dict(b=bloc(csv(l)))
def d9(r):
    l = [r.randint(40, 70) for _ in range(r.choice([7, 9]) - 1)] + [r.randint(400, 900)]; r.shuffle(l); return dict(l=l)
def d10(r):
    import json
    l = [{'nom': x, 'niveau': r.randint(5, 60), 'attaques': r.sample(['charge', 'griffe', 'morsure', 'tonnerre', 'flamme', 'vague', 'racines', 'poudre'], r.randint(1, 4))} for x in r.sample(NOMS, 5)]
    return dict(j=json.dumps({'dresseur': r.choice(['Ondine', 'Pierre', 'Sacha']), 'equipe': l}))
def d11(r):
    a = r.choice(['Gare, quai 2', 'Foret, zone nord', 'Grotte, niveau 3', 'Plage, secteur est', 'Tour, dernier etage']); n = r.choice(NOMS); l = [n, f'"{a}"', str(r.randint(2, 99)), TYPE[n]]; r.shuffle(l); return dict(s=','.join(l), i=r.randint(1, 3))
def d12(r):
    l = [(r.choice(['10-19', '20-29', '30-39']), r.choice(['Bourg Palette', 'Azuria', 'Argenta']), r.choice(['feu', 'eau'])) for _ in range(14)]; return dict(l=l, aff=aff(l))

CH = 'def charger(texte):\n    lignes = texte.split("\\n")\n    noms = lignes[0].split(";")\n    table = []\n    for ligne in lignes[1:]:\n        v = ligne.split(";")\n        d = {}\n        for j in range(len(noms)):\n            d[noms[j]] = v[j]\n        table.append(d)\n    return table\n'

TP = dict(
    numero=1, label='TP Données 1', titre='Le Pokédex en fichier', univers='Pokémon', court='TPD1',
    desc='TP de Python en ligne pour la seconde, dans l’univers de Pokémon : lire un fichier CSV, filtrer, calculer et nettoyer des données, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Un Pokédex, ce n’est rien d’autre qu’un grand <b>tableau de données</b> : une ligne par Pokémon, une colonne par information. Celui du laboratoire a été enregistré au format CSV, un simple texte. À vous de le transformer en une table que Python sait interroger. Les notions viennent de l’atelier <a href="activite_snt_donnees_structurees.html">Données structurées</a>.</p>',
    notions=['Lire un <b>fichier CSV</b>', 'Représenter une table par une <b>liste de dictionnaires</b>', 'Convertir chaque colonne dans le bon <b>type</b>', 'Filtrer, compter, calculer une moyenne', 'Repérer les données manquantes ou fausses'],
    acquis=['`split`', 'dictionnaires', 'parcours de listes', 'accumulateur et maximum'],
    parties=[
        dict(t='Du texte au tableau', blocs=[
            lecon('Le format CSV', '<p>Dans un fichier CSV, chaque ligne est un <b>enregistrement</b>. La première contient les <b>descripteurs</b>, c’est-à-dire les noms des colonnes. Les valeurs sont séparées par un caractère, ici `;`.</p><p>En Python, trois guillemets permettent d’écrire un texte sur plusieurs lignes. `\\n` désigne le retour à la ligne.</p>',
                  't = """nom;pv\nPikachu;35\nEvoli;55"""\nlignes = t.split("\\n")\nprint(lignes)\nprint(lignes[2].split(";"))', "['nom;pv', 'Pikachu;35', 'Evoli;55']\n['Evoli', '55']"),
            question('q1', 'Lire une case', '''<p><b>Sans ordinateur</b>, qu’affiche la dernière ligne ?</p>''', 'texte = «!b»\nlignes = texte.split("\\n")\nprint(len(lignes) - 1, lignes[«i»].split(";")[«j»])',
                     ['La ligne d’indice 0 contient les descripteurs, et non un Pokémon.', 'Prenez la ligne d’indice «i», découpez-la, puis prenez la valeur d’indice «j».', 'Erreur classique : compter la ligne des descripteurs comme un enregistrement, ou commencer les indices à 1.'],
                     depart='texte = «!b»\nlignes = texte.split("\\n")\nprint(len(lignes) - 1, lignes[«i»].split(";")[«j»])', mode='tete', min=4, format='Un nombre et une valeur, séparés par une espace', donnees=d1,
                     erreurs=[('t = «!b»\nl = t.split("\\n")\nprint(len(l), l[«i»].split(";")[«j»])', 'La valeur est juste. Mais le programme retire 1, pour ne pas compter les descripteurs.'), ('t = «!b»\nl = t.split("\\n")\nprint(len(l) - 1, l[«i» + 1].split(";")[«j»])', 'Vous avez pris la ligne suivante. L’indice 0 est celui des descripteurs.')],
                     apres='Un tableur comme LibreOffice Calc fait ce découpage quand il ouvre un fichier CSV.'),
            question('q2', 'Le total des PV', '''<p>Affichez la somme des PV de tous les Pokémon de ce fichier. Les PV sont dans la troisième colonne.</p>''',
                     'texte = «!b»\nlignes = texte.split("\\n")\ntotal = 0\nfor i in range(1, len(lignes)):\n    v = lignes[i].split(";")\n    total = total + int(v[2])\nprint(total)',
                     ['Un accumulateur, et un parcours des lignes qui saute la première.', 'Pour chaque ligne : `v = ligne.split(";")`. Les PV sont `v[2]`, mais c’est encore un texte.', 'Erreur classique : oublier `int`. Le type compte : on ne peut pas additionner un nombre et un texte.'],
                     depart='texte = «!b»\nlignes = texte.split("\\n")\ntotal = 0\n# À compléter\n\nprint(total)', min=5, donnees=d2,
                     erreurs=[('t = «!b»\nprint(sum(int(x.split(";")[3]) for x in t.split("\\n")[1:]))', 'C’est le total des attaques. Les PV sont à l’indice 2.'), ('t = «!b»\nprint(sum(int(x.split(";")[2]) for x in t.split("\\n")[2:]))', 'Il manque le premier Pokémon : commencez à l’indice 1.')],
                     apres='`lignes[1:]` donne toutes les lignes sauf la première : `for ligne in lignes[1:]:` évite les indices.'),
            lecon('Une liste de dictionnaires', '<p>`v[2]` est peu lisible. Il vaut mieux représenter chaque Pokémon par un <b>dictionnaire</b>, dont les clés sont les descripteurs. La table devient une liste de dictionnaires.</p>',
                  'table = [{"nom": "Pikachu", "pv": "35"},\n         {"nom": "Evoli", "pv": "55"}]\nprint(table[1]["nom"])\nfor p in table:\n    print(p["nom"], int(p["pv"]) + 10)', 'Evoli\nPikachu 45\nEvoli 65'),
            question('q3', 'La fonction charger', '''<p>Écrivez la fonction `charger(texte)`, qui transforme un CSV en liste de dictionnaires. Elle doit marcher <b>quel que soit l’ordre des colonnes</b> : les clés sont lues dans la première ligne.</p><p>Affichez le nom, puis les PV du Pokémon d’indice «i» de la table.</p>''',
                     'texte = «!b»\n\n' + CH + '\ntable = charger(texte)\nprint(table[«i»]["nom"], table[«i»]["pv"])',
                     ['Pour chaque ligne : créer un dictionnaire vide, le remplir colonne par colonne, puis l’ajouter à la table.', 'La colonne j a pour nom `noms[j]` et pour valeur `v[j]` : `d[noms[j]] = v[j]`.', 'Erreur classique : créer le dictionnaire `d` avant la grande boucle. Toutes les lignes désigneraient le même dictionnaire.'],
                     depart='texte = «!b»\n\ndef charger(texte):\n    lignes = texte.split("\\n")\n    noms = lignes[0].split(";")\n    table = []\n    for ligne in lignes[1:]:\n        v = ligne.split(";")\n        d = {}\n        # À compléter : remplir d\n\n        table.append(d)\n    return table\n\ntable = charger(texte)\nprint(table[«i»]["nom"], table[«i»]["pv"])', min=7, format='Un nom et un nombre, séparés par une espace', donnees=d3,
                     erreurs=[('t = «!b»\nl = [x.split(";") for x in t.split("\\n")]\nn = l[0].index("nom")\np = l[0].index("pv")\nprint(l[-1][n], l[-1][p])', 'C’est le dernier Pokémon du fichier : le dictionnaire `d` doit être créé <b>dans</b> la boucle, à chaque ligne.'), ('t = «!b»\nl = [x.split(";") for x in t.split("\\n")]\nn = l[0].index("nom")\np = l[0].index("pv")\nprint(l[«i»][n], l[«i»][p])', 'Vous avez compté les descripteurs comme une ligne. La table ne contient que les Pokémon, à partir de l’indice 0.')],
                     apres='Cette fonction charge n’importe quel fichier CSV : stations de vélos, élèves, films… Gardez-la.'),
        ]),
        dict(t='Interroger la table', blocs=[
            question('q4', 'Un filtre', '''<p>La table est maintenant chargée, et les nombres sont convertis. Affichez la liste des <b>noms</b> des Pokémon de type <b>«!t»</b> dont l’attaque est <b>strictement supérieure à «s»</b>.</p>''',
                     'table = «l»\nnoms = []\nfor p in table:\n    if p["type"] == "«!t»" and p["attaque"] > «s»:\n        noms.append(p["nom"])\nprint(noms)',
                     ['C’est le filtre du TP 5. Seule la condition change.', 'p est un dictionnaire : `p["type"]`, `p["attaque"]`. Reliez les deux conditions par `and`.', 'Erreur classique : ajouter `p` en entier. On veut seulement son nom.'],
                     depart='table = «!aff»\nnoms = []\n# À compléter\n\nprint(noms)', min=5, format='La liste affichée, avec ou sans les crochets', donnees=d4,
                     erreurs=[('print([p["nom"] for p in «l» if p["type"] == "«!t»"])', 'Vous avez oublié la condition sur l’attaque.'), ('print([p["nom"] for p in «l» if p["attaque"] > «s»])', 'Vous avez oublié la condition sur le type.'), ('print([p["nom"] for p in «l» if p["type"] == "«!t»" or p["attaque"] > «s»])', 'Il faut les deux conditions à la fois : `and`, et non `or`.')],
                     apres='Chaque recherche avancée sur un site (prix maximum, marque, couleur) est un filtre de ce type.'),
            question('q5', 'Des cases vides', '''<p>Certains PV n’ont pas été relevés : la case est vide. Affichez le <b>nombre de cases vides</b>, puis la <b>moyenne</b> des PV connus (en nombre entier, avec `//`).</p>''',
                     'texte = «!b»\nvides = 0\ntotal = 0\nnb = 0\nfor ligne in texte.split("\\n")[1:]:\n    v = ligne.split(";")\n    if v[2] == "":\n        vides = vides + 1\n    else:\n        total = total + int(v[2])\n        nb = nb + 1\nprint(vides, total // nb)',
                     ['Une case vide donne le texte `""`. Il faut la tester <b>avant</b> de convertir.', 'Trois variables : le nombre de cases vides, le total, et le nombre de valeurs connues.', 'Erreur classique : diviser par le nombre total de Pokémon. La moyenne serait trop basse.'],
                     depart='texte = «!b»\nvides = 0\ntotal = 0\nnb = 0\nfor ligne in texte.split("\\n")[1:]:\n    v = ligne.split(";")\n    # À compléter\n\nprint(vides, total // nb)', bug=True, min=6, format='Deux nombres, séparés par une espace', donnees=d5,
                     erreurs=[('t = [x.split(";")[2] for x in («!b»).split("\\n")[1:]]\nprint(t.count(""), sum(int(x) for x in t if x) // len(t))', 'Vous avez divisé par le nombre total de Pokémon. Divisez par le nombre de valeurs <b>connues</b>.')],
                     apres='Remplacer une case vide par 0 fausserait la moyenne. Une donnée manquante n’est pas un zéro.'),
            question('q6', 'Le champion du type', '''<p>Affichez le nom et l’attaque du Pokémon de type <b>«!t»</b> qui a la plus grande attaque.</p>''',
                     'table = «l»\nmaxi = -1\nnom = ""\nfor p in table:\n    if p["type"] == "«!t»" and p["attaque"] > maxi:\n        maxi = p["attaque"]\n        nom = p["nom"]\nprint(nom, maxi)',
                     ['Un champion provisoire, mais réservé aux Pokémon du bon type.', 'Gardez deux variables, la meilleure attaque et le nom. Mettez-les à jour ensemble.', 'Erreur classique : partir du premier Pokémon de la table. Il n’est peut-être pas du bon type. Partez plutôt de −1.'],
                     depart='table = «!aff»\nmaxi = -1\nnom = ""\n# À compléter\n\nprint(nom, maxi)', min=5, format='Un nom et un nombre, séparés par une espace', donnees=d6,
                     erreurs=[('p = max(«l», key=lambda p: p["attaque"])\nprint(p["nom"], p["attaque"])', 'C’est le champion de toute la table. Il n’est pas de type «!t».')],
                     apres='Filtrer puis chercher un maximum : deux opérations simples, combinées en une seule boucle.'),
        ]),
        dict(t='Le rapport du professeur', blocs=[
            question('q7', 'Moyenne par groupe', '''<p>Quel <b>type</b> a la meilleure <b>moyenne</b> de PV ? Affichez ce type, puis sa moyenne en nombre entier (avec `//`).</p><p>Il faut deux dictionnaires : le total des PV par type, et le nombre de Pokémon par type.</p>''',
                     'table = «l»\ntotal = {}\nnb = {}\nfor p in table:\n    t = p["type"]\n    if t not in nb:\n        nb[t] = 0\n        total[t] = 0\n    nb[t] = nb[t] + 1\n    total[t] = total[t] + p["pv"]\n\nmeilleur = "feu"\nfor t in nb:\n    if total[t] / nb[t] > total[meilleur] / nb[meilleur]:\n        meilleur = t\nprint(meilleur, total[meilleur] // nb[meilleur])',
                     ['Commencez par remplir les deux dictionnaires, avec le comptage vu au TP Internet 2. Affichez-les.', 'La moyenne du type t est `total[t] / nb[t]`. Cherchez ensuite le maximum.', 'Erreur classique : comparer les totaux. Un type qui a beaucoup de Pokémon aurait un grand total, même s’ils sont faibles.'],
                     depart='table = «!aff»\ntotal = {}\nnb = {}\nfor p in table:\n    t = p["type"]\n    if t not in nb:\n        nb[t] = 0\n        total[t] = 0\n    # À compléter\n\n# À compléter : chercher la meilleure moyenne\n', min=9, format='Un type et un nombre, séparés par une espace', donnees=d7,
                     erreurs=[('g = {}\nfor p in «l»: g.setdefault(p["type"], []).append(p["pv"])\nk = max(g, key=lambda t: sum(g[t]))\nprint(k, sum(g[k]) // len(g[k]))', 'C’est le type qui a le plus grand <b>total</b>. Comparez les moyennes.'), ('g = {}\nfor p in «l»: g.setdefault(p["type"], []).append(p["pv"])\nk = max(g, key=lambda t: sum(g[t]) / len(g[t]))\nprint(k, sum(g[k]))', 'Le type est juste, mais vous affichez le total au lieu de la moyenne.')],
                     apres='Les tableurs appellent cela un tableau croisé. C’est l’activité « Regrouper et calculer » de l’atelier.'),
            question('q8', 'Le grand nettoyage', '''<p>Ce fichier a été rempli trop vite. Écartez, <b>dans cet ordre</b>, les lignes :</p><ol><li>qui n’ont pas exactement 4 valeurs ;</li><li>dont l’attaque n’est pas comprise entre 1 et 300 ;</li><li>qui répètent un Pokémon déjà gardé (même nom).</li></ol><p>Affichez le nombre de Pokémon <b>gardés</b>, puis le <b>total</b> de leurs attaques.</p>''',
                     'texte = «!b»\nnoms = []\ntotal = 0\nfor ligne in texte.split("\\n")[1:]:\n    v = ligne.split(";")\n    if len(v) == 4:\n        attaque = int(v[3])\n        if 1 <= attaque <= 300 and v[0] not in noms:\n            noms.append(v[0])\n            total = total + attaque\nprint(len(noms), total)',
                     ['Testez une règle à la fois, et affichez les lignes écartées pour vérifier.', 'Vérifiez `len(v) == 4` avant de lire `v[3]`. Gardez la liste des noms déjà vus.', 'Erreur classique : lire `v[3]` d’une ligne trop courte. Python signale une `IndexError`.'],
                     depart='texte = «!b»\nnoms = []       # Pokémon gardés\ntotal = 0\n# À compléter\n\nprint(len(noms), total)', min=10, format='Deux nombres, séparés par une espace', donnees=d8,
                     erreurs=[('l = [x.split(";") for x in («!b»).split("\\n")[1:]]\na = [int(v[3]) for v in l if len(v) == 4 and 1 <= int(v[3]) <= 300]\nprint(len(a), sum(a))', 'Il reste des doublons : un Pokémon ne doit être compté qu’une fois.'), ('l = {x.split(";")[0]: x.split(";") for x in («!b»).split("\\n")[1:]}\na = [int(v[3]) for v in l.values() if len(v) == 4]\nprint(len(a), sum(a))', 'Certaines attaques sont impossibles : elles doivent être entre 1 et 300.')],
                     apres='Les spécialistes des données passent souvent plus de temps à nettoyer qu’à calculer. Une donnée fausse donne un résultat faux, même avec un programme parfait.'),
        ]),
        dict(t='Le laboratoire du Professeur', plus=True, blocs=[
            question('q9', '★ Moyenne ou médiane ?', '''<p>La <b>médiane</b> partage les valeurs en deux moitiés : autant de valeurs au-dessous qu’au-dessus. `sorted(l)` renvoie la liste triée. Le nombre de valeurs étant impair, la médiane est celle du milieu.</p><p>Affichez la <b>moyenne</b> (avec `//`), puis la <b>médiane</b> de «l».</p>''',
                     'l = «l»\nt = sorted(l)\nprint(sum(l) // len(l), t[len(t) // 2])',
                     ['Triez d’abord la liste dans une nouvelle variable.', 'L’indice du milieu est `len(t) // 2`.', 'Erreur classique : prendre le milieu de la liste non triée.'],
                     min=4, format='Deux nombres, séparés par une espace', donnees=d9,
                     erreurs=[('l = «l»\nprint(sum(l) // len(l), l[len(l) // 2])', 'La liste n’est pas triée : ce n’est pas la médiane.')],
                     apres='Une seule valeur extrême (un Pokémon légendaire ?) suffit à fausser la moyenne. La médiane, elle, ne bouge presque pas.'),
            question('q10', '★ Le format JSON', '''<p>Beaucoup de sites échangent leurs données en <b>JSON</b>, qui ressemble aux dictionnaires de Python. `json.loads(texte)` le convertit. Ici, le résultat est un dictionnaire, dont la clé `"equipe"` contient une liste de Pokémon. Chacun a un nom, un niveau et une liste d’attaques.</p><p>Affichez le <b>niveau total</b> de l’équipe, puis le nom du Pokémon qui a le plus grand <b>niveau</b>.</p>''',
                     'import json\ntexte = """«!j»"""\nd = json.loads(texte)\ntotal = 0\nm = d["equipe"][0]\nfor p in d["equipe"]:\n    total = total + p["niveau"]\n    if p["niveau"] > m["niveau"]:\n        m = p\nprint(total, m["nom"])',
                     ['Affichez `d`, puis `d["equipe"]`, puis `d["equipe"][0]`, pour comprendre les niveaux d’emboîtement.', 'Parcourez `d["equipe"]`. Chaque élément est un dictionnaire.', 'Erreur classique : parcourir `d` lui-même. On n’obtiendrait que ses clés.'],
                     depart='import json\ntexte = """«!j»"""\nd = json.loads(texte)\n\n# À compléter\n', min=6, format='Un nombre et un nom, séparés par une espace', donnees=d10,
                     erreurs=[('import json\ne = json.loads("""«!j»""")["equipe"]\nprint(sum(p["niveau"] for p in e), max(e, key=lambda p: len(p["attaques"]))["nom"])', 'Le total est juste, mais ce n’est pas le Pokémon qui a le plus grand niveau.')],
                     apres='Un CSV est un tableau. Le JSON permet des structures emboîtées, comme une liste d’attaques dans chaque Pokémon.'),
            question('q11', '★ La virgule piégée', '''<p>Dans ce fichier, le séparateur est la virgule. Or une valeur contient elle-même une virgule. Elle est donc entourée de guillemets :</p><p>`«!s»`</p><p>Avec `split(",")`, cette valeur serait coupée en deux. Écrivez la fonction `decouper(ligne)` qui ne coupe pas à l’intérieur des guillemets, et qui les retire. Affichez la valeur d’indice <b>«i»</b>.</p>''',
                     'ligne = \'«!s»\'\n\ndef decouper(ligne):\n    valeurs = []\n    mot = ""\n    dedans = False\n    for c in ligne:\n        if c == \'"\':\n            dedans = not dedans\n        elif c == "," and not dedans:\n            valeurs.append(mot)\n            mot = ""\n        else:\n            mot = mot + c\n    valeurs.append(mot)\n    return valeurs\n\nprint(decouper(ligne)[«i»])',
                     ['Lisez la ligne caractère par caractère, avec une variable qui dit si vous êtes entre guillemets.', 'Un guillemet inverse cette variable : `dedans = not dedans`. Une virgule ne sépare que si `dedans` vaut `False`.', 'Erreur classique : oublier d’ajouter le dernier mot après la boucle.'],
                     depart='ligne = \'«!s»\'\n\ndef decouper(ligne):\n    valeurs = []\n    mot = ""\n    dedans = False\n    # À compléter\n\n    return valeurs\n\nprint(decouper(ligne))\nprint(decouper(ligne)[«i»])', bug=True, min=9, donnees=d11,
                     apres='Le module `csv` de Python fait ce travail. Vous savez maintenant pourquoi il existe.'),
            question('q12', '★ Anonyme, vraiment ?', '''<p>On a retiré les noms des dresseurs. Il reste la tranche d’âge, la ville et le type préféré. Une personne est <b>reconnaissable</b> si sa combinaison des trois n’appartient qu’à une seule ligne.</p><p>Un triplet comme `("20-29", "Azuria", "eau")` est un <b>tuple</b> : il peut servir de clé dans un dictionnaire. Affichez le nombre de personnes reconnaissables, puis la taille du plus <b>grand</b> groupe identique.</p>''',
                     'lignes = «l»\nnb = {}\nfor x in lignes:\n    if x in nb:\n        nb[x] = nb[x] + 1\n    else:\n        nb[x] = 1\nseuls = 0\nfor x in nb:\n    if nb[x] == 1:\n        seuls = seuls + 1\nprint(seuls, max(nb.values()))',
                     ['Comptez combien de fois apparaît chaque triplet, avec un dictionnaire.', 'Comptez ensuite les triplets dont le nombre vaut 1. `nb.values()` donne toutes les valeurs.', 'Erreur classique : compter les triplets différents, au lieu de ceux qui sont uniques.'],
                     depart='lignes = «!aff»\nnb = {}\n# À compléter\n', min=7, format='Deux nombres, séparés par une espace', donnees=d12,
                     erreurs=[('l = «l»\nprint(len(set(l)), max(l.count(x) for x in l))', 'C’est le nombre de combinaisons différentes. On veut celles qui n’apparaissent qu’une fois.')],
                     apres='Retirer les noms ne suffit pas à rendre des données anonymes. Il faut aussi regrouper : tranches d’âge plus larges, région au lieu de la ville…'),
        ]),
    ],
    cours=[
        cours('table', 'Le vocabulaire des tables', '''<ul><li><b>Table</b> (ou collection) : l’ensemble des données.</li><li><b>Enregistrement</b> : une ligne, un objet décrit.</li><li><b>Descripteur</b> : le nom d’une colonne.</li><li><b>Valeur</b> : le contenu d’une case. Elle a un <b>type</b> : nombre entier, nombre décimal, texte, booléen…</li></ul><div class="retain"><b>À retenir.</b> Un fichier CSV ne contient que du texte. C’est au programme de convertir les nombres, avec `int` ou `float`.</div>'''),
        cours('charger', 'Charger un CSV', '<pre>' + CH.replace('<', '&lt;') + '</pre><p>Chaque ligne devient un dictionnaire. La table est une liste de dictionnaires : `table[2]["nom"]` est le nom du troisième enregistrement.</p>'),
        cours('traiter', 'Les traitements de base', '''<pre># filtrer
noms = []
for p in table:
    if p["type"] == "feu":
        noms.append(p["nom"])

# moyenne
total = 0
for p in table:
    total = total + p["pv"]
moyenne = total / len(table)</pre><p>Le regroupement utilise deux dictionnaires : un total et un nombre par groupe.</p>'''),
        cours('qualite', 'La qualité des données', '''<ul><li><b>Donnée manquante</b> : une case vide n’est pas un zéro.</li><li><b>Valeur impossible</b> : un âge de 300 ans, un prix négatif.</li><li><b>Doublon</b> : la même personne enregistrée deux fois.</li><li><b>Type</b> : un numéro de téléphone est un texte, car on ne calcule pas avec, et son premier 0 compte.</li></ul>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Médiane</b> : la valeur du milieu, une fois la liste triée.</li><li><b>JSON</b> : `json.loads(texte)` donne des listes et des dictionnaires emboîtés.</li><li><b>Tuple</b> : `("a", "b")` est une suite que l’on ne peut pas modifier. Il peut servir de clé.</li><li><b>Anonymisation</b> : une combinaison rare suffit à identifier quelqu’un.</li></ul>'''),
    ],
    quiz=[
        quiz('Dans une table, une ligne est…', ['un descripteur', 'un enregistrement', 'un type', 'un séparateur'], 1, 'Chaque ligne décrit un objet.'),
        quiz('Que contient en général la première ligne d’un CSV ?', ['Le premier enregistrement', 'Les descripteurs', 'Le nombre de lignes', 'Rien'], 1, 'Ce sont les noms des colonnes.'),
        quiz('Après `v = "Evoli;55".split(";")`, que vaut `v[1]` ?', ['55 (un nombre)', '"55" (un texte)', '"Evoli"', 'Une erreur'], 1, '`split` ne donne que des textes.'),
        quiz('`table` est une liste de dictionnaires. Comment lire le nom du premier ?', ['`table["nom"][0]`', '`table[0]["nom"]`', '`table[0][nom]`', '`table.nom`'], 1, 'D’abord la ligne, puis la colonne.'),
        quiz('Il manque 2 valeurs sur 10. Par combien diviser le total pour obtenir la moyenne des valeurs connues ?', ['10', '8', '2', '12'], 1, 'On ne compte que les valeurs connues.'),
        quiz('Quel type convient à un numéro de téléphone ?', ['Entier', 'Texte', 'Décimal', 'Booléen'], 1, 'On ne calcule pas avec, et le 0 du début disparaîtrait.'),
        quiz('Un CSV séparé par des virgules contient la valeur « 3,5 ». Quel est le risque ?', ['Aucun', 'La valeur sera coupée en deux', 'Le fichier sera effacé', 'Elle sera arrondie'], 1, 'La virgule serait prise pour un séparateur.'),
        quiz('Pour calculer une moyenne par groupe, il faut connaître…', ['le total de chaque groupe', 'le nombre d’éléments de chaque groupe', 'le total et le nombre d’éléments de chaque groupe', 'la valeur la plus grande'], 2, 'Moyenne = total ÷ nombre, pour chaque groupe.'),
        quiz('★ Quelle est la médiane de 3, 5, 6, 8, 900 ?', ['184', '6', '5', '900'], 1, 'C’est la valeur du milieu. La valeur 900 n’y change rien.'),
    ])
