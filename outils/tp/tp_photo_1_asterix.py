from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Un menhir gravé, et la même image découpée en gros pixels gris">' + ciel('#9fd3f2', '#eaf7ea') + '''
<path d="M0 126q240-26 480-6t480-8v58H0z" fill="#79b45a"/>
<g><path d="M54 128V84h70v44z" fill="#f2e3c0"/><path d="M40 88l49-44 49 44z" fill="#c99a3e"/><path d="M80 104h18v24H80z" fill="#6b4423"/><path d="M168 132V96h56v36z" fill="#f2e3c0"/><path d="M156 100l40-36 40 36z" fill="#c99a3e"/></g>
<path d="M312 138q-10-60 22-108 12-14 26 0 32 48 22 108z" fill="#a9adb3" stroke="#6d737b" stroke-width="3"/><path d="M334 68l12-12 12 12-12 12zM336 92h20M336 102h20" fill="none" stroke="#6d737b" stroke-width="3"/>
<g><path d="M446 78h58M490 64l16 14-16 14" fill="none" stroke="#33566b" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>
<g transform="translate(548 16)"><path d="M0 0h168v126H0z" fill="#fff" stroke="#33566b" stroke-width="5"/>
<g fill="#dfe6ea"><path d="M0 0h168v126H0z"/></g><g fill="#a9adb3"><path d="M63 21h42v21H63zM42 42h84v84H42z"/></g><g fill="#6d737b"><path d="M63 42h21v21H63zM84 63h21v21H84zM63 84h42v21H63zM42 105h21v21H42zM105 105h21v21h-21z"/></g><g fill="#79b45a"><path d="M0 105h42v21H0zM126 105h42v21h-42z"/></g>
<path d="M21 0v126M42 0v126M63 0v126M84 0v126M105 0v126M126 0v126M147 0v126M0 21h168M0 42h168M0 63h168M0 84h168M0 105h168" stroke="#fff" stroke-width="1.5"/><path d="M0 0h168v126H0z" fill="none" stroke="#33566b" stroke-width="5"/></g>
<g><circle cx="806" cy="112" r="28" fill="#f2f2ea"/><path d="M780 96l-10-22 26 8zM832 96l10-22-26 8z" fill="#2b2b2b"/><circle cx="797" cy="110" r="4" fill="#222"/><circle cx="817" cy="110" r="4" fill="#222"/><path d="M801 120h12l-6 7z" fill="#222"/><path d="M834 120q24-4 22-24" stroke="#f2f2ea" stroke-width="7" fill="none" stroke-linecap="round"/></g></svg>'''

POLICE = {'0': ['###', '#.#', '#.#', '#.#', '###'], '1': ['.#.', '##.', '.#.', '.#.', '###'], '2': ['###', '..#', '###', '#..', '###'], '3': ['###', '..#', '.##', '..#', '###'], '4': ['#.#', '#.#', '###', '..#', '..#'],
          '5': ['###', '#..', '###', '..#', '###'], '6': ['###', '#..', '###', '#.#', '###'], '7': ['###', '..#', '..#', '.#.', '.#.'], '8': ['###', '#.#', '###', '#.#', '###'], '9': ['###', '#.#', '###', '..#', '###']}
def grille(r, h, l, a=0, b=255): return [[r.randint(a, b) for _ in range(l)] for _ in range(h)]
def aff(g): return '[\n    ' + ',\n    '.join(map(repr, g)) + '\n]'
def d1(r):
    h, l = r.choice([(3, 5), (4, 5), (3, 4), (4, 6), (5, 4)]); g = grille(r, h, l)
    while True:
        x, y = r.randrange(min(h, l)), r.randrange(min(h, l))
        if x != y and g[y][x] != g[x][y]: return dict(g=g, aff=aff(g), x=x, y=y)
def d2(r):
    l, h = r.choice([(4000, 3000), (6000, 4000), (1920, 1080), (3264, 2448), (4608, 3456), (5184, 3456), (2592, 1944), (8000, 6000), (3840, 2160)]); return dict(l=l, h=h, p=r.choice([150, 200, 300]))
def d3(r): g = grille(r, 6, 8); return dict(g=g, aff=aff(g), s=r.randint(60, 180))
def d4(r): g = grille(r, 5, 7); return dict(g=g, aff=aff(g), y=r.randrange(5))
def d5(r):
    n = r.randint(100, 999); s = r.randint(90, 160); t = ['.' * 13] + ['.' + '.'.join(POLICE[c][i] for c in str(n)) + '.' for i in range(5)] + ['.' * 13]
    g = [[r.randint(max(0, s - 80), s - 1) if c == '#' else r.randint(s, min(255, s + 80)) for c in x] for x in t]; return dict(g=g, aff=aff(g), s=s, n=n)
def d6(r): l = [tuple(r.randint(0, 255) for _ in range(3)) for _ in range(6)]; return dict(l=l)
def d7(r):
    g = grille(r, 7, 8, 0, 99); x, y = r.randint(1, 4), r.randint(1, 3); return dict(g=g, aff=aff(g), x=x, y=y, l=3, h=3)
def d8(r):
    a = r.randint(40, 90); g = grille(r, 5, 7, a, a + r.randint(50, 100)); return dict(g=g, aff=aff(g), y=r.randrange(5))
def d9(r): g = grille(r, 3, 4, 0, 99); return dict(g=g, aff=aff(g))
def tache(g, x, y):
    c = g[y][x]; v = {(x, y)}; p = [(x, y)]
    for a, b in p:
        for m, n in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if 0 <= n < len(g) and 0 <= m < len(g[0]) and g[n][m] == c and (m, n) not in v: v.add((m, n)); p.append((m, n))
    return len(v)
def d10(r):
    while True:
        g = [[int(r.random() < .55) for _ in range(9)] for _ in range(7)]; x, y = r.randrange(9), r.randrange(7)
        if g[y][x] == 1 and 8 <= tache(g, x, y) < sum(map(sum, g)) - 3: return dict(g=g, aff=aff(g), x=x, y=y)
def d11(r): g = grille(r, 6, 6); return dict(g=g, aff=aff(g))
def d12(r):
    g = grille(r, 4, 6); return dict(g=g, aff=aff(g), x=r.randint(1, 4), y=r.randint(1, 2))

TP = dict(
    numero=1, label='TP Photo 1', titre='Le menhir en pixels', univers='Astérix et Obélix', court='TPP1',
    desc='TP de Python en ligne pour la seconde, dans l’univers d’Astérix : parcourir et modifier une image avec une liste de listes, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Panoramix vient d’inventer un drôle d’appareil : il transforme un menhir en <b>tableau de nombres</b> ! Chaque nombre est la luminosité d’un <b>pixel</b>, de 0 (noir) à 255 (blanc). Le barde Assurancetourix veut déjà retoucher son portrait, et un message secret se cache sur un menhir. Les notions viennent de l’atelier <a href="activite_snt_photographie_numerique.html">Photographie numérique</a>.</p>',
    notions=['Représenter une image par une <b>liste de listes</b>', 'Lire un pixel : `img[y][x]`', 'Parcourir une image avec deux boucles', 'Calculer une définition, un poids, une taille d’impression', 'Modifier une image : négatif, seuillage, contraste, recadrage'],
    acquis=['listes', 'boucles imbriquées', 'tranches', 'tuples et fonctions'],
    parties=[
        dict(t='L’image est une grille', blocs=[
            lecon('Une liste de listes', '<p>Une image est une liste de <b>lignes</b>, et chaque ligne est une liste de pixels. `img[y]` est la ligne numéro y, en partant du haut. `img[y][x]` est le pixel de la colonne x sur cette ligne. Attention à l’ordre : <b>la ligne d’abord</b>.</p>',
                  'img = [[10, 20, 30],\n       [40, 50, 60]]\nprint(img[1])\nprint(img[1][0])\nprint(len(img), "lignes,", len(img[0]), "colonnes")', '[40, 50, 60]\n40\n2 lignes, 3 colonnes'),
            question('q1', 'Lire un pixel', '''<p><b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'img = «g»\nprint(img[«y»][«x»], len(img), len(img[0]))',
                     ['Les indices commencent à 0. La première ligne est `img[0]`.', 'Prenez la ligne d’indice «y», puis, sur cette ligne, la valeur d’indice «x».', 'Erreur classique : inverser ligne et colonne.'],
                     depart='img = «!aff»\nprint(img[«y»][«x»], len(img), len(img[0]))', mode='tete', min=3, format='Trois nombres, séparés par des espaces', donnees=d1,
                     erreurs=[('img = «g»\nprint(img[«x»][«y»], len(img), len(img[0]))', 'Vous avez inversé la ligne et la colonne : le premier indice est celui de la ligne.'), ('img = «g»\nprint(img[«y»][«x»], len(img[0]), len(img))', '`len(img)` est le nombre de <b>lignes</b>.')],
                     apres='La définition s’écrit dans l’autre sens : largeur × hauteur, comme 1920 × 1080.'),
            question('q2', 'Trop lourd pour Obélix ?', '''<p>Une photo mesure <b>«l» × «h»</b> pixels. Chaque pixel occupe <b>3 octets</b>. On l’imprime à <b>«p» ppp</b> (points par pouce), et un pouce mesure 2,54 cm.</p><p>Affichez la définition en <b>mégapixels</b>, le poids brut en <b>Mo</b>, et la <b>largeur</b> imprimée en cm. Arrondissez les trois à une décimale.</p>''',
                     'l = «l»\nh = «h»\npixels = l * h\nprint(round(pixels / 10 ** 6, 1), round(pixels * 3 / 10 ** 6, 1), round(l / «p» * 2.54, 1))',
                     ['Commencez par le nombre total de pixels. Un mégapixel vaut un million de pixels.', 'Largeur en pouces : `l / «p»`. Il reste à convertir en centimètres.', 'Erreur classique : oublier les 3 octets par pixel, un pour chaque couleur.'],
                     depart='l = «l»\nh = «h»\n# À compléter\n', min=6, format='Trois nombres, séparés par des espaces. Exemple : 12.0 36.0 33.9', donnees=d2,
                     erreurs=[('p = «l» * «h»\nprint(round(p / 10 ** 6, 1), round(p / 10 ** 6, 1), round(«l» / «p» * 2.54, 1))', 'Chaque pixel occupe 3 octets.'), ('p = «l» * «h»\nprint(round(p / 10 ** 6, 1), round(p * 3 / 10 ** 6, 1), round(«l» / «p», 1))', 'La largeur est en pouces. Multipliez par 2,54.')],
                     apres='Une photo de téléphone pèse pourtant bien moins : elle est <b>compressée</b>. Ce sera le sujet du prochain TP.'),
            question('q3', 'Trop sombre ?', '''<p>Affichez la <b>luminosité moyenne</b> de cette image (avec `//`), puis le nombre de pixels <b>strictement plus sombres que «s»</b>.</p>''',
                     'img = «g»\ntotal = 0\nnb = 0\nsombres = 0\nfor ligne in img:\n    for v in ligne:\n        total = total + v\n        nb = nb + 1\n        if v < «s»:\n            sombres = sombres + 1\nprint(total // nb, sombres)',
                     ['Deux boucles imbriquées : les lignes, puis les valeurs de chaque ligne.', 'Trois variables : le total, le nombre de pixels, et le nombre de pixels sombres.', 'Erreur classique : diviser par le nombre de lignes, au lieu du nombre de pixels.'],
                     depart='img = «!aff»\ntotal = 0\nnb = 0\nsombres = 0\nfor ligne in img:\n    # À compléter\n    ...\nprint(total // nb, sombres)', bug=True, min=6, format='Deux nombres, séparés par une espace', donnees=d3,
                     erreurs=[('img = «g»\nl = sum(img, [])\nprint(sum(l) // len(img), sum(v < «s» for v in l))', 'Vous avez divisé par le nombre de lignes.'), ('l = sum(«g», [])\nprint(sum(l) // len(l), sum(v > «s» for v in l))', 'La moyenne est juste. Mais plus sombre signifie plus <b>petit</b>.')],
                     apres='Un appareil photo fait ce calcul avant chaque prise, pour régler l’exposition.'),
        ]),
        dict(t='Le laboratoire de Panoramix', blocs=[
            lecon('Fabriquer une nouvelle image', '<p>Pour transformer une image, on en construit une <b>nouvelle</b>, ligne par ligne. On crée une liste vide pour l’image, puis une liste vide <b>pour chaque ligne</b>.</p>',
                  'img = [[10, 20], [30, 40]]\nres = []\nfor ligne in img:\n    nouvelle = []\n    for v in ligne:\n        nouvelle.append(v + 1)\n    res.append(nouvelle)\nprint(res)', '[[11, 21], [31, 41]]'),
            question('q4', 'Le négatif', '''<p>Le <b>négatif</b> échange le clair et le sombre : 0 devient 255, 255 devient 0, et v devient 255 − v. Construisez l’image négative, et affichez sa ligne d’indice <b>«y»</b>.</p>''',
                     'img = «g»\nres = []\nfor ligne in img:\n    nouvelle = []\n    for v in ligne:\n        nouvelle.append(255 - v)\n    res.append(nouvelle)\nprint(res[«y»])',
                     ['Reprenez la leçon. Un seul calcul change.', 'La nouvelle valeur est `255 - v`.', 'Erreur classique : créer `nouvelle = []` avant la première boucle. Toutes les lignes se retrouveraient bout à bout.'],
                     depart='img = «!aff»\nres = []\n# À compléter\n\nprint(res[«y»])', bug=True, min=5, format='La liste affichée, avec ou sans les crochets', donnees=d4,
                     erreurs=[('print(«g»[«y»])', 'C’est la ligne d’origine.'), ('print([255 - v for v in «g»[«y» - 1]])', 'Le calcul est juste, mais ce n’est pas la bonne ligne. Les indices commencent à 0.')],
                     apres='Appliqué deux fois, le négatif redonne l’image de départ.'),
            question('q5', 'Le message du menhir', '''<p>Un <b>nombre</b> est caché dans cette image. Pour le lire, faites un <b>seuillage</b> : si la valeur est <b>strictement inférieure à «s»</b>, affichez `#`, sinon un point.</p><p>Affichez chaque ligne de l’image sous forme de texte, regardez le dessin obtenu, puis saisissez ci-dessous le nombre à trois chiffres.</p>''',
                     'img = «g»\nfor ligne in img:\n    texte = ""\n    for v in ligne:\n        if v < «s»:\n            texte = texte + "#"\n        else:\n            texte = texte + "."\n    print(texte)\n# Le nombre que l’on lit sur le dessin :\nprint(«n»)',
                     ['Pour chaque ligne, construisez un texte caractère par caractère, puis affichez-le.', '`texte = ""` au début de chaque ligne, et `print(texte)` après la boucle intérieure.', 'Erreur classique : afficher dans la boucle intérieure. Chaque pixel serait sur sa propre ligne.'],
                     depart='img = «!aff»\nfor ligne in img:\n    texte = ""\n    # À compléter\n\n    print(texte)', min=6, format='Le nombre à trois chiffres', donnees=d5,
                     apres='C’est ainsi qu’un logiciel sépare l’encre du papier, avant de reconnaître les caractères d’un document scanné.'),
            question('q6', 'De la couleur au gris', '''<p>Un pixel en couleur est un tuple <b>(rouge, vert, bleu)</b>. L’œil est plus sensible au vert. On calcule donc le gris ainsi :</p><p>gris = (299 × rouge + 587 × vert + 114 × bleu) ÷ 1000, avec `//`.</p><p>Voici une ligne de la bannière d’Abraracourcix. Affichez la liste des gris.</p>''',
                     'ligne = «l»\nres = []\nfor r, v, b in ligne:\n    res.append((299 * r + 587 * v + 114 * b) // 1000)\nprint(res)',
                     ['`for r, v, b in ligne:` sépare les trois composantes.', 'N’oubliez pas les parenthèses autour de la somme, avant la division.', 'Erreur classique : faire la moyenne simple des trois. L’image paraîtrait terne.'],
                     depart='ligne = «l»\nres = []\n# À compléter\n\nprint(res)', min=5, format='La liste affichée, avec ou sans les crochets', donnees=d6,
                     erreurs=[('print([sum(p) // 3 for p in «l»])', 'C’est la moyenne simple. Utilisez les trois coefficients.'), ('print([(299 * b + 587 * v + 114 * r) // 1000 for r, v, b in «l»])', 'Vous avez échangé le rouge et le bleu.')],
                     apres='Si les trois composantes sont égales, la couleur est déjà un gris.'),
        ]),
        dict(t='Le portrait du barde', blocs=[
            question('q7', 'Recadrer et retourner', '''<p>Le portrait officiel doit être un carré de <b>3 × 3</b> pixels, dont le coin en haut à gauche est en ligne <b>«y»</b>, colonne <b>«x»</b>. Il faut ensuite un effet <b>miroir</b> : la gauche passe à droite.</p><p>Affichez l’image obtenue. Une tranche `liste[a:b]` garde les indices de a à b − 1, et `liste[::-1]` renverse une liste.</p>''',
                     'img = «g»\nres = []\nfor ligne in img[«y»:«y» + 3]:\n    morceau = ligne[«x»:«x» + 3]\n    res.append(morceau[::-1])\nprint(res)',
                     ['Deux tranches : l’une sur les lignes, l’autre sur chaque ligne.', '`img[«y»:«y» + 3]` donne les trois lignes. Pour chacune : `ligne[«x»:«x» + 3]`, puis le miroir.', 'Erreur classique : renverser la liste des lignes. L’image serait tête en bas.'],
                     depart='img = «!aff»\nres = []\n# À compléter\n\nprint(res)', min=7, format='La liste affichée, avec ou sans les crochets', donnees=d7,
                     erreurs=[('print([l[«x»:«x» + 3] for l in «g»[«y»:«y» + 3]])', 'Le recadrage est juste. Il manque l’effet miroir.'), ('print([l[«x»:«x» + 3] for l in «g»[«y»:«y» + 3]][::-1])', 'L’image est tête en bas. Le miroir s’applique à chaque ligne.'), ('print([l[«y»:«y» + 3][::-1] for l in «g»[«x»:«x» + 3]])', 'Vous avez inversé la ligne et la colonne.')],
                     apres='Les téléphones appliquent cet effet miroir à l’écran quand vous prenez un selfie.'),
            question('q8', 'Réveiller les contrastes', '''<p>Cette photo est grisâtre : ses valeurs sont trop proches. On les <b>étire</b> pour que la plus sombre devienne 0, et la plus claire 255 :</p><p>nouvelle valeur = (v − min) × 255 ÷ (max − min), avec `//`.</p><p>Affichez le <b>min</b> et le <b>max</b> de l’image, puis la ligne d’indice <b>«y»</b> de la nouvelle image, le tout sur une seule ligne.</p>''',
                     'img = «g»\nmini = 255\nmaxi = 0\nfor ligne in img:\n    for v in ligne:\n        if v < mini:\n            mini = v\n        if v > maxi:\n            maxi = v\n\nres = []\nfor ligne in img:\n    nouvelle = []\n    for v in ligne:\n        nouvelle.append((v - mini) * 255 // (maxi - mini))\n    res.append(nouvelle)\nprint(mini, maxi, res[«y»])',
                     ['Il faut deux passages sur l’image : d’abord chercher les extrêmes, ensuite transformer.', 'Partez de `mini = 255` et `maxi = 0`. Le second parcours est celui du négatif, avec un autre calcul.', 'Erreur classique : tout faire en un seul passage. Le minimum ne serait pas encore connu.'],
                     depart='img = «!aff»\n# 1. chercher le min et le max de toute l’image\nmini = 255\nmaxi = 0\n\n# 2. construire la nouvelle image\nres = []\n\nprint(mini, maxi, res[«y»])', bug=True, min=11, format='Deux nombres puis une liste', donnees=d8,
                     erreurs=[('img = «g»\nl = img[«y»]\na = min(l)\nb = max(l)\nprint(a, b, [(v - a) * 255 // (b - a) for v in l])', 'Le min et le max doivent être cherchés dans <b>toute</b> l’image, pas dans une seule ligne.')],
                     apres='C’est le bouton « niveaux automatiques » des logiciels de retouche. Aucune information n’est ajoutée : on rend visible ce qui était déjà là.'),
        ]),
        dict(t='La serpe d’or', plus=True, blocs=[
            question('q9', '★ Un quart de tour', '''<p>Faites tourner cette image d’un quart de tour vers la <b>droite</b>. Une image de 3 lignes et 4 colonnes devient une image de 4 lignes et 3 colonnes. La <b>première colonne</b>, lue de bas en haut, devient la première ligne.</p><p>Affichez l’image obtenue.</p>''',
                     'img = «g»\nh = len(img)\nl = len(img[0])\nres = []\nfor x in range(l):\n    nouvelle = []\n    for y in range(h - 1, -1, -1):\n        nouvelle.append(img[y][x])\n    res.append(nouvelle)\nprint(res)',
                     ['La boucle extérieure porte sur les colonnes, et la boucle intérieure sur les lignes.', 'Pour aller de bas en haut : `range(h - 1, -1, -1)`.', 'Erreur classique : lire les colonnes de haut en bas. On obtient une symétrie, et non une rotation.'],
                     depart='img = «!aff»\nh = len(img)\nl = len(img[0])\nres = []\n# À compléter\n\nprint(res)', min=6, format='La liste affichée, avec ou sans les crochets', donnees=d9,
                     erreurs=[('print([list(c) for c in zip(*«g»)])', 'Vous avez lu les colonnes de haut en bas.'), ('print([list(c) for c in zip(*«g»)][::-1])', 'Vous avez tourné vers la gauche.')],
                     apres='En fait, un téléphone ne tourne pas les pixels : il note l’orientation dans les métadonnées.'),
            question('q10', '★ Le pot de peinture', '''<p>Sur cette image, 1 représente de la peinture, et 0 le fond. Obélix verse sa potion en ligne <b>«y»</b>, colonne <b>«x»</b>. Elle se répand sur toute la tache, de proche en proche, vers le haut, le bas, la gauche et la droite.</p><p>Écrivez une fonction <b>récursive</b> qui remplace les 1 par des 2. Affichez le nombre de pixels recouverts.</p>''',
                     'img = «g»\n\ndef verser(y, x):\n    if 0 <= y < len(img) and 0 <= x < len(img[0]) and img[y][x] == 1:\n        img[y][x] = 2\n        verser(y - 1, x)\n        verser(y + 1, x)\n        verser(y, x - 1)\n        verser(y, x + 1)\n\nverser(«y», «x»)\nnb = 0\nfor ligne in img:\n    nb = nb + ligne.count(2)\nprint(nb)',
                     ['La fonction ne fait rien si elle sort de l’image, ou si le pixel ne vaut pas 1.', 'Sinon, elle met 2, puis s’appelle elle-même sur les quatre voisins.', 'Erreur classique : appeler les voisins avant de changer le pixel. La fonction tournerait sans fin.'],
                     depart='img = «!aff»\n\ndef verser(y, x):\n    # À compléter\n    ...\n\nverser(«y», «x»)\nnb = 0\nfor ligne in img:\n    nb = nb + ligne.count(2)\nprint(nb)', min=7, donnees=d10,
                     erreurs=[('print(sum(l.count(1) for l in «g»))', 'Vous avez compté tous les 1. La potion ne saute pas d’une tache à l’autre.')],
                     apres='C’est l’outil « pot de peinture », mais aussi la façon dont un démineur ouvre une zone vide.'),
            question('q11', '★ Flouter un visage', '''<p>Pour cacher un visage, on <b>pixellise</b> : on découpe l’image en blocs de <b>2 × 2</b>, et on remplace chaque bloc par sa moyenne (avec `//`).</p><p>L’image mesure 6 × 6. Affichez la petite image de 3 × 3 formée par ces moyennes.</p>''',
                     'img = «g»\nres = []\nfor y in range(0, 6, 2):\n    nouvelle = []\n    for x in range(0, 6, 2):\n        s = img[y][x] + img[y][x + 1] + img[y + 1][x] + img[y + 1][x + 1]\n        nouvelle.append(s // 4)\n    res.append(nouvelle)\nprint(res)',
                     ['Parcourez les coins des blocs, avec un pas de 2 : `range(0, 6, 2)`.', 'Le bloc contient `img[y][x]`, son voisin de droite, celui du dessous, et celui en diagonale.', 'Erreur classique : diviser chaque pixel par 4 avant d’additionner. Les arrondis s’accumulent.'],
                     depart='img = «!aff»\nres = []\n# À compléter\n\nprint(res)', min=7, format='La liste affichée, avec ou sans les crochets', donnees=d11,
                     erreurs=[('g = «g»\nprint([[g[y][x] // 4 + g[y][x + 1] // 4 + g[y + 1][x] // 4 + g[y + 1][x + 1] // 4 for x in (0, 2, 4)] for y in (0, 2, 4)])', 'Faites d’abord la somme des quatre valeurs, puis une seule division.')],
                     apres='Attention : des blocs trop petits protègent mal. Des programmes savent parfois retrouver le texte ou le visage caché. Un rectangle noir est plus sûr.'),
            question('q12', '★ Le capteur de l’appareil', '''<p>Chaque cellule d’un capteur ne mesure qu’<b>une seule couleur</b>, grâce à un filtre en damier, dit de Bayer : sur les lignes paires « rouge, vert, rouge, vert… », et sur les lignes impaires « vert, bleu, vert, bleu… ».</p><p>Affichez la somme des mesures <b>rouges</b>, puis celle des <b>vertes</b>, puis celle des <b>bleues</b>.</p>''',
                     'img = «g»\nr = 0\nv = 0\nb = 0\nfor y in range(len(img)):\n    for x in range(len(img[0])):\n        if (x + y) % 2 == 1:\n            v = v + img[y][x]\n        elif y % 2 == 0:\n            r = r + img[y][x]\n        else:\n            b = b + img[y][x]\nprint(r, v, b)',
                     ['La couleur dépend de la parité de x et de y. Dessinez le début du damier.', 'Les cellules vertes sont celles où `(x + y) % 2` vaut 1. Parmi les autres, la ligne départage le rouge et le bleu.', 'Erreur classique : numéroter les lignes à partir de 1. La première ligne a l’indice 0 : elle est paire.'],
                     depart='img = «!aff»\nr = 0\nv = 0\nb = 0\n# À compléter\n\nprint(r, v, b)', min=8, format='Trois nombres, séparés par des espaces', donnees=d12,
                     erreurs=[('g = «g»\ns = lambda a, b: sum(sum(l[b::2]) for l in g[a::2])\nprint(s(1, 1), s(0, 1) + s(1, 0), s(0, 0))', 'Vous avez échangé le rouge et le bleu. La première ligne a l’indice 0.')],
                     apres='La moitié des cellules sont vertes, car l’œil y est plus sensible. Les deux couleurs manquantes de chaque pixel sont calculées à partir des voisins : c’est le <b>dématriçage</b>.'),
        ]),
    ],
    cours=[
        cours('grille', 'L’image en Python', '''<pre>img = [[10, 20, 30],
       [40, 50, 60]]</pre><table><thead><tr><th>Écriture</th><th>Sens</th></tr></thead><tbody><tr><td>`img[y]`</td><td>la ligne y, à partir du haut</td></tr><tr><td>`img[y][x]`</td><td>le pixel de la ligne y, colonne x</td></tr><tr><td>`len(img)`</td><td>la hauteur</td></tr><tr><td>`len(img[0])`</td><td>la largeur</td></tr></tbody></table><div class="retain"><b>À retenir.</b> La ligne d’abord, la colonne ensuite. Les deux commencent à 0.</div>'''),
        cours('parcours', 'Parcourir une image', '''<pre># par valeurs : pour compter ou additionner
for ligne in img:
    for v in ligne:
        total = total + v

# par indices : si la position compte
for y in range(len(img)):
    for x in range(len(img[0])):
        print(y, x, img[y][x])</pre>'''),
        cours('transformer', 'Transformer une image', '''<pre>res = []
for ligne in img:
    nouvelle = []
    for v in ligne:
        nouvelle.append(255 - v)
    res.append(nouvelle)</pre><p>La liste `nouvelle` est recréée à chaque ligne.</p>'''),
        cours('taille', 'Définition, poids, impression', '''<ul><li><b>Définition</b> : largeur × hauteur, en pixels. 1 Mpx = 1 million de pixels.</li><li><b>Poids brut</b> : nombre de pixels × 3 octets, en couleur.</li><li><b>Résolution</b> : nombre de pixels par pouce, en ppp. Un pouce = 2,54 cm.</li></ul><p>Largeur imprimée en cm = largeur en pixels ÷ ppp × 2,54.</p>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li>Une liste de listes est une <b>matrice</b>. La rotation et la transposée échangent lignes et colonnes.</li><li>Le <b>remplissage par diffusion</b> est un parcours de graphe, où chaque pixel est relié à ses quatre voisins.</li><li>Le <b>filtre de Bayer</b> explique qu’un capteur de 12 Mpx ne mesure que 4 millions… de triplets complets environ : le reste est calculé.</li></ul>'''.replace('explique qu’un capteur de 12 Mpx ne mesure que 4 millions… de triplets complets environ : le reste est calculé', 'explique que les deux tiers des valeurs d’une photo sont calculés, et non mesurés')),
    ],
    quiz=[
        quiz('`img = [[1, 2], [3, 4]]`. Que vaut `img[1][0]` ?', ['1', '2', '3', '4'], 2, 'Ligne 1, puis colonne 0.'),
        quiz('Que renvoie `len(img)` ?', ['Le nombre de pixels', 'Le nombre de lignes', 'Le nombre de colonnes', 'Le poids'], 1, '`img` est la liste des lignes.'),
        quiz('En niveaux de gris sur 8 bits, le blanc vaut…', ['0', '1', '100', '255'], 3, 'De 0 (noir) à 255 (blanc).'),
        quiz('Une image de 2 000 × 1 000 pixels contient…', ['2 Mpx', '3 Mpx', '20 Mpx', '0,2 Mpx'], 0, '2 millions de pixels.'),
        quiz('Combien d’octets occupe un pixel en couleur, sans compression ?', ['1', '2', '3', '8'], 2, 'Un pour le rouge, un pour le vert, un pour le bleu.'),
        quiz('Le négatif d’un pixel qui vaut 200 vaut…', ['−200', '55', '100', '0'], 1, '255 − 200 = 55.'),
        quiz('Où faut-il créer la liste `nouvelle` d’une ligne ?', ['Avant les deux boucles', 'Au début de la boucle sur les lignes', 'Dans la boucle sur les pixels', 'À la fin'], 1, 'Une liste vide pour chaque ligne.'),
        quiz('Un seuillage donne une image…', ['en couleur', 'en noir et blanc', 'plus grande', 'floue'], 1, 'Chaque pixel devient l’une des deux valeurs.'),
        quiz('★ Après un quart de tour, une image de 3 lignes et 5 colonnes a…', ['3 lignes et 5 colonnes', '5 lignes et 3 colonnes', '15 lignes', '8 colonnes'], 1, 'Les lignes deviennent des colonnes.'),
    ])
