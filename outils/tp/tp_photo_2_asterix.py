from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Un camp romain au loin, et un Gaulois qui examine une image à la loupe">' + ciel('#f7c98b', '#fff3d9') + '''
<path d="M0 118q240-20 480-4t480-6v62H0z" fill="#8fb35a"/>
<g><path d="M60 120V80h180v40z" fill="#a8763f"/><path d="M60 80l9-12 9 12 9-12 9 12 9-12 9 12 9-12 9 12 9-12 9 12 9-12 9 12 9-12 9 12 9-12 9 12 9-12 9 12 9-12 9 12z" fill="#8a5d2e"/><path d="M136 120V92h28v28z" fill="#5b3a1a"/><path d="M70 66V34M230 66V34" stroke="#5b3a1a" stroke-width="5"/><path d="M70 34h34v20H70zM230 34h-34v20h34z" fill="#b3261e"/><path d="M80 44h14M206 44h14" stroke="#ffd66b" stroke-width="3"/></g>
<g transform="translate(470 14)"><path d="M0 0h190v128H0z" fill="#fff" stroke="#5b4630" stroke-width="5"/><path d="M8 8h174v112H8z" fill="#bfe0ef"/><path d="M8 92q60-24 110-8t64-4v40H8z" fill="#7fae52"/><path d="M60 104q-6-42 14-70 10-8 18 0 20 28 14 70z" fill="#a4a9b0"/><g fill="#8a9098"><path d="M66 60h10v10H66zM86 50h10v10H86zM76 80h10v10H76zM92 76h10v10H92z"/></g></g>
<g><circle cx="610" cy="70" r="34" fill="#fff" opacity=".35"/><circle cx="610" cy="70" r="34" fill="none" stroke="#37566b" stroke-width="7"/><path d="M634 96l34 36" stroke="#37566b" stroke-width="11" stroke-linecap="round"/></g>
<g><path d="M736 146q0-46 34-46t34 46z" fill="#2b2b2b"/><path d="M748 146q0-16 22-16t22 16z" fill="#c0392b"/><circle cx="770" cy="82" r="21" fill="#ffd9b0"/><path d="M748 76q4-26 22-26t22 26z" fill="#c9ced6"/><path d="M748 70q-20-10-16-32 16 8 20 24zM792 70q20-10 16-32-16 8-20 24z" fill="#fff" stroke="#9aa3ad" stroke-width="2"/><path d="M752 90q9-8 18 0 9-8 18 0 4 12-6 10-8 0-12-7-4 7-12 7-10 2-6-10z" fill="#f2b632"/><circle cx="763" cy="81" r="2.5" fill="#222"/><circle cx="778" cy="81" r="2.5" fill="#222"/></g></svg>'''

def aff(g): return '[\n    ' + ',\n    '.join(map(repr, g)) + '\n]'
def grille(r, h, l, a=0, b=255): return [[r.randint(a, b) for _ in range(l)] for _ in range(h)]
def plages(r, n, v=(0, 1), m=6):
    l = []; c = r.choice(v)
    while len(l) < n: l += [c] * min(r.randint(1, m), n - len(l)); c = r.choice([x for x in v if x != c])
    return l
def coder(l):
    c = []
    for v in l:
        if c and c[-1][1] == v: c[-1] = (c[-1][0] + 1, v)
        else: c.append((1, v))
    return c
def d1(r):
    k = r.choice(['NB', 'RB', 'VJ']); return dict(c=[(r.randint(1, 5), k[(i + r.randint(0, 0)) % 2]) for i in range(5)])
def d2(r):
    while True:
        l = plages(r, 20, (0, 255), 7)
        if len(coder(l)) < 8: return dict(l=l)
def d3(r):
    while True:
        g = [plages(r, 16, (0, 1), 12) for _ in range(6)]; n = sum(len(coder(l)) for l in g)
        if 2 * n < 80: return dict(g=g, aff=aff(g))
NOMS = ['menhir', 'banquet', 'village', 'potion', 'sanglier', 'bateau', 'barde', 'foret', 'camp', 'serpe']
def d4(r):
    while True:
        v = (r.randint(20, 80), r.randint(20, 80)); l = []
        for n in r.sample(NOMS, 7):
            p = dict(nom=n, appareil=r.choice(['Gallo 3', 'Roma X']))
            if r.random() < .7: p['gps'] = (v[0] + r.randint(-9, 9), v[1] + r.randint(-9, 9)) if r.random() < .6 else (r.randint(0, 99), r.randint(0, 99))
            l.append(p)
        k = [p for p in l if 'gps' in p and abs(p['gps'][0] - v[0]) <= 5 and abs(p['gps'][1] - v[1]) <= 5]; g = [p for p in l if 'gps' in p]
        if 1 < len(k) < len(g) < 7: return dict(l=l, aff=aff(l), v=v)
def d5(r):
    h = lambda: f'{r.randint(8, 19):02d}:{r.randint(0, 59):02d}'
    while True:
        l = []
        for n in r.sample(NOMS, 7):
            a = h(); b = a if r.random() < .5 else h(); p = dict(nom=n, prise=a, modif=max(a, b))
            if r.random() < .35: p['logiciel'] = 'RetouchePlus'
            l.append(p)
        k = [p for p in l if p['modif'] > p['prise'] or 'logiciel' in p]
        if 2 <= len(k) <= 4 and k != [p for p in l if 'logiciel' in p] and k != [p for p in l if p['modif'] > p['prise']]: return dict(l=l, aff=aff(l))
def d6(r):
    g = grille(r, 6, 7); return dict(g=g, aff=aff(g), x=r.randint(1, 5), y=r.randint(1, 4))
def d7(r):
    g = grille(r, 6, 7); return dict(g=g, aff=aff(g), y=r.randint(1, 4))
def d8(r):
    while True:
        a, b = r.randint(20, 60), r.randint(150, 220); c = r.randint(2, 5); g = [[(a if x < c + r.randint(-1, 1) else b) + r.randint(-15, 15) for x in range(8)] for _ in range(6)]; s = r.randint(40, 70)
        n = sum(abs(l[x] - l[x + 1]) > s for l in g for x in range(7)); m = sum(l[x + 1] - l[x] > s for l in g for x in range(7));
        for y in r.sample(range(6), 2): g[y][7] = a
        n = sum(abs(l[x] - l[x + 1]) > s for l in g for x in range(7)); m = sum(l[x + 1] - l[x] > s for l in g for x in range(7)); v = sum(abs(g[y][x] - g[y + 1][x]) > s for y in range(5) for x in range(8))
        if n != m and n != v and v: return dict(g=g, aff=aff(g), s=s)
def d9(r):
    g = grille(r, 5, 6, 0, 20); m = r.choice([[[0, -1, 0], [-1, 5, -1], [0, -1, 0]], [[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]], [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], [[1, 2, 1], [2, 4, 2], [1, 2, 1]]]); return dict(g=g, aff=aff(g), m=m, affm=aff(m), y=r.randint(1, 3))
MOTS = ['GAULE', 'ROMAIN', 'DRUIDE', 'MENHIR', 'LUTECE', 'CESAR', 'IDEFIX', 'POTION', 'FESTIN', 'BRETON', 'NORMAND', 'SERPE', 'CERVOISE', 'POISSON']
def d10(r):
    b = ''.join(format(ord(c), '08b') for c in r.choice(MOTS)); return dict(p=[2 * r.randint(40, 110) + int(c) for c in b])
def d11(r):
    l = [r.randint(80, 120) for _ in range(12)]
    for i in r.sample(range(1, 11, 3), 2): l[i] = r.choice([0, 255])
    return dict(l=l)
def d12(r):
    g = [r.randint(0, 255) for _ in range(40)]; return dict(l=g, k=r.choice([16, 32, 40, 64, 50, 25]))

TP = dict(
    numero=2, label='TP Photo 2', titre='L’image truquée', univers='Astérix et Obélix', court='TPP2',
    desc='TP de Python en ligne pour la seconde, dans l’univers d’Astérix : compresser une image, lire ses métadonnées et programmer des filtres, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>« Ils sont fous, ces Romains ! » César fait circuler une image où l’on voit Obélix s’enfuir devant une patrouille. Personne n’y croit au village. Est-elle <b>truquée</b> ? Pour le savoir, vous allez décompresser des images, lire leurs <b>métadonnées</b>, puis programmer les <b>filtres</b> des logiciels de retouche. Les notions viennent de l’atelier <a href="activite_snt_photographie_numerique.html">Photographie numérique</a>.</p>',
    notions=['Compresser sans perte : le codage par plages', 'Calculer un taux de compression', 'Lire des <b>métadonnées</b>, tester si une clé existe', 'Calculer avec les <b>voisins</b> d’un pixel', 'Programmer un flou et une détection de contours'],
    acquis=['liste de listes', 'dictionnaires', 'tuples', 'boucles imbriquées par indices'],
    parties=[
        dict(t='Alléger les images', blocs=[
            lecon('Le codage par plages', '<p>Sur un dessin, beaucoup de pixels voisins sont identiques. Au lieu d’écrire « noir, noir, noir, noir », on écrit « 4 fois noir ». Chaque <b>plage</b> devient un couple (nombre, couleur). On peut retrouver exactement l’image : la compression est <b>sans perte</b>.</p>',
                  'plage = (4, "N")\nn, c = plage\nprint(c * n)', 'NNNN'),
            question('q1', 'Décompresser', '''<p><b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 's = ""\nfor n, c in «c»:\n    s = s + c * n\nprint(s)',
                     ['`c * n` répète le caractère c, n fois.', 'Traitez les couples dans l’ordre, et mettez les morceaux bout à bout.', 'Erreur classique : se tromper d’une unité en recopiant. Comptez le nombre total de lettres.'],
                     depart='s = ""\nfor n, c in «c»:\n    s = s + c * n\nprint(s)', mode='tete', min=3, format='Une suite de lettres', donnees=d1,
                     erreurs=[('print("".join(str(n) + c for n, c in «c»))', 'Vous avez recopié le code. Il faut répéter chaque lettre.')],
                     apres='Avant Internet, les télécopieurs envoyaient déjà les pages ainsi.'),
            question('q2', 'Compresser', '''<p>Transformez cette ligne de pixels en une liste de couples <b>(nombre, valeur)</b>, et affichez-la.</p><p>Gardez deux variables : la valeur de la plage en cours, et sa longueur. Quand la valeur change, on enregistre la plage, et on en commence une autre.</p>''',
                     'ligne = «l»\ncode = []\nv = ligne[0]\nn = 0\nfor p in ligne:\n    if p == v:\n        n = n + 1\n    else:\n        code.append((n, v))\n        v = p\n        n = 1\ncode.append((n, v))\nprint(code)',
                     ['Pour chaque pixel, deux cas : la plage continue, ou elle se termine.', 'Si `p == v`, augmentez n. Sinon : ajoutez `(n, v)` au code, puis `v = p` et `n = 1`.', 'Erreur classique : oublier la <b>dernière</b> plage. Elle doit être ajoutée après la boucle.'],
                     depart='ligne = «l»\ncode = []\nv = ligne[0]     # valeur de la plage en cours\nn = 0            # sa longueur\nfor p in ligne:\n    # À compléter\n    ...\n\nprint(code)', min=8, format='La liste affichée, avec ou sans les crochets', donnees=d2,
                     erreurs=[('c = []\nl = «l»\nv = l[0]\nn = 0\nfor p in l:\n    if p == v: n += 1\n    else:\n        c.append((n, v))\n        v = p\n        n = 1\nprint(c)', 'Il manque la dernière plage.'), ('c = []\nl = «l»\nv = l[0]\nn = 0\nfor p in l:\n    if p == v: n += 1\n    else:\n        c.append((n, v))\n        v = p\n        n = 0\nc.append((n, v))\nprint(c)', 'Les plages suivantes sont trop courtes : le pixel qui change compte déjà, donc n repart de 1.')],
                     apres='Vérifiez votre résultat : la somme des nombres doit être égale à la longueur de la ligne.'),
            question('q3', 'Est-ce rentable ?', '''<p>Sans compression, chaque pixel de cette image occupe <b>1 octet</b>. Avec le codage par plages, ligne par ligne, chaque plage occupe <b>2 octets</b>.</p><p>Affichez le poids brut, le poids compressé, puis la part <b>économisée</b>, en pourcentage entier : `round(100 * … )`.</p>''',
                     'img = «g»\nbrut = 0\nplages = 0\nfor ligne in img:\n    brut = brut + len(ligne)\n    plages = plages + 1\n    for x in range(1, len(ligne)):\n        if ligne[x] != ligne[x - 1]:\n            plages = plages + 1\ncode = 2 * plages\nprint(brut, code, round(100 * (brut - code) / brut))',
                     ['Inutile de construire le code : il suffit de compter les plages.', 'Chaque ligne a une plage au départ, et une de plus à chaque <b>changement</b> de valeur : `ligne[x] != ligne[x - 1]`.', 'Erreur classique : annoncer la part restante, au lieu de la part économisée.'],
                     depart='img = «!aff»\nbrut = 0\nplages = 0\n# À compléter\n', min=8, format='Trois nombres, séparés par des espaces', donnees=d3,
                     erreurs=[('g = «g»\nn = 2 * sum(1 + sum(a != b for a, b in zip(l, l[1:])) for l in g)\nprint(96, n, round(100 * n / 96))', 'C’est la part qui <b>reste</b>. On demande la part économisée.'), ('g = «g»\nn = 2 * sum(sum(a != b for a, b in zip(l, l[1:])) for l in g)\nprint(96, n, round(100 * (96 - n) / 96))', 'Chaque ligne a au moins une plage, même sans aucun changement.')],
                     apres='Sur une photo, les pixels voisins sont rarement identiques : ce codage l’alourdirait. Le format JPEG préfère supprimer des détails peu visibles. Il est donc <b>avec perte</b>.'),
        ]),
        dict(t='L’enquête', blocs=[
            lecon('Une clé qui n’existe pas', '<p>Les <b>métadonnées</b> sont des informations rangées dans le fichier de la photo : date, appareil, position GPS… On peut les représenter par un dictionnaire. Mais certaines peuvent manquer. Lire une clé absente provoque une erreur (`KeyError`). On teste donc d’abord avec `in`.</p>',
                  'p = {"nom": "menhir", "prise": "10:42"}\nif "gps" in p:\n    print(p["gps"])\nelse:\n    print("position inconnue")', 'position inconnue'),
            question('q4', 'Le village trahi', '''<p>Le village se trouve en <b>«v»</b>. Une photo le trahit si elle contient une position GPS qui en est <b>proche</b> : un écart d’au plus 5 sur la première coordonnée, et d’au plus 5 sur la seconde. `abs(x)` donne la valeur absolue.</p><p>Affichez les noms des photos à ne surtout pas publier.</p>''',
                     'photos = «l»\na, b = «v»\ndanger = []\nfor p in photos:\n    if "gps" in p:\n        x, y = p["gps"]\n        if abs(x - a) <= 5 and abs(y - b) <= 5:\n            danger.append(p["nom"])\nprint(danger)',
                     ['Deux conditions à la suite : la position existe-t-elle ? Est-elle proche ?', '`if "gps" in p:`, puis, à l’intérieur, `x, y = p["gps"]`.', 'Erreur classique : lire `p["gps"]` sans vérifier que la clé existe.'],
                     depart='photos = «!aff»\na, b = «v»\ndanger = []\n# À compléter\n\nprint(danger)', min=7, format='La liste affichée, avec ou sans les crochets', donnees=d4,
                     erreurs=[('print([p["nom"] for p in «l» if "gps" in p])', 'Toutes les positions ne sont pas proches du village. Calculez les écarts.')],
                     apres='Beaucoup de réseaux sociaux effacent la position à la publication. Mais un envoi direct du fichier la conserve souvent.'),
            question('q5', 'Les images suspectes', '''<p>Une image est <b>suspecte</b> si elle a été modifiée <b>après</b> la prise de vue, ou si elle porte la trace d’un <b>logiciel</b>. Les heures sont des textes comme `"09:30"` : avec ce format, on peut les comparer directement avec `>`.</p><p>Affichez les noms des images suspectes.</p>''',
                     'photos = «l»\nsuspectes = []\nfor p in photos:\n    if p["modif"] > p["prise"] or "logiciel" in p:\n        suspectes.append(p["nom"])\nprint(suspectes)',
                     ['Deux raisons d’être suspecte : il suffit que l’une soit vraie.', '`p["modif"] > p["prise"] or "logiciel" in p`.', 'Erreur classique : ajouter deux fois une image qui remplit les deux conditions, avec deux `if` séparés.'],
                     depart='photos = «!aff»\nsuspectes = []\n# À compléter\n\nprint(suspectes)', min=6, format='La liste affichée, avec ou sans les crochets', donnees=d5,
                     erreurs=[('print([p["nom"] for p in «l» if p["modif"] > p["prise"] and "logiciel" in p])', 'Il suffit de l’une des deux conditions : `or`.'), ('print([p["nom"] for p in «l» if "logiciel" in p])', 'Vous avez oublié les images modifiées après la prise de vue.'), ('print([p["nom"] for p in «l» if p["modif"] > p["prise"]])', 'Vous avez oublié les images qui portent la trace d’un logiciel.')],
                     apres='Suspecte ne veut pas dire fausse : on a pu seulement recadrer. Et des métadonnées peuvent elles-mêmes être falsifiées. Il faut croiser avec d’autres sources.'),
        ]),
        dict(t='Les filtres', blocs=[
            question('q6', 'Un pixel et ses voisins', '''<p>Pour flouter, on remplace chaque pixel par la <b>moyenne</b> du carré de 3 × 3 dont il est le centre : lui-même et ses 8 voisins.</p><p>Écrivez la fonction `flou(y, x)`, qui renvoie cette moyenne (avec `//`). Affichez `flou(«y», «x»)`.</p>''',
                     'img = «g»\n\ndef flou(y, x):\n    s = 0\n    for dy in range(-1, 2):\n        for dx in range(-1, 2):\n            s = s + img[y + dy][x + dx]\n    return s // 9\n\nprint(flou(«y», «x»))',
                     ['Il faut additionner 9 valeurs : les lignes y − 1, y et y + 1, et les colonnes x − 1, x et x + 1.', 'Deux petites boucles : `for dy in range(-1, 2):`, qui prend les valeurs −1, 0 et 1. Faites de même pour `dx`.', 'Erreur classique : écrire `range(-1, 1)`. La valeur 1 serait oubliée.'],
                     depart='img = «!aff»\n\ndef flou(y, x):\n    s = 0\n    # À compléter\n\n    return s // 9\n\nprint(flou(«y», «x»))', min=7, donnees=d6,
                     erreurs=[('g = «g»\nprint((sum(g[«y» + a][«x» + b] for a in (-1, 0, 1) for b in (-1, 0, 1)) - g[«y»][«x»]) // 8)', 'Le pixel du centre compte aussi : il y a 9 valeurs.'), ('g = «g»\nprint(sum(g[«y» + a][«x» + b] for a in (-1, 0) for b in (-1, 0)) // 9)', '`range(-1, 1)` s’arrête à 0. Il faut `range(-1, 2)`.'), ('g = «g»\nx, y = «y», «x»\nprint(sum(g[a][b] for a in range(y - 1, y + 2) for b in range(x - 1, x + 2) if a < len(g) and b < len(g[0])) // 9)', 'Vous avez inversé la ligne et la colonne.')],
                     apres='Un flou plus fort utilise un carré plus grand.'),
            question('q7', 'Flouter toute l’image', '''<p>Appliquez ce flou à toute l’image. Les pixels du <b>bord</b> n’ont pas 8 voisins : on les laisse inchangés. Le résultat doit aller dans une <b>nouvelle</b> image.</p><p>Affichez la ligne d’indice <b>«y»</b> du résultat.</p>''',
                     'img = «g»\nh = len(img)\nl = len(img[0])\n\ndef flou(y, x):\n    s = 0\n    for dy in range(-1, 2):\n        for dx in range(-1, 2):\n            s = s + img[y + dy][x + dx]\n    return s // 9\n\nres = []\nfor y in range(h):\n    nouvelle = []\n    for x in range(l):\n        if y == 0 or y == h - 1 or x == 0 or x == l - 1:\n            nouvelle.append(img[y][x])\n        else:\n            nouvelle.append(flou(y, x))\n    res.append(nouvelle)\nprint(res[«y»])',
                     ['Parcourez l’image par indices, et traitez deux cas : le bord, et l’intérieur.', 'Un pixel est au bord si `y == 0 or y == h - 1 or x == 0 or x == l - 1`.', 'Erreur classique : modifier `img` directement. Les pixels suivants seraient calculés avec des valeurs déjà floutées.'],
                     depart='img = «!aff»\nh = len(img)\nl = len(img[0])\n\n# Recopiez ici votre fonction flou\n\nres = []\n# À compléter\n\nprint(res[«y»])', bug=True, min=10, format='La liste affichée, avec ou sans les crochets', donnees=d7,
                     erreurs=[('g = «g»\nfor y in range(1, len(g) - 1):\n    for x in range(1, len(g[0]) - 1):\n        g[y][x] = sum(g[y + a][x + b] for a in (-1, 0, 1) for b in (-1, 0, 1)) // 9\nprint(g[«y»])', 'Vous modifiez l’image pendant le calcul. Rangez le résultat dans une nouvelle image.')],
                     apres='Le mode « portrait » d’un téléphone floute l’arrière-plan avec ce principe, après avoir repéré la personne.'),
            question('q8', 'La trace du montage', '''<p>Un collage laisse des <b>contours</b> anormaux. Il y a un contour entre deux pixels <b>voisins sur une même ligne</b> si l’écart de leurs valeurs, en valeur absolue, est <b>strictement supérieur à «s»</b>.</p><p>Affichez le nombre de contours, puis l’indice de la <b>ligne</b> qui en a le plus (la première en cas d’égalité).</p>''',
                     'img = «g»\ntotal = 0\nmaxi = -1\nfor y in range(len(img)):\n    n = 0\n    for x in range(len(img[0]) - 1):\n        if abs(img[y][x] - img[y][x + 1]) > «s»:\n            n = n + 1\n    total = total + n\n    if n > maxi:\n        maxi = n\n        meilleure = y\nprint(total, meilleure)',
                     ['Comptez d’abord les contours de chaque ligne, puis ajoutez ce nombre au total.', 'Comparez `img[y][x]` à `img[y][x + 1]`. La boucle sur x s’arrête donc un cran plus tôt.', 'Erreur classique : oublier `abs`. Un passage du clair au sombre donne un écart négatif.'],
                     depart='img = «!aff»\ntotal = 0\nmaxi = -1\n# À compléter\n', min=9, format='Deux nombres, séparés par une espace', donnees=d8,
                     erreurs=[('n = [sum(b - a > «s» for a, b in zip(l, l[1:])) for l in «g»]\nprint(sum(n), n.index(max(n)))', 'Il manque des contours : un passage du clair au sombre compte aussi. Utilisez `abs`.')],
                     apres='L’image de César est bien un montage ! Une voiture autonome utilise aussi la détection de contours, pour repérer les bords de la route.'),
        ]),
        dict(t='La potion des experts', plus=True, blocs=[
            question('q9', '★ La convolution', '''<p>Tous ces filtres ont la même forme. On multiplie chacun des 9 pixels par un <b>coefficient</b>, lu dans une petite matrice m, et on additionne. Selon les coefficients, on obtient un flou, une image plus nette, ou des contours.</p><p>Calculez ce résultat pour les pixels de la ligne <b>«y»</b>, <b>sans les deux bords</b>, et affichez la liste obtenue. Il n’y a pas de division ici.</p>''',
                     'img = «g»\nm = «m»\nres = []\nfor x in range(1, len(img[0]) - 1):\n    s = 0\n    for i in range(3):\n        for j in range(3):\n            s = s + m[i][j] * img[«y» + i - 1][x + j - 1]\n    res.append(s)\nprint(res)',
                     ['C’est le flou, avec une multiplication en plus.', 'Si i et j vont de 0 à 2, le pixel correspondant est `img[«y» + i - 1][x + j - 1]`.', 'Erreur classique : décaler les indices de l’image, mais pas ceux de la matrice.'],
                     depart='img = «!aff»\nm = «!affm»\nres = []\n# À compléter\n\nprint(res)', min=8, format='La liste affichée, avec ou sans les crochets', donnees=d9,
                     erreurs=[('g = «g»\nprint([sum(«m»[i][j] * g[i][x + j - 1] for i in range(3) for j in range(3)) for x in range(1, len(g[0]) - 1)])', 'Le carré doit être centré sur la ligne «y».')],
                     apres='Les réseaux de neurones qui reconnaissent des images sont dits « convolutifs » : ils apprennent eux-mêmes les coefficients de ces matrices.'),
            question('q10', '★ Le message invisible', '''<p>Un espion a caché un mot dans une image, par <b>stéganographie</b>. Il a modifié le dernier bit de chaque pixel : la différence, de 1 au plus, est invisible. Si la valeur est paire, le bit caché est 0. Si elle est impaire, c’est 1.</p><p>Récupérez les bits, groupez-les par <b>8</b>, et convertissez chaque groupe en lettre : `chr(int(groupe, 2))`.</p>''',
                     'pixels = «p»\nbits = ""\nfor p in pixels:\n    bits = bits + str(p % 2)\nmot = ""\nfor i in range(0, len(bits), 8):\n    mot = mot + chr(int(bits[i:i + 8], 2))\nprint(mot)',
                     ['Le bit caché est le reste de la division par 2.', 'Une fois la chaîne de bits formée, découpez-la avec un pas de 8 : `bits[i:i + 8]`.', 'Erreur classique : additionner les bits au lieu de les mettre bout à bout. Convertissez-les en texte avec `str`.'],
                     depart='pixels = «p»\nbits = ""\n# À compléter\n', min=7, format='Un mot', donnees=d10,
                     apres='Une photo de 12 Mpx pourrait cacher ainsi plusieurs romans. La compression JPEG, elle, détruit le message.'),
            question('q11', '★ Effacer les poussières', '''<p>Des grains de poussière ont laissé des pixels tout noirs ou tout blancs. La moyenne les étalerait. Le <b>filtre médian</b> les fait disparaître : on remplace chaque valeur par la <b>médiane</b> d’elle-même et de ses deux voisines.</p><p>La première et la dernière valeur ne changent pas. Affichez la ligne filtrée.</p>''',
                     'l = «l»\nres = [l[0]]\nfor i in range(1, len(l) - 1):\n    t = sorted([l[i - 1], l[i], l[i + 1]])\n    res.append(t[1])\nres.append(l[-1])\nprint(res)',
                     ['La médiane de trois valeurs est celle du milieu, une fois les valeurs triées.', '`sorted([l[i - 1], l[i], l[i + 1]])[1]`.', 'Erreur classique : ranger le résultat dans la liste de départ. Les calculs suivants seraient faussés.'],
                     depart='l = «l»\nres = [l[0]]\n# À compléter\n\nprint(res)', min=6, format='La liste affichée, avec ou sans les crochets', donnees=d11,
                     erreurs=[('l = «l»\nprint([l[0]] + [(a + b + c) // 3 for a, b, c in zip(l, l[1:], l[2:])] + [l[-1]])', 'C’est la moyenne : les poussières sont étalées, et non effacées.')],
                     apres='La médiane ignore les valeurs extrêmes. Vous l’aviez déjà constaté avec les PV des Pokémon.'),
            question('q12', '★ Perdre sans que cela se voie', '''<p>La compression <b>avec perte</b> réduit le nombre de valeurs possibles. Remplacez chaque valeur v par le multiple de <b>«k»</b> immédiatement inférieur ou égal : `v // «k» * «k»`.</p><p>Affichez le nombre de valeurs <b>différentes</b> avant, puis après, puis l’<b>erreur</b> maximale commise. `set(liste)` élimine les doublons.</p>''',
                     'l = «l»\nres = []\nerreur = 0\nfor v in l:\n    n = v // «k» * «k»\n    res.append(n)\n    if v - n > erreur:\n        erreur = v - n\nprint(len(set(l)), len(set(res)), erreur)',
                     ['Construisez la liste des nouvelles valeurs, en gardant la plus grande différence.', '`len(set(l))` donne le nombre de valeurs différentes.', 'Erreur classique : croire que `v // «k» * «k»` redonne v. La division entière a perdu le reste.'],
                     depart='l = «l»\nres = []\nerreur = 0\n# À compléter\n', min=6, format='Trois nombres, séparés par des espaces', donnees=d12,
                     apres='Moins de valeurs différentes, donc des plages plus longues et un fichier plus petit. Le format JPEG applique cette idée aux détails fins de l’image.'),
        ]),
    ],
    cours=[
        cours('rle', 'Compresser', '''<ul><li><b>Sans perte</b> : on retrouve exactement l’original. Exemples : codage par plages, PNG, ZIP.</li><li><b>Avec perte</b> : on supprime des détails peu visibles. Exemple : JPEG.</li></ul><p>Part économisée = (poids brut − poids compressé) ÷ poids brut.</p>'''),
        cours('meta', 'Les métadonnées', '''<p>Ce sont des données qui décrivent la photo : date, heure, appareil, réglages, position GPS, logiciel…</p><pre>if "gps" in photo:
    print(photo["gps"])</pre><div class="retain"><b>À retenir.</b> Elles aident à classer et à vérifier une image, mais elles peuvent révéler un domicile. On peut les supprimer avant de partager.</div>'''),
        cours('voisins', 'Les voisins d’un pixel', '''<pre>for dy in range(-1, 2):
    for dx in range(-1, 2):
        print(img[y + dy][x + dx])</pre><p>`dy` et `dx` prennent les valeurs −1, 0 et 1. Il faut exclure les bords de l’image, qui n’ont pas tous leurs voisins.</p>'''),
        cours('verifier', 'Vérifier une image', '''<ol><li>Qui la publie, et quand ?</li><li>Le lieu et la date sont-ils cohérents ?</li><li>Que donne une recherche d’image inversée ?</li><li>Y a-t-il des détails étranges : mains, reflets, ombres, texte ?</li></ol><p>Publier la photo d’une personne reconnaissable nécessite en principe son accord : c’est le <b>droit à l’image</b>.</p>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Convolution</b> : une somme pondérée des voisins, avec une matrice de coefficients.</li><li><b>Filtre médian</b> : il efface les pixels aberrants sans étaler leur valeur.</li><li><b>Stéganographie</b> : cacher l’existence même d’un message. Le chiffrement, lui, cache son contenu.</li><li><b>Quantification</b> : réduire le nombre de valeurs possibles.</li></ul>'''),
    ],
    quiz=[
        quiz('Que code `[(3, "N"), (1, "B")]` ?', ['NB', 'NNNB', 'NBBB', '3N1B'], 1, 'Trois fois N, puis une fois B.'),
        quiz('Une compression sans perte…', ['supprime des détails', 'permet de retrouver exactement l’original', 'agrandit toujours l’image', 'efface les métadonnées'], 1, 'Aucune information n’est perdue.'),
        quiz('Un fichier passe de 100 Ko à 30 Ko. Quelle part est économisée ?', ['30 %', '70 %', '130 %', '3 %'], 1, '(100 − 30) ÷ 100.'),
        quiz('Que se passe-t-il si l’on lit une clé absente d’un dictionnaire ?', ['Python renvoie 0', 'Python signale une erreur', 'Python crée la clé', 'Rien'], 1, 'C’est une `KeyError`. On teste d’abord avec `in`.'),
        quiz('Quelle métadonnée peut révéler votre adresse ?', ['La définition', 'La position GPS', 'Le format', 'Le temps de pose'], 1, 'Une photo prise chez vous contient votre position.'),
        quiz('Combien de pixels utilise-t-on pour un flou 3 × 3 ?', ['3', '6', '8', '9'], 3, 'Le pixel et ses 8 voisins.'),
        quiz('`range(-1, 2)` donne…', ['−1, 0, 1, 2', '−1, 0, 1', '−1, 2', '0, 1'], 1, 'La borne de fin est exclue.'),
        quiz('Pourquoi ranger le résultat d’un filtre dans une nouvelle image ?', ['Pour économiser la mémoire', 'Pour ne pas calculer avec des pixels déjà modifiés', 'Parce qu’une liste ne se modifie pas', 'Pour changer de format'], 1, 'Chaque calcul doit partir de l’image d’origine.'),
        quiz('★ Le filtre médian de 100, 255, 104 donne…', ['153', '255', '104', '100'], 2, 'Une fois triées : 100, 104, 255. La valeur du milieu est 104.'),
    ])
