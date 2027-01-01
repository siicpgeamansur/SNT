from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Une vieille carte de parchemin avec des montagnes, une forêt, un volcan et une boussole">' + ciel('#e6cf9c', '#f6e8c6') + '''
<path d="M0 0h960v170H0z" fill="none" stroke="#9a7440" stroke-width="10"/>
<g fill="none" stroke="#6b4a24" stroke-width="3" stroke-linejoin="round"><path d="M330 104l26-50 24 44M366 76l22-40 34 66M410 84l20-34 28 54" fill="#d9bd85"/><path d="M350 66l6 12M384 48l6 14M428 60l5 12"/></g>
<g fill="#7d8c4a" stroke="#4f5b2b" stroke-width="2"><path d="M520 120l14-30 14 30zM546 128l16-36 16 36zM576 118l13-28 13 28zM604 128l15-34 15 34z"/></g>
<g><path d="M736 132l46-88h28l50 88z" fill="#5d4034" stroke="#3b271f" stroke-width="3"/><path d="M782 44h28l-6 14-8-6-6 12z" fill="#f2592a"/><path d="M788 62q8 20 0 34 14 10 8 36" stroke="#f2592a" stroke-width="4" fill="none"/><g fill="#8c7361" opacity=".8"><circle cx="790" cy="30" r="10"/><circle cx="806" cy="22" r="13"/><circle cx="824" cy="28" r="9"/></g></g>
<g><path d="M110 128q44-52 96 0z" fill="#8fa653" stroke="#55672b" stroke-width="3"/><circle cx="158" cy="116" r="11" fill="#c9772f" stroke="#55672b" stroke-width="3"/><circle cx="162" cy="116" r="1.8" fill="#33240f"/></g>
<path d="M214 124q60 26 112-6t90 14 110 4 120-2 106-12" fill="none" stroke="#b3261e" stroke-width="4" stroke-dasharray="10 9" stroke-linecap="round"/>
<g transform="translate(262 50)"><circle r="28" fill="#f6e8c6" stroke="#6b4a24" stroke-width="3"/><path d="M0-22l6 22-6 22-6-22z" fill="#6b4a24"/><path d="M0-22l6 22H-6z" fill="#b3261e"/><path d="M-22 0h6M16 0h6" stroke="#6b4a24" stroke-width="3"/></g>
<g transform="translate(900 52)"><path d="M0 44q-26-30-26-46a26 26 0 0 1 52 0q0 16-26 46z" fill="#2f6f8f" stroke="#1c4358" stroke-width="3"/><circle cy="-2" r="10" fill="#f6e8c6"/></g></svg>'''

LIEUX = ['Bree', 'Fondcombe', 'Moria', 'Lorien', 'Isengard', 'Edoras', 'Osgiliath', 'Erebor', 'Hobbitebourg', 'Fangorn', 'Orthanc', 'Dunharrow']
import math, functools, operator

def d1(r):
    a, b = r.sample(range(2, 20), 2); return dict(p=(a, b), k=r.randint(2, 5))
def d2(r):
    a = (r.randint(0, 20), r.randint(0, 20)); dx, dy = r.randint(4, 30), r.randint(4, 30); return dict(a=a, b=(a[0] + dx, a[1] - dy))
def d3(r):
    while True:
        a = (r.randint(1, 9), r.randint(1, 9)); b = (r.randint(10, 20), r.randint(1, 15)); k = r.choice([10, 20, 25, 40, 50]); j = r.choice([30, 35, 40]); d = math.dist(a, b) * k
        if .1 < d / j % 1 < .9 and .05 < abs(d % 1 - .5): return dict(a=a, b=b, e=k * 100000, el=f'{k * 100000:,}'.replace(',', ' '), j=j)
def d4(r): return dict(a=(r.randint(41, 51), r.randint(1, 59), r.randint(1, 59), 'N'), b=(r.randint(1, 5), r.randint(1, 59), r.randint(1, 59), 'O'))
def d5(r):
    l = [(n, t / 10) for n, t in zip(r.sample(range(1, 33), 6), r.sample(range(672, 860), 6))]; return dict(l=l)
def d6(r):
    la, lo = r.randint(43, 50), r.randint(1, 6)
    return dict(s=f'$GPGGA,{r.randint(8, 18):02d}{r.randint(0, 59):02d}{r.randint(0, 59):02d},{la}{r.randint(1, 59):02d}.{r.randint(0, 999):03d},N,{lo:03d}{r.randint(1, 59):02d}.{r.randint(0, 999):03d},E,1,{r.randint(4, 12):02d},0.9,{r.randint(20, 900)}.4,M,47.0,M,,')
def d7(r):
    while True:
        l = {n: (r.randint(0, 60), r.randint(0, 60)) for n in r.sample(LIEUX, 7)}; p = (r.randint(10, 50), r.randint(10, 50)); d = sorted(math.dist(p, q) for q in l.values())
        m = min(l, key=lambda n: abs(l[n][0] - p[0]) + abs(l[n][1] - p[1]))
        if 1 < d[0] < d[1] - .5: return dict(l=l, p=p)
def d8(r):
    while True:
        p = (r.randint(3, 47), r.randint(3, 47)); b = [(r.randint(0, 50), r.randint(0, 50)) for _ in range(3)]; b = [(x, y, round(math.dist(p, (x, y)), 2)) for x, y in b]
        s = [(x, y) for x in range(51) for y in range(51) if all(abs(math.dist((x, y), q[:2]) - q[2]) < .1 for q in b)]; s2 = [(x, y) for x in range(51) for y in range(51) if all(abs(math.dist((x, y), q[:2]) - q[2]) < .1 for q in b[:2])]
        if len(s) == 1 and len(s2) > 1 and min(q[2] for q in b) > 8: return dict(b=b)
FR = [('Toulouse', 43.60, 1.44), ('Lille', 50.63, 3.06), ('Brest', 48.39, -4.49), ('Lyon', 45.76, 4.84), ('Nice', 43.70, 7.27), ('Nantes', 47.22, -1.55)]
NZ = [('Wellington', -41.29, 174.78), ('Queenstown', -45.03, 168.66), ('Auckland', -36.85, 174.76), ('Matamata', -37.81, 175.77), ('Christchurch', -43.53, 172.64), ('Nelson', -41.27, 173.28)]
def d9(r):
    a, b = r.choice(FR), r.choice(NZ); return dict(na=a[0], nb=b[0], a=a[1:], b=b[1:])
def d10(r):
    s = d6(r)['s'][1:]; return dict(s=s)
def d11(r):
    while True:
        p = (r.randint(5, 45), r.randint(5, 45)); b = [(r.randint(0, 50), r.randint(0, 50)) for _ in range(5)]; b = [(x, y, round(math.dist(p, (x, y)) + r.uniform(-2, 2), 1)) for x, y in b]
        s = sorted((sum((math.dist((x, y), q[:2]) - q[2]) ** 2 for q in b), x, y) for x in range(51) for y in range(51))
        if s[1][0] - s[0][0] > .3 and min(q[2] for q in b) > 3 and s[0][1:] != min((sum(math.dist((x, y), q[:2]) - q[2] for q in b) ** 2, x, y) for x in range(51) for y in range(51))[1:]: return dict(b=b)
def dedans(p, t):
    x, y = p; k = False
    for i in range(len(t)):
        (a, b), (c, d) = t[i - 1], t[i]
        if (b > y) != (d > y) and x < a + (y - b) * (c - a) / (d - b): k = not k
    return k
def d12(r):
    while True:
        an = sorted(r.uniform(0, 6.28) for _ in range(6))
        if max(b - a for a, b in zip(an, an[1:] + [an[0] + 6.283])) > 2: continue
        t = [(round(20 + k * math.cos(a)), round(20 + k * math.sin(a))) for a, k in zip(an, [r.randint(6, 20) for _ in an])]
        if len(set(t)) < 6: continue
        n = dict(zip(r.sample(['Frodon', 'Sam', 'Merry', 'Pippin', 'Gandalf', 'Aragorn', 'Legolas', 'Gimli'], 7), [(r.randint(3, 36) + .5, r.randint(3, 36) + .5) for _ in range(7)])); i = [k for k in n if dedans(n[k], t)]
        xs, ys = [q[0] for q in t], [q[1] for q in t]; bo = [k for k in n if min(xs) < n[k][0] < max(xs) and min(ys) < n[k][1] < max(ys)]
        if 2 <= len(i) <= 5 and i != bo: return dict(t=t, n=n)

DI = 'import math\n\ndef distance(a, b):\n    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)\n\n'

TP = dict(
    numero=1, label='TP GPS 1', titre='La carte de Gandalf', univers='Le Seigneur des Anneaux', court='TPG1',
    desc='TP de Python en ligne pour la seconde, dans l’univers du Seigneur des Anneaux : coordonnées, distances, échelle et position par satellites, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>La Communauté se met en route, et Gandalf a perdu ses repères. Il reste une vieille carte, des <b>coordonnées</b> et, dans cette version de l’histoire, quelques satellites. À vous de calculer les distances et de retrouver la position du groupe, comme le fait un récepteur GPS. Les notions viennent de l’atelier <a href="activite_snt_carte_GPS.html">Carte et GPS</a>.</p>',
    notions=['Ranger des coordonnées dans un <b>tuple</b>', 'Utiliser une bibliothèque : <b>`import math`</b>', 'Calculer une distance, utiliser une échelle', 'Convertir degrés, minutes et secondes', 'Retrouver une position à partir de trois distances'],
    acquis=['fonctions', 'listes et dictionnaires', 'boucles imbriquées', 'recherche de minimum'],
    parties=[
        dict(t='Se repérer sur la carte', blocs=[
            lecon('Le tuple et le module math', '<p>Un <b>tuple</b> regroupe plusieurs valeurs entre parenthèses. Il se lit comme une liste, mais ne peut pas être modifié : c’est idéal pour des coordonnées. On peut aussi le séparer en plusieurs variables.</p><p>`import math` donne accès à des fonctions de calcul, comme `math.sqrt`, la racine carrée.</p>',
                  'import math\np = (3, 4)\nprint(p[0])\nx, y = p\nprint(x + y)\nprint(math.sqrt(x ** 2 + y ** 2))', '3\n7\n5.0'),
            question('q1', 'Lire un tuple', '''<p><b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'p = «p»\nx, y = p\nq = (y, x + «k»)\nprint(q[0], q[1] * 2)',
                     ['x prend la première valeur de p, et y la seconde.', 'Dans q, l’ordre change : `q[0]` vaut y.', 'Erreur classique : croire que `q[0]` est l’abscisse de départ.'],
                     depart='p = «p»\nx, y = p\nq = (y, x + «k»)\nprint(q[0], q[1] * 2)', mode='tete', min=3, format='Deux nombres, séparés par une espace', donnees=d1,
                     erreurs=[('x, y = «p»\nprint(x, (y + «k») * 2)', 'Dans q, c’est y qui vient en premier.'), ('x, y = «p»\nprint(y, x + «k» * 2)', '`q[1]` est déjà calculé : c’est toute sa valeur qui est doublée.')],
                     apres='Sur une vraie carte, l’ordre compte aussi : la latitude d’abord, la longitude ensuite. Les inverser peut vous envoyer sur un autre continent.'),
            question('q2', 'À vol d’aigle', '''<p>Écrivez la fonction `distance(a, b)`, qui calcule la distance entre deux points donnés par leurs coordonnées. C’est le théorème de Pythagore : racine carrée de (écart des x)² + (écart des y)².</p><p>Affichez la distance entre «a» et «b», arrondie à <b>une décimale</b>.</p>''',
                     DI + 'print(round(distance(«a», «b»), 1))',
                     ['Dans la fonction, a et b sont des tuples : l’abscisse de a est `a[0]`.', '`math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)`. Comptez bien les parenthèses.', 'Erreur classique : additionner les deux écarts. On obtient la longueur d’un trajet en angle droit.'],
                     depart='import math\n\ndef distance(a, b):\n    return ...\n\nprint(round(distance(«a», «b»), 1))', bug=True, min=6, donnees=d2,
                     erreurs=[('a = «a»\nb = «b»\nprint(round(float(abs(a[0] - b[0]) + abs(a[1] - b[1])), 1))', 'C’est la longueur d’un trajet en angle droit. Élevez les écarts au carré, puis prenez la racine.'), ('a = «a»\nb = «b»\nprint(round(float((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2), 1))', 'Il manque la racine carrée.')],
                     apres='Gardez cette fonction : elle servira dans presque toutes les questions.'),
            question('q3', 'L’échelle de la carte', '''<p>La carte est à l’échelle <b>1/«!el»</b> : 1 cm sur la carte représente «!el» cm sur le terrain. Les coordonnées «a» et «b» sont en <b>centimètres</b> sur la carte.</p><p>La Communauté marche «j» km par jour. Affichez la distance réelle en km, arrondie à l’entier, puis le nombre de jours nécessaires. Toute journée commencée compte : `math.ceil(x)` arrondit à l’entier <b>supérieur</b>.</p>''',
                     DI + 'cm = distance(«a», «b») * «e»\nkm = cm / 100000\nprint(round(km), math.ceil(km / «j»))',
                     ['Trois étapes : distance sur la carte, distance réelle en cm, puis en km.', 'Un kilomètre contient 100 000 cm. Pour les jours : `math.ceil(km / «j»)`.', 'Erreur classique : diviser par 1 000. Ce serait juste avec des mètres.'],
                     depart='import math\n\ndef distance(a, b):\n    return ...\n\n# À compléter\n', bug=True, min=7, format='Deux nombres, séparés par une espace', donnees=d3,
                     erreurs=[(DI + 'k = distance(«a», «b») * «e» / 100000\nprint(round(k), int(k / «j»))', 'Il manque une journée : la dernière, même incomplète, compte.'), (DI + 'k = distance(«a», «b») * «e» / 1000\nprint(round(k), math.ceil(k / «j»))', 'Un kilomètre contient 100 000 centimètres.')],
                     apres='Plus le nombre sous la barre est grand, moins la carte est détaillée. Une carte de randonnée est au 1/25 000.'),
        ]),
        dict(t='Le langage des satellites', blocs=[
            question('q4', 'Degrés, minutes, secondes', '''<p>Une position s’écrit souvent 43° 36′ 15″ N. Une minute est un soixantième de degré, une seconde un soixantième de minute. Au <b>sud</b> et à l’<b>ouest</b>, la valeur est <b>négative</b>.</p><p>Écrivez la fonction `decimal(c)`, où c est un tuple (degrés, minutes, secondes, sens). Le sens est `"N"`, `"S"`, `"E"` ou `"O"`. Affichez les deux valeurs, arrondies à 4 décimales, pour «a» et «b».</p>''',
                     'def decimal(c):\n    d, m, s, sens = c\n    v = d + m / 60 + s / 3600\n    if sens == "S" or sens == "O":\n        v = -v\n    return v\n\nprint(round(decimal(«a»), 4), round(decimal(«b»), 4))',
                     ['Séparez le tuple en quatre variables, puis additionnez les trois parties en degrés.', '`d + m / 60 + s / 3600`. Changez ensuite le signe si nécessaire.', 'Erreur classique : écrire `sens == "S" or "O"`. Cette condition est toujours vraie.'],
                     depart='def decimal(c):\n    d, m, s, sens = c\n    # À compléter\n\n\nprint(round(decimal(«a»), 4), round(decimal(«b»), 4))', bug=True, min=7, format='Deux nombres, séparés par une espace. Exemple : 43.6042 -1.4437', donnees=d4,
                     erreurs=[('f = lambda d, m, s, _: round(d + m / 60 + s / 3600, 4)\nprint(f(*«a»), f(*«b»))', 'À l’ouest, la longitude est négative.'), ('f = lambda d, m, s, _: round(-(d + m / 60 + s / 3600), 4)\nprint(f(*«a»), f(*«b»))', 'Les deux valeurs sont négatives. Écrivez `sens == "S" or sens == "O"` en entier.')],
                     apres='Sur un site de cartographie, on peut taper directement les deux nombres décimaux, séparés par une virgule.'),
            question('q5', 'Le satellite le plus proche', '''<p>Un récepteur mesure la <b>durée</b> du trajet de chaque signal. Le signal se déplace à la vitesse de la lumière : environ <b>300 000 km/s</b>.</p><p>La liste contient des couples (numéro du satellite, durée en <b>millisecondes</b>). Affichez le numéro du satellite le plus proche, puis sa distance en km, arrondie à l’entier.</p>''',
                     'signaux = «l»\nnum = 0\nmini = 10 ** 9\nfor n, t in signaux:\n    d = 300000 * t / 1000\n    if d < mini:\n        mini = d\n        num = n\nprint(num, round(mini))',
                     ['Distance = vitesse × durée, à condition que les unités soient cohérentes.', 'Une seconde contient 1 000 millisecondes : `d = 300000 * t / 1000`. Cherchez ensuite le minimum.', 'Erreur classique : oublier de convertir les millisecondes. La distance serait mille fois trop grande.'],
                     depart='signaux = «l»\nnum = 0\nmini = 10 ** 9\nfor n, t in signaux:\n    # À compléter\n    ...\nprint(num, round(mini))', min=6, format='Deux nombres, séparés par une espace', donnees=d5,
                     erreurs=[('n, t = min(«l», key=lambda x: x[1])\nprint(n, round(300000 * t))', 'Les durées sont en millisecondes : divisez par 1 000.'), ('n, t = max(«l», key=lambda x: x[1])\nprint(n, round(300 * t))', 'C’est le satellite le plus éloigné.')],
                     apres='Une erreur d’un millionième de seconde décale la distance de 300 mètres. C’est pourquoi les satellites emportent des horloges atomiques.'),
            question('q6', 'La trame', '''<p>Le récepteur envoie une ligne de texte, la <b>trame NMEA</b> :</p><p>`«!s»`</p><p>Une fois découpée aux virgules, la valeur d’indice 2 est la <b>latitude</b>, et celle d’indice 7 le nombre de <b>satellites</b> utilisés. La latitude `4836.500` signifie 48 degrés et 36,5 minutes.</p><p>Affichez la latitude en degrés décimaux, arrondie à 4 décimales, puis le nombre de satellites, sous forme de nombre entier.</p>''',
                     'trame = "«!s»"\nv = trame.split(",")\nlat = int(v[2][0:2]) + float(v[2][2:]) / 60\nprint(round(lat, 4), int(v[7]))',
                     ['Découpez la trame, puis affichez `v[2]`.', 'Les deux premiers caractères sont les degrés : `v[2][0:2]`. Le reste, `v[2][2:]`, est en minutes : à diviser par 60.', 'Erreur classique : diviser toute la valeur par 100. Les minutes vont jusqu’à 60, et non 100.'],
                     depart='trame = "«!s»"\nv = trame.split(",")\nprint(v[2], v[7])\n# À compléter\n', min=7, format='Deux nombres, séparés par une espace. Exemple : 48.6083 8', donnees=d6,
                     erreurs=[('v = "«!s»".split(",")\nprint(round(float(v[2]) / 100, 4), int(v[7]))', 'Les deux derniers chiffres avant le point sont des <b>minutes</b> : il faut les diviser par 60.')],
                     apres='Votre téléphone reçoit ce type de trame chaque seconde, puis place le point sur la carte.'),
        ]),
        dict(t='Où sommes-nous ?', blocs=[
            question('q7', 'L’abri le plus proche', '''<p>La Communauté se trouve en <b>«p»</b>. Le dictionnaire associe à chaque lieu ses coordonnées, en km. Affichez le nom du lieu le <b>plus proche</b>, puis sa distance arrondie à une décimale.</p>''',
                     DI + 'lieux = «l»\np = «p»\nproche = ""\nmini = 10 ** 9\nfor nom in lieux:\n    d = distance(p, lieux[nom])\n    if d < mini:\n        mini = d\n        proche = nom\nprint(proche, round(mini, 1))',
                     ['Pour chaque nom, `lieux[nom]` est un tuple : on peut le donner à la fonction `distance`.', 'Une recherche de minimum, avec deux variables mises à jour ensemble.', 'Erreur classique : arrondir avant de comparer. Gardez toute la précision, et arrondissez à l’affichage.'],
                     depart='import math\n\ndef distance(a, b):\n    return ...\n\nlieux = «l»\np = «p»\n# À compléter\n', bug=True, min=6, format='Un nom et un nombre, séparés par une espace', donnees=d7,
                     erreurs=[(DI + 'l = «l»\nn = max(l, key=lambda x: distance(l[x], «p»))\nprint(n, round(distance(l[n], «p»), 1))', 'C’est le lieu le plus éloigné.')],
                     apres='« Pharmacies autour de moi » : l’application fait ce calcul avec votre position. C’est utile, mais cela suppose de la lui donner.'),
            question('q8', 'Trois tours de guet', '''<p>Trois tours connaissent leur distance à la Communauté. La liste contient des triplets (x, y, distance). La position cherchée a des coordonnées <b>entières</b>, entre 0 et 50.</p><p>Testez toutes les positions possibles, avec deux boucles imbriquées. Gardez celle qui convient aux <b>trois</b> tours. Comme les distances sont arrondies, acceptez un écart inférieur à 0,1 : `abs(d1 - d2) &lt; 0.1`.</p><p>Affichez x, puis y.</p>'''.replace('abs(d1 - d2) &lt; 0.1', 'abs(d1 - d2) < 0.1'),
                     DI + 'tours = «b»\nfor x in range(51):\n    for y in range(51):\n        ok = True\n        for a, b, d in tours:\n            if abs(distance((x, y), (a, b)) - d) >= 0.1:\n                ok = False\n        if ok:\n            print(x, y)',
                     ['Pour une position (x, y) donnée, vérifiez les trois tours. Supposez que tout va bien (`ok = True`), puis cherchez un désaccord.', '`for a, b, d in tours:` sépare chaque triplet. Comparez `distance((x, y), (a, b))` à d.', 'Erreur classique : écrire `range(50)`, ou exiger une égalité exacte avec `==`. Les distances sont arrondies.'],
                     depart='import math\n\ndef distance(a, b):\n    return ...\n\ntours = «b»\nfor x in range(51):\n    for y in range(51):\n        ok = True\n        # À compléter : vérifier les trois tours\n\n        if ok:\n            print(x, y)', bug=True, min=12, format='Deux nombres, séparés par une espace', donnees=d8,
                     erreurs=[(DI + 'for x in range(51):\n    for y in range(51):\n        if all(abs(distance((x, y), (a, b)) - d) < 0.1 for a, b, d in «b»):\n            print(y, x)', 'Vous avez inversé x et y.')],
                     apres='C’est la <b>trilatération</b>. Avec deux tours seulement, il resterait deux positions possibles. Un vrai récepteur utilise un quatrième satellite, pour corriger son horloge.'),
        ]),
        dict(t='Les arcanes de Fondcombe', plus=True, blocs=[
            question('q9', '★ La Terre est ronde', '''<p>Sur de longues distances, Pythagore ne suffit plus. Entre deux points de latitudes a₁ et a₂, avec un écart de longitude e, on utilise la formule de <b>haversine</b> :</p><p>h = sin²((a₂ − a₁)/2) + cos(a₁) × cos(a₂) × sin²(e/2), puis d = 2 × 6371 × arcsin(√h)</p><p>Affichez la distance en km, arrondie à l’entier, entre <b>«!na»</b> «a» et <b>«!nb»</b> «b», en Nouvelle-Zélande, où les films ont été tournés. Utilisez `math.radians`, `math.sin`, `math.cos` et `math.asin`.</p>''',
                     'import math\na = «a»\nb = «b»\na1 = math.radians(a[0])\na2 = math.radians(b[0])\ne = math.radians(b[1] - a[1])\nh = math.sin((a2 - a1) / 2) ** 2 + math.cos(a1) * math.cos(a2) * math.sin(e / 2) ** 2\nprint(round(2 * 6371 * math.asin(math.sqrt(h))))',
                     ['Convertissez d’abord tous les angles en radians.', 'Calculez h dans une variable, puis d. En Python, sin²(x) s’écrit `math.sin(x) ** 2`.', 'Erreur classique : oublier `math.radians`. Python calcule toujours les sinus en radians.'],
                     depart='import math\na = «a»      # latitude, longitude\nb = «b»\n\n# À compléter\n', min=7, donnees=d9,
                     erreurs=[('import math\na = «a»\nb = «b»\nh = math.sin((b[0] - a[0]) / 2) ** 2 + math.cos(a[0]) * math.cos(b[0]) * math.sin((b[1] - a[1]) / 2) ** 2\nprint(round(2 * 6371 * math.asin(math.sqrt(min(1, abs(h))))))', 'Les angles doivent être convertis en radians.')],
                     apres='La France et la Nouvelle-Zélande sont presque aux antipodes : la distance maximale possible est d’environ 20 000 km.'),
            question('q10', '★ La somme de contrôle', '''<p>Une trame se termine par un code qui permet de détecter une erreur de transmission. On part de 0, et on combine le code de chaque caractère avec l’opération <b>OU exclusif</b>, notée `^` en Python.</p><p>Le résultat est écrit en <b>hexadécimal</b> sur deux caractères : `format(n, "02X")`. Affichez la somme de contrôle de :</p><p>`«!s»`</p>''',
                     'trame = "«!s»"\nn = 0\nfor c in trame:\n    n = n ^ ord(c)\nprint(format(n, "02X"))',
                     ['C’est un accumulateur, avec `^` à la place de `+`.', '`ord(c)` donne le code du caractère c. Partez de n = 0.', 'Erreur classique : modifier la trame en la copiant. Chaque caractère compte, même les virgules.'],
                     depart='trame = "«!s»"\nn = 0\n# À compléter\n\nprint(format(n, "02X"))', min=5, format='Deux caractères', donnees=d10,
                     erreurs=[('print(format(sum(map(ord, "«!s»")) % 256, "02X"))', 'Vous avez utilisé une addition. Il faut l’opération `^`.'), ('n = 0\nfor c in "«!s»": n ^= ord(c)\nprint(n)', 'La valeur est juste, mais il faut l’écrire en hexadécimal.')],
                     apres='Le OU exclusif donne 1 si les deux bits sont différents. C’est aussi l’opération de base du chiffrement moderne.'),
            question('q11', '★ Des mesures imprécises', '''<p>Cette fois, cinq tours donnent des distances <b>imprécises</b>, à cause du relief. Aucune position ne convient parfaitement. On cherche donc la <b>meilleure</b> : celle dont la somme des <b>carrés</b> des écarts est la plus petite.</p><p>Affichez x, puis y, entiers entre 0 et 50.</p>''',
                     DI + 'tours = «b»\nmini = 10 ** 9\nfor x in range(51):\n    for y in range(51):\n        s = 0\n        for a, b, d in tours:\n            s = s + (distance((x, y), (a, b)) - d) ** 2\n        if s < mini:\n            mini = s\n            mx = x\n            my = y\nprint(mx, my)',
                     ['Pour chaque position, calculez l’erreur totale. Gardez la position qui donne la plus petite.', 'Erreur d’une tour : `(distance((x, y), (a, b)) - d) ** 2`. Additionnez les cinq.', 'Erreur classique : oublier le carré. Des écarts positifs et négatifs se compenseraient.'],
                     depart='import math\n\ndef distance(a, b):\n    return ...\n\ntours = «b»\nmini = 10 ** 9\n# À compléter\n', bug=True, min=8, format='Deux nombres, séparés par une espace', donnees=d11,
                     erreurs=[(DI + 't = «b»\nprint(*min(((x, y) for x in range(51) for y in range(51)), key=lambda p: sum(distance(p, q) - q[2] for q in t) ** 2))', 'Élevez <b>chaque</b> écart au carré, avant de les additionner.')],
                     apres='C’est la méthode des <b>moindres carrés</b>. Un récepteur GPS combine ainsi une dizaine de satellites, et un tableur trace de la même façon une droite de tendance.'),
            question('q12', '★ Dans les frontières ?', '''<p>La frontière de la Comté est un <b>polygone</b>, donné par la liste de ses sommets. Pour savoir si un point est dedans, on trace une demi-droite vers la droite, et on compte les côtés traversés. Si ce nombre est <b>impair</b>, le point est à l’intérieur.</p><p>Le côté de (a, b) à (c, d) est traversé si `(b > y) != (d > y)` et si `x < a + (y - b) * (c - a) / (d - b)`.</p><p>Affichez la liste des personnages qui sont dans la Comté, dans l’ordre du dictionnaire.</p>''',
                     'poly = «t»\ngens = «n»\n\ndef dedans(p):\n    x, y = p\n    nb = 0\n    for i in range(len(poly)):\n        a, b = poly[i - 1]\n        c, d = poly[i]\n        if (b > y) != (d > y) and x < a + (y - b) * (c - a) / (d - b):\n            nb = nb + 1\n    return nb % 2 == 1\n\nl = []\nfor nom in gens:\n    if dedans(gens[nom]):\n        l.append(nom)\nprint(l)',
                     ['Chaque côté relie le sommet `poly[i - 1]` au sommet `poly[i]`.', 'Avec i = 0, `poly[-1]` est le dernier sommet : le polygone se referme tout seul.', 'Erreur classique : comparer seulement aux valeurs extrêmes de x et de y. On testerait un rectangle.'],
                     depart='poly = «t»\ngens = «n»\n\ndef dedans(p):\n    x, y = p\n    nb = 0\n    # À compléter\n\n    return nb % 2 == 1\n\nl = []\nfor nom in gens:\n    if dedans(gens[nom]):\n        l.append(nom)\nprint(l)', min=8, format='La liste affichée, avec ou sans les crochets', donnees=d12,
                     erreurs=[('t = «t»\nn = «n»\nxs = [p[0] for p in t]\nys = [p[1] for p in t]\nprint([k for k in n if min(xs) < n[k][0] < max(xs) and min(ys) < n[k][1] < max(ys)])', 'Vous avez testé le rectangle qui entoure la Comté, et non la Comté elle-même.')],
                     apres='C’est le <b>géorepérage</b> : une trottinette qui ralentit en centre-ville, ou une alerte quand un animal quitte une zone.'),
        ]),
    ],
    cours=[
        cours('tuple', 'Le tuple', '''<pre>p = (43.6, 1.44)
p[0]          # 43.6
lat, lon = p  # deux variables d’un coup</pre><p>On ne peut pas écrire `p[0] = 12` : un tuple n’est pas modifiable. Il peut donc servir de clé dans un dictionnaire.</p>'''),
        cours('math', 'Le module math', '''<table><thead><tr><th>Écriture</th><th>Effet</th></tr></thead><tbody><tr><td>`math.sqrt(x)`</td><td>racine carrée</td></tr><tr><td>`math.ceil(x)`</td><td>entier supérieur</td></tr><tr><td>`math.pi`</td><td>le nombre π</td></tr></tbody></table><p>N’oubliez pas `import math` en haut du programme.</p><pre>def distance(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)</pre>'''),
        cours('coord', 'Les coordonnées', '''<ul><li><b>Latitude</b> : de −90 (sud) à +90 (nord). L’équateur est à 0.</li><li><b>Longitude</b> : de −180 (ouest) à +180 (est). Le méridien de Greenwich est à 0.</li><li>1° = 60′ et 1′ = 60″.</li></ul><p>Degrés décimaux = degrés + minutes ÷ 60 + secondes ÷ 3600.</p>'''),
        cours('gps', 'Comment fonctionne le GPS', '''<ol><li>Chaque satellite envoie sa position et l’heure exacte d’envoi.</li><li>Le récepteur mesure la durée du trajet, et en déduit la distance.</li><li>Trois distances donnent la position. Une quatrième corrige l’horloge du récepteur.</li></ol><div class="retain"><b>À retenir.</b> Le récepteur ne fait qu’écouter : il n’envoie rien aux satellites. Ce sont les applications qui peuvent transmettre votre position.</div>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Haversine</b> : la distance entre deux points d’une sphère.</li><li><b>OU exclusif</b> : `5 ^ 3` vaut 6, car 101 et 011 donnent 110.</li><li><b>Moindres carrés</b> : la meilleure solution quand les mesures sont imprécises.</li><li><b>Géorepérage</b> : savoir si un point est dans une zone.</li></ul>'''),
    ],
    quiz=[
        quiz('`p = (8, 5)`. Que vaut `p[1]` ?', ['8', '5', '13', 'Une erreur'], 1, 'Les indices commencent à 0.'),
        quiz('Que fait `p[0] = 3` si p est un tuple ?', ['Il modifie p', 'Il provoque une erreur', 'Il crée une liste', 'Rien'], 1, 'Un tuple ne peut pas être modifié.'),
        quiz('La distance entre (0, 0) et (3, 4) vaut…', ['7', '5', '25', '12'], 1, '√(9 + 16) = 5.'),
        quiz('Sur une carte au 1/25 000, 4 cm représentent…', ['1 km', '4 km', '10 km', '100 m'], 0, '4 × 25 000 = 100 000 cm, soit 1 km.'),
        quiz('48° 30′ vaut, en degrés décimaux…', ['48,3', '48,5', '48,03', '78'], 1, '30 minutes sont une moitié de degré.'),
        quiz('Une longitude de −4,5 se trouve…', ['à l’est de Greenwich', 'à l’ouest de Greenwich', 'au sud de l’équateur', 'au pôle'], 1, 'L’ouest est négatif.'),
        quiz('Que mesure un récepteur GPS ?', ['La taille des satellites', 'La durée du trajet des signaux', 'La température', 'L’altitude des satellites'], 1, 'Il en déduit la distance.'),
        quiz('À quoi sert le quatrième satellite ?', ['À économiser la batterie', 'À corriger l’horloge du récepteur', 'À afficher la carte', 'À envoyer la position'], 1, 'L’horloge d’un téléphone n’est pas assez précise.'),
        quiz('★ Dans quelle unité `math.sin` attend-elle l’angle ?', ['En degrés', 'En radians', 'En minutes', 'En kilomètres'], 1, '`math.radians` fait la conversion.'),
    ])
