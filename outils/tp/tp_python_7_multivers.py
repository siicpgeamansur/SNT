from commun import *
import math

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Un grand portail lumineux entouré de sept petits portails, un par univers">' + ciel('#141a3d', '#4b3a80') + '''
<g fill="#fff"><circle cx="50" cy="28" r="1.8"/><circle cx="150" cy="18" r="1.5"/><circle cx="270" cy="30" r="1.8"/><circle cx="360" cy="16" r="1.4"/><circle cx="610" cy="20" r="1.8"/><circle cx="720" cy="30" r="1.5"/><circle cx="830" cy="16" r="1.8"/><circle cx="920" cy="34" r="1.5"/></g>
<path d="M0 142q240-12 480-4t480-4v36H0z" fill="#0d1029"/>
<g fill="none"><circle cx="480" cy="84" r="62" stroke="#8fe3ff" stroke-width="7"/><circle cx="480" cy="84" r="46" stroke="#b79bff" stroke-width="5" stroke-dasharray="26 12"/><circle cx="480" cy="84" r="30" stroke="#ffd66b" stroke-width="4" stroke-dasharray="14 9"/></g><circle cx="480" cy="84" r="16" fill="#fff6d8"/>
<g fill="#20265a" stroke-width="5"><circle cx="70" cy="96" r="34" stroke="#ff8a5c"/><circle cx="170" cy="96" r="34" stroke="#f2c94c"/><circle cx="270" cy="96" r="34" stroke="#ff6b6b"/><circle cx="370" cy="96" r="34" stroke="#ffb13d"/><circle cx="590" cy="96" r="34" stroke="#7bd88f"/><circle cx="690" cy="96" r="34" stroke="#6ec1ff"/><circle cx="790" cy="96" r="34" stroke="#9fc07f"/><circle cx="890" cy="96" r="34" stroke="#b79bff"/></g>
<g stroke-linecap="round" stroke-linejoin="round"><path d="M70 76c8 8 9 18 7 27H63c-2-9-1-19 7-27zM63 96l-7 12 8-2M77 96l7 12-8-2" fill="#fff" stroke="#c0392b" stroke-width="2"/>
<path d="M150 106h40l-7 12h-26zM170 104V76l17 22h-17" fill="#f6e8c6" stroke="#7a5a2a" stroke-width="2"/>
<path d="M252 114l26-28" stroke="#c98b55" stroke-width="5"/><path d="M284 72l3 8 8 3-8 3-3 8-3-8-8-3 8-3z" fill="#ffe27a"/>
<path d="M376 74l-16 24h10l-6 20 18-26h-11z" fill="#ffe27a"/>
<path d="M590 72l7 17 17 7-17 7-7 17-7-17-17-7 17-7z" fill="#e2e8ee"/><circle cx="590" cy="96" r="5" fill="#20265a"/>
<circle cx="690" cy="96" r="15" fill="none" stroke="#ffd66b" stroke-width="6"/>
<path d="M778 118q-8-30 6-42 6-4 12 0 14 12 6 42z" fill="#b9bdc3"/>
<circle cx="890" cy="92" r="15" fill="#9fc07f"/><circle cx="884" cy="90" r="3.5" fill="#fff"/><circle cx="896" cy="90" r="3.5" fill="#fff"/><path d="M883 100h13" stroke="#35512a" stroke-width="3"/></g></svg>'''

def aff(g): return '[\n    ' + ',\n    '.join(map(repr, g)) + '\n]'
def d1(r): return dict(l=[r.randint(3, 24) for _ in range(5)], k=r.randint(8, 15))
PHRASES = ['RENDEZ VOUS AU PORT DE WATER SEVEN CE SOIR', 'LE TRESOR EST CACHE SOUS LE GRAND PALMIER', 'MEFIEZ VOUS DES MARINES PRES DU PHARE', 'LA CARTE INDIQUE UNE ILE DANS LE CIEL', 'RETROUVEZ LE COFFRE AVANT LA MAREE HAUTE', 'LE NAVIRE PARTIRA A MINUIT SANS LUMIERE', 'NE FAITES PAS CONFIANCE AU CUISINIER DU ROI', 'SUIVEZ LES ETOILES JUSQU A LA BAIE DES OMBRES', 'LE CAPITAINE A PERDU SON CHAPEAU DE PAILLE', 'GARDEZ LES VOILES BAISSEES JUSQU A DEMAIN', 'LE PONT NORD EST SURVEILLE PASSEZ PAR LE SUD']
def d2(r):
    t = r.choice(PHRASES); k = r.randint(5, 7); p = [(i // k + 1, t[i:i + k]) for i in range(0, len(t), k)]; p += r.sample(p, r.randint(2, 4)); r.shuffle(p); return dict(p=p, aff=aff(p))
SITES = ['poudlard.sorciers', 'gazette.sorciers', 'hiboux.poste', 'chaudrons.boutique', 'quidditch.club', 'gringotts.banque', 'balais.boutique', 'potions.ecole', 'ministere.magie']
def d3(r):
    s = r.sample(SITES, 6); n = [True] * 3 + [False] * 3; r.shuffle(n); n[r.randrange(6)] = r.random() < .5
    l = [f'<a href="http{"" if k else "s"}://{x}/{r.choice(["accueil", "plan", "liste", "horaires", "avis"])}">{r.choice(["Ici", "Voir", "Lire", "Entrer"])}</a>' for x, k in zip(s, n)]
    return dict(h='<h1>Liens utiles</h1>\n' + '\n'.join(l))
POK = dict(Salameche='feu', Ponyta='feu', Goupix='feu', Caninos='feu', Carapuce='eau', Psykokwak='eau', Ptitard='eau', Tentacool='eau', Bulbizarre='plante', Mystherbe='plante', Chetiflor='plante', Saquedeneu='plante')
def d4(r):
    while True:
        n = r.sample(list(POK), 10); v = r.sample(range(20, 99), 10); t = r.choice(['feu', 'eau', 'plante']); b = r.sample(range(10), 2)
        q = sorted((x for i, x in enumerate(n) if POK[x] == t and i not in b), key=lambda x: -v[n.index(x)])
        if len(q) >= 3 and any(POK[n[i]] == t for i in b): return dict(c='"""nom;type;niveau\n' + '\n'.join(f'{x};{POK[x]};{"" if i in b else v[i]}' for i, x in enumerate(n)) + '"""', t=t)
GENS = ['Naruto', 'Sasuke', 'Sakura', 'Kakashi', 'Hinata', 'Shikamaru', 'Ino', 'Choji', 'Kiba', 'Neji', 'Lee', 'Gaara']
def d5(r):
    while True:
        g = r.sample(GENS, 9); l = [(g[i], r.choice(g[max(0, i - 3):i])) for i in range(1, 9)]
        while len(l) < 11:
            a, b = r.sample(g, 2)
            if (a, b) not in l and (b, a) not in l: l.append((a, b))
        r.shuffle(l); d = {x: [] for x in g}
        for a, b in l: d[a].append(b); d[b].append(a)
        v = sorted(map(len, d.values())); m = max(d, key=lambda x: len(d[x])); k = {c for a in d[m] for c in d[a]} - {m} - set(d[m])
        if v[-1] > v[-2] and 1 < len(k) and len(k) != 8 - len(d[m]): return dict(l=l, aff='[\n    ' + ',\n    '.join(', '.join(map(repr, l[i:i + 3])) for i in range(0, 11, 3)) + '\n]')
def d6(r):
    while True:
        x, y = 0, 0; t = [(0, 0)]
        for _ in range(6): x += r.randint(-3, 12); y += r.randint(-8, 10); t.append((x, y))
        a = {n: (r.randint(0, 50), r.randint(-20, 40)) for n in r.sample(['Bree', 'Fondcombe', 'Lorien', 'Edoras', 'Fangorn', 'Isengard'], 4)}; d = sorted(math.dist(t[-1], p) for p in a.values())
        m = min(a, key=lambda n: math.dist(t[-1], a[n])); o = min(a, key=lambda n: math.dist(t[0], a[n]))
        if d[1] - d[0] > 1 and m != o: return dict(t=t, a=a)
def d7(r):
    h, l = 8, 10; x, y = r.randint(1, 5), r.randint(1, 3); a, b = r.randint(2, 4), r.randint(3, 4); s = r.randint(90, 140)
    g = [[r.randint(s, 255) for _ in range(l)] for _ in range(h)]
    c = {(x, y + r.randrange(b)), (x + a - 1, y + r.randrange(b)), (x + r.randrange(a), y), (x + r.randrange(a), y + b - 1)} | {(i, j) for i in range(x, x + a) for j in range(y, y + b) if r.random() < .6}
    for i, j in c: g[j][i] = r.randint(0, s - 1)
    return dict(g=g, aff=aff(g), s=s)
def d8(r):
    while True:
        a = r.randint(12, 20); b = a + r.randint(8, 15); l = []; v = r.randint(25, 45)
        for _ in range(16): v = max(3, min(60, v + r.choice([-14, -9, -5, 4, 8, 13]))); l.append(r.choice(['ERR', '', '??']) if r.random() < .2 else str(v))
        e = False; n = c = k = 0
        for x in l:
            try:
                z = int(x); o = e
                if z < a: e = True
                elif z > b: e = False
                c += e and not o
            except ValueError: k += 1
            n += e
        if k > 1 and c > 1 and n != sum(x.isdigit() and int(x) < a for x in l): return dict(l=l, a=a, b=b)
MOTS = ['PORTAIL', 'HEROS', 'MULTIVERS', 'PYTHON', 'BOUSSOLE', 'GRIMOIRE', 'MENHIR', 'REFUGE', 'ALLIANCE', 'VICTOIRE', 'SAGESSE', 'COURAGE']
def d9(r):
    k = r.randint(3, 22); m = r.choice(MOTS); return dict(b=' '.join(format((ord(c) - 65 + k) % 26 + 65, '08b') for c in m), k=k)
def d10(r):
    a, b = r.randint(3, 9), r.randint(5, 12); c = r.randint(1, 9); p = [('METTRE', 'A', r.randint(0, 9)), ('METTRE', 'B', b), ('AJOUTER', 'A', a), ('AJOUTER', 'B', -1), ('SAUTER', 'B', 2), ('AJOUTER', 'A', c)]; return dict(p=p, aff=aff(p))
def d11(r):
    while True:
        g = [[r.randint(1, 9) for _ in range(6)] for _ in range(5)]; s = [[0] * 6 for _ in range(5)]
        for y in range(5):
            for x in range(6): s[y][x] = g[y][x] + max(s[y - 1][x] if y else 0, s[y][x - 1] if x else 0)
        x = y = 0; t = g[0][0]
        while (y, x) != (4, 5):
            if x == 5 or (y < 4 and g[y + 1][x] >= g[y][x + 1]): y += 1
            else: x += 1
            t += g[y][x]
        if t < s[4][5]: return dict(g=g, aff=aff(g))
def d12(r):
    while True:
        h, l = 8, 11; g = [['X' if r.random() < .33 else '.' for _ in range(l)] for _ in range(h)]; g[0][0] = g[-1][-1] = '.'; d = {(0, 0): 0}; f = [(0, 0)]
        for y, x in f:
            for a, b in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= a < h and 0 <= b < l and g[a][b] == '.' and (a, b) not in d: d[a, b] = d[y, x] + 1; f.append((a, b))
        if d.get((h - 1, l - 1), 0) > h + l - 2: g = [''.join(x) for x in g]; return dict(g=g, aff=aff(g))

TP = dict(
    numero=7, label='TP 7', titre='Le portail des mondes', univers='Tous les univers', court='TP7',
    desc='Grand TP bilan de Python en ligne pour la seconde : un défi par thème de SNT, avec les héros de tous les univers, indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Catastrophe ! Les portails entre les mondes se sont ouverts tous en même temps. Pirates, sorciers, ninjas, Gaulois et zombies se retrouvent mélangés. Pour remettre chacun chez soi, il faut refermer les portails, <b>un par thème de l’année</b>. Vous connaissez déjà tout ce qu’il faut : ce TP n’introduit <b>aucune notion nouvelle</b> avant la partie ★. À vous de choisir les bons outils.</p>',
    notions=['Choisir soi-même la bonne structure : liste, dictionnaire, tuple, grille', 'Découper un problème en étapes et en fonctions', 'Combiner boucles, conditions, tris et recherches', 'Réviser les sept thèmes de l’année'],
    acquis=['tout ce que vous avez appris depuis le TP 1'],
    parties=[
        dict(t='Les portails du réseau', blocs=[
            lecon('La méthode', '<p>Face à un problème plus long, procédez toujours ainsi :</p><ol><li><b>Regardez les données</b> : est-ce une liste, un texte, une grille ? Affichez-en un morceau.</li><li><b>Découpez</b> en petites étapes, écrites en français dans des commentaires.</li><li><b>Testez chaque étape</b> avec un `print`, avant de passer à la suivante.</li></ol>',
                  'donnees = [("Luffy", 3), ("Sam", 8)]\n# 1. regarder\nprint(donnees[0])\n# 2. additionner les points\ntotal = 0\nfor nom, points in donnees:\n    total = total + points\nprint(total)', "('Luffy', 3)\n11"),
            question('q1', 'Échauffement', '''<p>Toutes les bases en dix lignes. <b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'def energie(l):\n    r = 0\n    for v in l:\n        if v % 2 == 0:\n            r = r + v\n        else:\n            r = r + 1\n    return r\n\ne = energie(«l»)\nn = 0\nwhile e > «k»:\n    e = e // 2\n    n = n + 1\nprint(e, n)',
                     ['Calculez d’abord ce que renvoie la fonction. Les nombres pairs s’ajoutent, les impairs ne comptent que pour 1.', 'Divisez ensuite par 2, avec la division entière, tant que le résultat est strictement supérieur à «k».', 'Erreur classique : s’arrêter trop tôt, ou oublier que 7 // 2 vaut 3.'],
                     depart='def energie(l):\n    r = 0\n    for v in l:\n        if v % 2 == 0:\n            r = r + v\n        else:\n            r = r + 1\n    return r\n\ne = energie(«l»)\nn = 0\nwhile e > «k»:\n    e = e // 2\n    n = n + 1\nprint(e, n)', mode='tete', min=4, format='Deux nombres, séparés par une espace', donnees=d1,
                     erreurs=[('e = sum(«l»)\nn = 0\nwhile e > «k»:\n    e = e // 2\n    n += 1\nprint(e, n)', 'Les nombres impairs ne sont pas ajoutés en entier : ils comptent pour 1.')],
                     apres='Fonction, boucle bornée, condition, boucle non bornée, accumulateur, compteur : tout y est.'),
            question('q2', 'Internet · Le message des pirates', '''<p>Luffy a envoyé un message découpé en paquets <b>(numéro, morceau)</b>. Ils sont arrivés dans le désordre, et certains <b>en double</b>.</p><p>Affichez le message reconstitué.</p>''',
                     'paquets = «p»\nmorceaux = {}\nfor n, t in paquets:\n    morceaux[n] = t\nmessage = ""\nfor n in sorted(morceaux):\n    message = message + morceaux[n]\nprint(message)',
                     ['Il y a deux problèmes à régler : les doublons et l’ordre. Quelle structure élimine les doublons toute seule ?', 'Rangez chaque morceau dans un dictionnaire, avec son numéro pour clé. Parcourez ensuite les clés triées : `for n in sorted(morceaux):`.', 'Erreur classique : ajouter une espace entre les morceaux. Ils contiennent déjà celles du message.'],
                     depart='paquets = «!aff»\n\n# À compléter\n', min=6, format='Le message, en majuscules', donnees=d2,
                     erreurs=[('print("".join(t for n, t in sorted(«p»)))', 'Des morceaux sont répétés : il faut éliminer les doublons.'), ('d = dict(«p»)\nprint("".join(d.values()))', 'Les doublons ont disparu, mais pas le désordre. Triez les numéros.')],
                     apres='C’est le travail de TCP : remettre les paquets dans l’ordre, écarter les doublons, et redemander ceux qui manquent.'),
            question('q3', 'Web · Les liens non protégés', '''<p>Hermione inspecte cette page. Un lien est <b>non protégé</b> s’il commence par `http://`, et non par `https://`.</p><p>Affichez la liste des <b>noms de domaine</b> des liens non protégés, dans l’ordre de la page. Dans `http://hiboux.poste/plan`, le domaine est `hiboux.poste`.</p>''',
                     'page = """«!h»"""\ndomaines = []\nfor morceau in page.split(\'href="\')[1:]:\n    url = morceau.split(\'"\')[0]\n    parties = url.split("/")\n    if parties[0] == "http:":\n        domaines.append(parties[2])\nprint(domaines)',
                     ['Commencez par extraire toutes les adresses : elles suivent `href="`, et s’arrêtent au guillemet suivant.', '`page.split(\'href="\')` coupe la page juste avant chaque adresse. Le premier morceau ne contient pas de lien. Découpez ensuite l’adresse avec `split("/")`.', 'Erreur classique : tester si l’adresse contient `"http"`. C’est aussi le cas de `https`.'],
                     depart='page = """«!h»"""\ndomaines = []\n# 1. extraire chaque adresse\n\n# 2. garder celles qui commencent par http://\n\nprint(domaines)', min=7, format='La liste affichée, avec ou sans les crochets', donnees=d3,
                     erreurs=[('print([m.split("/")[2] for m in """«!h»""".split(\'href="\')[1:]])', 'Vous avez gardé aussi les liens protégés.'), ('print([m.split("/")[2] for m in """«!h»""".split(\'href="\')[1:] if m.startswith("https")])', 'Ce sont les liens protégés. On veut les autres.')],
                     apres='Le « s » signifie que la communication est chiffrée. Cela ne prouve pas que le site soit honnête !'),
        ]),
        dict(t='Les archives des mondes', blocs=[
            question('q4', 'Données · Le renfort', '''<p>Ce fichier CSV décrit des Pokémon. Parmi ceux de type <b>«!t»</b> dont le niveau est <b>connu</b>, affichez les noms des <b>deux</b> plus forts, du premier au deuxième, puis leur niveau <b>total</b>.</p>''',
                     'texte = «!c»\nequipe = []\nfor ligne in texte.split("\\n")[1:]:\n    nom, type_, niveau = ligne.split(";")\n    if type_ == "«!t»" and niveau != "":\n        equipe.append((int(niveau), nom))\nequipe = sorted(equipe, reverse=True)\nprint(equipe[0][1], equipe[1][1], equipe[0][0] + equipe[1][0])',
                     ['Trois étapes : lire les lignes, filtrer, trier.', 'Rangez des couples `(niveau, nom)` dans une liste. `sorted(…, reverse=True)` les trie alors selon le niveau.', 'Erreur classique : oublier `int`. Des textes seraient triés caractère par caractère, et ne s’additionneraient pas.'],
                     depart='texte = «!c»\n\n# 1. lire chaque ligne, sauf la première\n\n# 2. garder les bons Pokémon\n\n# 3. trier et afficher\n', min=8, format='Deux noms et un nombre, séparés par des espaces', donnees=d4,
                     erreurs=[('e = []\nfor l in («!c»).split("\\n")[1:]:\n    n, t, v = l.split(";")\n    if v: e.append((int(v), n))\ne.sort(reverse=True)\nprint(e[0][1], e[1][1], e[0][0] + e[1][0])', 'Vous avez oublié le filtre sur le type.'), ('e = []\nfor l in («!c»).split("\\n")[1:]:\n    n, t, v = l.split(";")\n    if v and t == "«!t»": e.append((int(v), n))\ne.sort()\nprint(e[0][1], e[1][1], e[0][0] + e[1][0])', 'Ce sont les deux plus faibles.')],
                     apres='Lire, filtrer, trier : ces trois opérations couvrent l’essentiel du traitement de données.'),
            question('q5', 'Réseaux sociaux · L’éclaireur', '''<p>Chaque couple est un lien d’amitié, dans les deux sens. Choisissez comme éclaireur le ninja qui a le <b>plus d’amis</b>.</p><p>Affichez son nom, son nombre d’amis, puis le nombre de ninjas à <b>distance 2</b> exactement : les amis de ses amis, sans lui-même et sans ses propres amis.</p>''',
                     'liens = «l»\ng = {}\nfor a, b in liens:\n    for nom in (a, b):\n        if nom not in g:\n            g[nom] = []\n    g[a].append(b)\n    g[b].append(a)\n\nchef = ""\nmaxi = 0\nfor nom in g:\n    if len(g[nom]) > maxi:\n        maxi = len(g[nom])\n        chef = nom\n\ndeux = []\nfor ami in g[chef]:\n    for x in g[ami]:\n        if x != chef and x not in g[chef] and x not in deux:\n            deux.append(x)\nprint(chef, maxi, len(deux))',
                     ['Trois étapes : construire le dictionnaire de listes, chercher le maximum, puis explorer les amis d’amis.', 'Quand un nom apparaît pour la première fois, créez sa liste vide : `if nom not in g: g[nom] = []`.', 'Erreur classique : compter deux fois un ninja qui est l’ami de deux amis. Gardez une liste de ceux déjà trouvés.'],
                     depart='liens = «!aff»\ng = {}\n# 1. construire le graphe\n\n# 2. chercher le ninja qui a le plus d’amis\n\n# 3. explorer les amis de ses amis\n', min=10, format='Un nom et deux nombres, séparés par des espaces', donnees=d5,
                     erreurs=[('g = {}\nfor a, b in «l»:\n    g.setdefault(a, []).append(b)\n    g.setdefault(b, []).append(a)\nm = max(g, key=lambda x: len(g[x]))\nprint(m, len(g[m]), len([x for a in g[m] for x in g[a] if x != m and x not in g[m]]))', 'Certains ninjas sont comptés plusieurs fois.'), ('g = {}\nfor a, b in «l»:\n    g.setdefault(a, []).append(b)\n    g.setdefault(b, []).append(a)\nm = max(g, key=lambda x: len(g[x]))\nprint(m, len(g[m]), len({x for a in g[m] for x in g[a]} - {m}))', 'Certains sont déjà des amis directs : il faut les écarter.')],
                     apres='En deux étapes, une information peut déjà toucher une bonne partie du réseau.'),
            question('q6', 'Localisation · Sur les traces de Sam', '''<p>Sam marche avec un GPS. Sa trace est une liste de points, en km. Affichez la <b>distance totale</b> parcourue, arrondie à une décimale, puis le nom de l’abri le <b>plus proche de son arrivée</b>.</p>''',
                     'import math\ntrace = «t»\nabris = «a»\n\ndef distance(p, q):\n    return math.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)\n\ntotal = 0\nfor i in range(len(trace) - 1):\n    total = total + distance(trace[i], trace[i + 1])\n\nproche = ""\nmini = 10 ** 9\nfor nom in abris:\n    d = distance(trace[-1], abris[nom])\n    if d < mini:\n        mini = d\n        proche = nom\nprint(round(total, 1), proche)',
                     ['Une même fonction `distance(p, q)` sert dans les deux parties.', 'La distance totale est la somme des distances entre points <b>consécutifs</b>. Le dernier point est `trace[-1]`.', 'Erreur classique : mesurer seulement du départ à l’arrivée. Sam n’a pas marché en ligne droite.'],
                     depart='import math\ntrace = «t»\nabris = «a»\n\n# 1. une fonction distance(p, q)\n\n# 2. la distance totale\n\n# 3. l’abri le plus proche de l’arrivée\n', min=9, format='Un nombre et un nom, séparés par une espace', donnees=d6,
                     erreurs=[('import math\nt = «t»\na = «a»\nprint(round(math.dist(t[0], t[-1]), 1), min(a, key=lambda n: math.dist(t[-1], a[n])))', 'C’est la distance à vol d’oiseau entre le départ et l’arrivée.'), ('import math\nt = «t»\na = «a»\nprint(round(sum(math.dist(x, y) for x, y in zip(t, t[1:])), 1), min(a, key=lambda n: math.dist(t[0], a[n])))', 'La distance est juste. Mais c’est l’abri le plus proche du <b>départ</b>.')],
                     apres='Votre téléphone fait ce calcul pour compter vos kilomètres. Une trace, c’est aussi une donnée personnelle.'),
        ]),
        dict(t='Les deux derniers portails', blocs=[
            question('q7', 'Photographie · Où est Idéfix ?', '''<p>Sur cette image en niveaux de gris, Idéfix est formé des pixels <b>strictement inférieurs à «s»</b>. Un appareil photo dessine un <b>cadre</b> autour de ce qu’il reconnaît : le plus petit rectangle qui contient tous ces pixels.</p><p>Affichez la colonne la plus à gauche, la ligne la plus haute, puis la <b>largeur</b> et la <b>hauteur</b> du cadre.</p>''',
                     'img = «g»\nxs = []\nys = []\nfor y in range(len(img)):\n    for x in range(len(img[0])):\n        if img[y][x] < «s»:\n            xs.append(x)\n            ys.append(y)\nprint(min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1)',
                     ['La position compte : parcourez l’image par indices, avec deux boucles.', 'Gardez dans deux listes les colonnes et les lignes des pixels sombres. Les bords du cadre sont leurs `min` et leurs `max`.', 'Erreur classique : oublier le + 1. De la colonne 3 à la colonne 5, il y a 3 colonnes.'],
                     depart='img = «!aff»\n\n# À compléter\n', min=8, format='Quatre nombres, séparés par des espaces', donnees=d7,
                     erreurs=[('g = «g»\np = [(x, y) for y, l in enumerate(g) for x, v in enumerate(l) if v < «s»]\nxs, ys = zip(*p)\nprint(min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))', 'Il manque une colonne et une ligne : ajoutez 1 à chaque différence.'), ('g = «g»\np = [(x, y) for y, l in enumerate(g) for x, v in enumerate(l) if v < «s»]\nxs, ys = zip(*p)\nprint(min(ys), min(xs), max(ys) - min(ys) + 1, max(xs) - min(xs) + 1)', 'Vous avez inversé les lignes et les colonnes.')],
                     apres='C’est le petit carré qui entoure les visages quand vous prenez une photo.'),
            question('q8', 'Objets connectés · L’ultime défense', '''<p>Un capteur envoie chaque minute, sous forme de <b>texte</b>, la distance du zombie le plus proche. Certains messages sont <b>illisibles</b>. La sirène est éteinte au départ. Elle obéit à ces règles :</p><ul><li>distance <b>inférieure à «a»</b> : elle s’allume ;</li><li>distance <b>supérieure à «b»</b> : elle s’éteint ;</li><li>entre les deux, ou message illisible : elle garde son état.</li></ul><p>Affichez le nombre de <b>minutes</b> où la sirène est allumée (après traitement du message), le nombre de fois où elle <b>s’allume</b>, puis le nombre de messages <b>illisibles</b>.</p>''',
                     'messages = «l»\nallumee = False\nminutes = 0\nalertes = 0\nillisibles = 0\nfor m in messages:\n    avant = allumee\n    try:\n        d = int(m)\n        if d < «a»:\n            allumee = True\n        if d > «b»:\n            allumee = False\n    except:\n        illisibles = illisibles + 1\n    if allumee and not avant:\n        alertes = alertes + 1\n    if allumee:\n        minutes = minutes + 1\nprint(minutes, alertes, illisibles)',
                     ['Combinez le thermostat du TP Objets connectés 1 et le `try … except` du TP Objets connectés 2.', 'À chaque minute : gardez l’ancien état, essayez de lire le message, mettez l’état à jour, puis comptez.', 'Erreur classique : placer le comptage des minutes dans le `try`. La sirène reste allumée pendant un message illisible.'],
                     depart='messages = «l»\nallumee = False\nminutes = 0\nalertes = 0\nillisibles = 0\n\n# À compléter\n\nprint(minutes, alertes, illisibles)', min=10, format='Trois nombres, séparés par des espaces', donnees=d8,
                     erreurs=[('e = False\nn = c = k = 0\nfor m in «l»:\n    try:\n        d = int(m)\n        o = e\n        if d < «a»: e = True\n        if d > «b»: e = False\n        c += e and not o\n        n += e\n    except: k += 1\nprint(n, c, k)', 'Pendant un message illisible, la sirène garde son état : ces minutes comptent aussi.'), ('e = False\nn = c = k = 0\nfor m in «l»:\n    o = e\n    try:\n        d = int(m)\n        e = d < «a»\n    except: k += 1\n    c += e and not o\n    n += e\nprint(n, c, k)', 'Entre les deux seuils, la sirène doit garder son état.')],
                     apres='Tous les portails sont refermés. Il y a quelques mois, vous affichiez « Bonjour » : mesurez le chemin parcouru !'),
        ]),
        dict(t='Le gardien des mondes', plus=True, blocs=[
            question('q9', '★ Le mot de passe du gardien', '''<p>Le gardien ne répond qu’à un mot, caché sous deux couches. D’abord, chaque lettre a été <b>décalée de «k»</b> dans l’alphabet (après Z, on revient à A). Ensuite, son code a été écrit en <b>binaire</b> sur 8 bits.</p><p>Retrouvez le mot d’origine. Le code de A est 65.</p>''',
                     'code = "«!b»"\nmot = ""\nfor octet in code.split(" "):\n    n = int(octet, 2) - 65\n    mot = mot + chr((n - «k») % 26 + 65)\nprint(mot)',
                     ['Défaites les couches dans l’ordre inverse : d’abord le binaire, ensuite le décalage.', '`int(octet, 2)` donne le code. Retirez 65 pour obtenir un rang de 0 à 25, décalez, prenez le reste par 26, puis remettez 65.', 'Erreur classique : décaler dans le mauvais sens. Pour déchiffrer, on <b>retire</b> «k».'],
                     depart='code = "«!b»"\nmot = ""\n# À compléter\n\nprint(mot)', min=6, format='Un mot, en majuscules', donnees=d9,
                     erreurs=[('print("".join(chr(int(o, 2)) for o in "«!b»".split()))', 'La première couche est retirée. Il reste à défaire le décalage.'), ('print("".join(chr((int(o, 2) - 65 + «k») % 26 + 65) for o in "«!b»".split()))', 'Vous avez décalé dans le mauvais sens.')],
                     apres='L’alphabet n’a que 26 décalages possibles : même sans la clé, on peut tous les essayer.'),
            question('q10', '★ Construire une machine', '''<p>Un processeur ne connaît que des ordres très simples. Programmez celui-ci. Il a deux mémoires, A et B, et une variable `i` qui indique l’instruction à exécuter :</p><ul><li>`METTRE, m, n` : la mémoire m prend la valeur n ;</li><li>`AJOUTER, m, n` : on ajoute n à la mémoire m ;</li><li>`SAUTER, m, n` : si la mémoire m est <b>strictement positive</b>, on va à l’instruction d’indice n.</li></ul><p>Après chaque instruction, sauf en cas de saut, on passe à la suivante. Affichez la valeur finale de A, puis le <b>nombre d’instructions</b> exécutées.</p>''',
                     'prog = «p»\nmem = {"A": 0, "B": 0}\ni = 0\nnb = 0\nwhile i < len(prog):\n    ordre, m, n = prog[i]\n    nb = nb + 1\n    i = i + 1\n    if ordre == "METTRE":\n        mem[m] = n\n    elif ordre == "AJOUTER":\n        mem[m] = mem[m] + n\n    elif mem[m] > 0:\n        i = n\nprint(mem["A"], nb)',
                     ['Une boucle `while i < len(prog):`, qui lit l’instruction `prog[i]`, puis agit selon l’ordre.', 'Rangez les mémoires dans un dictionnaire. Augmentez i dès la lecture : un saut n’aura plus qu’à le remplacer.', 'Erreur classique : utiliser une boucle `for`. Elle ne permet pas de revenir en arrière.'],
                     depart='prog = «!aff»\nmem = {"A": 0, "B": 0}\ni = 0\nnb = 0\n# À compléter\n\nprint(mem["A"], nb)', min=8, format='Deux nombres, séparés par une espace', donnees=d10,
                     erreurs=[('m = {"A": 0, "B": 0}\nfor o, x, n in «p»:\n    if o == "METTRE": m[x] = n\n    if o == "AJOUTER": m[x] += n\nprint(m["A"], len(«p»))', 'Vous n’avez pas exécuté le saut : le programme revient plusieurs fois en arrière.')],
                     apres='Ce petit programme calcule une multiplication, avec des additions. Votre téléphone exécute des milliards d’ordres de ce genre par seconde.'),
            question('q11', '★ Le chemin le plus riche', '''<p>Nami traverse cette grille, du coin en haut à gauche au coin en bas à droite, en allant seulement vers la <b>droite</b> ou vers le <b>bas</b>. Elle ramasse l’or de chaque case. Quel est le meilleur total possible ?</p><p>Idée : le meilleur total pour arriver sur une case est son or, plus le <b>meilleur des deux</b> totaux d’où l’on peut venir, au-dessus et à gauche. Calculez une nouvelle grille, case par case.</p>''',
                     'or_ = «g»\nh = len(or_)\nl = len(or_[0])\nbest = []\nfor y in range(h):\n    ligne = []\n    for x in range(l):\n        haut = 0\n        gauche = 0\n        if y > 0:\n            haut = best[y - 1][x]\n        if x > 0:\n            gauche = ligne[x - 1]\n        ligne.append(or_[y][x] + max(haut, gauche))\n    best.append(ligne)\nprint(best[h - 1][l - 1])',
                     ['Construisez la grille `best` de haut en bas, et de gauche à droite : les deux valeurs nécessaires sont alors déjà connues.', 'Sur la première ligne, il n’y a rien au-dessus. Sur la première colonne, rien à gauche. Utilisez 0 dans ces cas.', 'Erreur classique : aller à chaque fois vers la case voisine la plus riche. Cette stratégie gloutonne passe à côté du meilleur chemin.'],
                     depart='or_ = «!aff»\nh = len(or_)\nl = len(or_[0])\nbest = []\n# À compléter\n', min=9, format='Un nombre', donnees=d11,
                     erreurs=[('g = «g»\nx = y = 0\nt = g[0][0]\nwhile (y, x) != (len(g) - 1, len(g[0]) - 1):\n    if x == len(g[0]) - 1 or (y < len(g) - 1 and g[y + 1][x] >= g[y][x + 1]): y += 1\n    else: x += 1\n    t += g[y][x]\nprint(t)', 'C’est la stratégie « au plus riche ». Elle ne donne pas le meilleur total.')],
                     apres='C’est la <b>programmation dynamique</b> : résoudre de petits problèmes, garder les résultats, et s’en servir pour les plus grands. Il y a 126 chemins possibles ici, mais seulement 30 cases à calculer.'),
            question('q12', '★ Sortir du labyrinthe', '''<p>Dernière épreuve. `X` est un mur, et `.` un passage. Vous partez en haut à gauche, et la sortie est en bas à droite. On se déplace d’une case vers le haut, le bas, la gauche ou la droite.</p><p>Affichez le nombre <b>minimal</b> de déplacements, puis le nombre de cases que l’on peut <b>atteindre</b>, départ compris.</p>''',
                     'plan = «g»\nh = len(plan)\nl = len(plan[0])\nd = {(0, 0): 0}\nfile = [(0, 0)]\nfor y, x in file:\n    for a, b in [(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)]:\n        if 0 <= a < h and 0 <= b < l and plan[a][b] == "." and (a, b) not in d:\n            d[(a, b)] = d[(y, x)] + 1\n            file.append((a, b))\nprint(d[(h - 1, l - 1)], len(d))',
                     ['Un labyrinthe est un graphe : chaque case libre est reliée à ses voisines libres. C’est encore la propagation d’une rumeur.', 'Gardez un dictionnaire des distances, dont les clés sont les positions `(y, x)`. Une case voisine, libre et pas encore vue, est à une distance de plus.', 'Erreur classique : oublier de vérifier que l’on reste dans la grille. `plan[-1]` ne provoque pas d’erreur, mais désigne la dernière ligne.'],
                     depart='plan = «!aff»\nh = len(plan)\nl = len(plan[0])\nd = {(0, 0): 0}        # distance de chaque case atteinte\nfile = [(0, 0)]\nfor y, x in file:      # la liste s’allonge pendant le parcours\n    # À compléter\n    ...\n\nprint(d[(h - 1, l - 1)], len(d))', min=10, format='Deux nombres, séparés par une espace', donnees=d12,
                     erreurs=[('g = «g»\nh = len(g)\nl = len(g[0])\nd = {(0, 0): 0}\nf = [(0, 0)]\nfor y, x in f:\n    for a, b in [(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)]:\n        if 0 <= a < h and 0 <= b < l and g[a][b] == "." and (a, b) not in d:\n            d[(a, b)] = d[(y, x)] + 1\n            f.append((a, b))\nprint(d[(h - 1, l - 1)], sum(x.count(".") for x in g))', 'Le trajet est juste. Mais certaines cases libres sont enfermées entre des murs : on ne peut pas les atteindre.')],
                     apres='Chaque héros est rentré chez lui. Vous savez maintenant programmer : la suite, c’est à vous de l’inventer.'),
        ]),
    ],
    cours=[
        cours('structures', 'Choisir la bonne structure', '''<table><thead><tr><th>Structure</th><th>Quand l’utiliser</th><th>Exemple</th></tr></thead><tbody><tr><td>Liste</td><td>une suite dont l’ordre compte</td><td>`[12, 8, 15]`</td></tr><tr><td>Tuple</td><td>quelques valeurs liées, qui ne changent pas</td><td>`(48.8, 2.3)`</td></tr><tr><td>Dictionnaire</td><td>retrouver une valeur à partir d’une clé, compter</td><td>`{"Lee": 4}`</td></tr><tr><td>Liste de dictionnaires</td><td>une table de données</td><td>`[{"nom": "Evoli", "pv": 55}]`</td></tr><tr><td>Dictionnaire de listes</td><td>un graphe</td><td>`{"Lee": ["Neji"]}`</td></tr><tr><td>Liste de listes</td><td>une grille, une image</td><td>`[[0, 255], [255, 0]]`</td></tr></tbody></table>'''),
        cours('schemas', 'Les schémas à connaître', '''<pre># compter ou additionner
total = 0
for v in l:
    total = total + v

# chercher un maximum
maxi = l[0]
for v in l:
    if v &gt; maxi:
        maxi = v

# filtrer
res = []
for v in l:
    if v &gt; 10:
        res.append(v)

# compter par catégorie
nb = {}
for v in l:
    if v not in nb:
        nb[v] = 0
    nb[v] = nb[v] + 1

# répéter tant que…
while x &gt; 1:
    x = x // 2</pre>'''),
        cours('themes', 'Sept thèmes, sept idées', '''<ul><li><b>Internet</b> : un message est découpé en paquets, remis dans l’ordre à l’arrivée.</li><li><b>Web</b> : une page est un texte balisé, trouvé grâce à son URL.</li><li><b>Réseaux sociaux</b> : les relations forment un graphe.</li><li><b>Données structurées</b> : des enregistrements, des descripteurs, des traitements.</li><li><b>Localisation</b> : une position se calcule à partir de distances.</li><li><b>Objets connectés</b> : mesurer, décider, agir, en boucle.</li><li><b>Photographie numérique</b> : une image est une grille de nombres.</li></ul><div class="retain"><b>À retenir.</b> Dans tous les cas, des informations sont représentées par des nombres ou des textes, puis traitées par un programme.</div>'''),
        cours('erreurs', 'Chercher une erreur', '''<table><thead><tr><th>Message</th><th>Cause fréquente</th></tr></thead><tbody><tr><td>`NameError`</td><td>variable mal orthographiée, ou jamais créée</td></tr><tr><td>`TypeError`</td><td>mélange d’un texte et d’un nombre</td></tr><tr><td>`IndexError`</td><td>indice trop grand dans une liste</td></tr><tr><td>`KeyError`</td><td>clé absente d’un dictionnaire</td></tr><tr><td>`IndentationError`</td><td>décalage oublié après `:`</td></tr></tbody></table><p>Aucun message, mais un résultat faux ? Ajoutez des `print` pour suivre les variables.</p>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Machine</b> : un processeur lit une instruction, l’exécute, puis passe à la suivante, ou saute ailleurs.</li><li><b>Programmation dynamique</b> : garder les résultats des petits problèmes pour résoudre les grands.</li><li><b>Parcours en largeur</b> : le plus court chemin dans un labyrinthe ou un réseau.</li></ul>'''),
    ],
    quiz=[
        quiz('Quelle structure choisir pour compter les votes de chaque candidat ?', ['Un tuple', 'Un dictionnaire', 'Un booléen', 'Une grille'], 1, 'Le nom du candidat est la clé, et le nombre de votes la valeur.'),
        quiz('Une image en niveaux de gris se représente par…', ['un dictionnaire', 'une liste de listes', 'un tuple', 'un nombre'], 1, 'Une liste de lignes, et chaque ligne est une liste de pixels.'),
        quiz('Que vaut `"12" + "3"` ?', ['15', '"123"', 'Une erreur', '"15"'], 1, 'Ce sont deux textes : ils sont mis bout à bout.'),
        quiz('Quand utiliser `while` plutôt que `for` ?', ['Quand on ne sait pas à l’avance combien de tours faire', 'Toujours', 'Pour parcourir une liste', 'Jamais'], 0, '`for` convient quand le nombre de tours est connu.'),
        quiz('Que signifie une `KeyError` ?', ['Un indice trop grand', 'Une clé absente du dictionnaire', 'Une variable inconnue', 'Un oubli de parenthèse'], 1, 'On peut tester avant avec `in`.'),
        quiz('Une fonction sans `return` renvoie…', ['0', '`None`', 'la dernière variable', 'une erreur'], 1, 'Ne confondez pas afficher et renvoyer.'),
        quiz('Quel lien garantit une communication chiffrée ?', ['`http://site.fr`', '`https://site.fr`', '`ftp://site.fr`', '`www.site.fr`'], 1, 'Le « s » signifie sécurisé.'),
        quiz('Quel est le rôle d’un actionneur ?', ['Mesurer', 'Agir sur l’environnement', 'Stocker des données', 'Chiffrer'], 1, 'Le capteur mesure, l’actionneur agit.'),
        quiz('★ La programmation dynamique consiste à…', ['écrire très vite', 'garder les résultats de petits problèmes pour en résoudre de plus grands', 'changer le programme pendant qu’il tourne', 'choisir au hasard'], 1, 'On évite ainsi de refaire les mêmes calculs.'),
    ])
