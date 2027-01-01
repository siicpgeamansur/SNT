from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Un voilier sur la mer, une île et une carte au trésor">' + ciel('#6cc5ee', '#d7f2fb') + '''
<circle cx="90" cy="40" r="24" fill="#ffe27a"/><g fill="#fff"><ellipse cx="250" cy="40" rx="42" ry="13"/><ellipse cx="280" cy="31" rx="27" ry="13"/><ellipse cx="610" cy="34" rx="38" ry="11"/><ellipse cx="586" cy="27" rx="22" ry="11"/></g>
<path d="M680 124q40-38 90-32t84 32z" fill="#e8cf8f"/><path d="M764 98q-4-34 8-54" stroke="#7d5430" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M772 44q-34-16-46 10 24-10 46-10zM772 44q34-18 50 6-26-10-50-6zM772 44q-14-28-34-22 20 6 34 22zM772 44q22-24 38-14-22 2-38 14z" fill="#3c9a4c"/>
<path d="M0 122q40-12 80 0t80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0v48H0z" fill="#2a8fc4"/>
<g><path d="M330 112h190l-26 38H360z" fill="#8a4f2a"/><path d="M330 112h190l-4 7H335z" fill="#c98a4b"/><path d="M424 112V22M374 112V52M476 112V46" stroke="#5b3318" stroke-width="5"/><path d="M394 34h62q8 30 0 54h-62q10-26 0-54z" fill="#fff8e6"/><path d="M352 60h44q6 20 0 38h-44q8-18 0-38zM456 56h42q6 22 0 40h-42q7-20 0-40z" fill="#fff1d0"/><path d="M424 22l34-9-34-9z" fill="#c9302c"/><path d="M520 112l34-16" stroke="#5b3318" stroke-width="5" stroke-linecap="round"/><path d="M398 46h61M401 72h58" stroke="#c9302c" stroke-width="5"/></g>
<path d="M0 144q40-12 80 0t80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0v26H0z" fill="#1c74a6"/>
<g transform="rotate(-6 150 128)"><path d="M90 96h124v62H90z" fill="#f2ddb0" stroke="#b98d4c" stroke-width="2"/><path d="M104 144q16-28 36-16t34-18" stroke="#8a5a2b" stroke-width="3" stroke-dasharray="6 5" fill="none"/><path d="M180 102l14 14M194 102l-14 14" stroke="#c9302c" stroke-width="4" stroke-linecap="round"/></g></svg>'''

NOMS = ['Luffy', 'Zoro', 'Nami', 'Usopp', 'Sanji', 'Chopper', 'Robin', 'Franky', 'Brook', 'Jinbe']
ILES = ['Alabasta', 'Skypiea', 'Dressrosa', 'Zou', 'Wano', 'Jaya', 'Ohara', 'Amazon']
MOTS = ['ananas', 'boussole', 'ancre', 'longue-vue', 'pirate', 'orage', 'trésor', 'île', 'requin', 'marin', 'navire', 'étoile', 'sabre', 'corsaire', 'écume', 'voile', 'tempête', 'lanterne', 'rhum', 'algue', 'perle', 'hamac', 'dauphin']

def acrostiche(r):
    cible = r.choice(['perle', 'sabre', 'rhum', 'tortue', 'navire', 'mat', 'voile', 'maree', 'salade', 'orteil', 'piment', 'poulpe'])
    par = {}
    for m in ['ananas', 'boussole', 'ancre', 'longue-vue', 'pirate', 'orage', 'trésor', 'iguane', 'requin', 'marin', 'navire', 'espadon', 'sabre', 'horizon', 'escale', 'voile', 'tempête', 'lanterne', 'rhum', 'algue', 'perle', 'hamac', 'dauphin', 'ukulélé', 'amiral', 'escadre', 'typhon', 'ruban', 'mousse', 'proue', 'ouragan', 'usure', 'sel', 'barque', 'drapeau', 'nageoire', 'île', 'loupe', 'récif', 'aviron', 'vague', 'écume']:
        if m[0].isascii(): par.setdefault(m[0], []).append(m)
    out = []
    for c in cible:
        l = [m for m in par[c] if m not in out and m != cible]; out.append(r.choice(l))
    return dict(mots=out)

def chasse(r):
    noms = r.sample(NOMS, 6); p = r.sample(range(30, 400), 6)
    return dict(noms=noms, primes=p)

def dicho(r):
    n = 200; l = sorted(r.sample(range(1, 2000), 31))
    return dict(liste=l, cible=r.choice(l))

def grille(r):
    L, C = r.randint(4, 6), r.randint(5, 7)
    g = [[r.randint(0, 9) for _ in range(C)] for _ in range(L)]
    i, j = r.randrange(1, L), r.randrange(1, C)
    if i == j: j = (j + 1) % C or 1
    if i == j: i = i - 1 if i > 1 else i + 1
    g[i][j] = r.randint(50, 99)
    return dict(carte=g, aff='[\n    ' + ',\n    '.join(map(repr, g)) + '\n]')

TP = dict(
    numero=5, titre='La carte au trésor', univers='One Piece', court='TP5',
    desc='TP de Python en ligne pour la seconde, dans l’univers de One Piece : listes, parcours, recherche du maximum et chaînes de caractères, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Cap sur Grand Line ! Un équipage, ce n’est pas une variable par pirate : c’est une <b>liste</b>. Primes, îles, provisions, messages codés… Vous allez ranger plusieurs valeurs sous un seul nom, puis les parcourir avec les boucles du TP 3. Au bout de la route, il y a un trésor, mais il faudra savoir lire la carte.</p>',
    notions=['Ranger plusieurs valeurs dans une <b>liste</b>', 'Lire et modifier un élément grâce à son <b>indice</b>', 'Ajouter avec `append`, compter avec `len`', 'Parcourir une liste ou un texte avec `for`', 'Chercher le maximum, filtrer, construire une nouvelle liste'],
    acquis=['boucles', 'accumulateur et compteur', 'conditions', 'fonctions'],
    parties=[
        dict(t='L’équipage', blocs=[
            lecon('Une liste', '<p>Une liste s’écrit entre crochets, avec des virgules. Chaque élément a un numéro, l’<b>indice</b>, qui commence à <b>0</b>. `len(liste)` donne le nombre d’éléments, et `liste.append(x)` ajoute x à la fin.</p>',
                  'iles = ["Jaya", "Wano", "Zou"]\nprint(iles[0])\niles[1] = "Ohara"\niles.append("Punk Hazard")\nprint(iles)\nprint(len(iles))', "Jaya\n['Jaya', 'Ohara', 'Zou', 'Punk Hazard']\n4"),
            question('q1', 'Qui est là ?', '''<p><b>Sans ordinateur</b>, quels sont les deux éléments affichés par la dernière ligne ?</p>''',
                     'equipage = «l»\nequipage[«i»] = "Vivi"\nequipage.append("Ace")\nprint(equipage[«j»], len(equipage))',
                     ['Écrivez les indices au-dessus de chaque nom, en commençant par 0.', 'La deuxième ligne remplace un élément. La troisième en ajoute un à la fin.', 'Erreur classique : compter à partir de 1. L’élément d’indice «j» est en position «j» + 1 quand on compte « normalement ».'],
                     depart='equipage = «l»\nequipage[«i»] = "Vivi"\nequipage.append("Ace")\nprint(equipage[«j»], len(equipage))', mode='tete', min=4, format='Un nom et un nombre, séparés par une espace',
                     donnees=lambda r: (lambda l: dict(l=l, i=r.choice([0, 4]), j=r.randint(1, 3)))(r.sample(NOMS, 5)),
                     erreurs=[('l = «l»\nprint(l[«j» - 1] if «j» - 1 != «i» else "Vivi", 6)', 'Le nombre est juste, mais vous avez compté les noms à partir de 1. Les indices commencent à 0.'), ('print(«l»[«j»], 5)', 'Le nom est juste. Mais `append` a ajouté un pirate : combien sont-ils maintenant ?')],
                     apres='Le dernier élément est `liste[len(liste) - 1]`, ou plus simplement `liste[-1]`.'),
            lecon('Parcourir une liste', '<p>`for x in liste:` donne à x chaque élément, l’un après l’autre. C’est la façon la plus simple de parcourir une liste. Avec un accumulateur, on fait une somme.</p>',
                  'primes = [30, 120, 16]\ntotal = 0\nfor p in primes:\n    total = total + p\nprint(total)', '166'),
            question('q2', 'Le montant des primes', '''<p>Voici les primes de l’équipage, en millions de berries. Écrivez la fonction `total(liste)` qui renvoie leur somme, <b>sans</b> utiliser `sum`. Affichez le total, puis la <b>moyenne en nombre entier</b> (avec `//`).</p>''',
                     'primes = «l»\n\ndef total(liste):\n    somme = 0\n    for p in liste:\n        somme = somme + p\n    return somme\n\nprint(total(primes), total(primes) // len(primes))',
                     ['C’est l’accumulateur du TP 3, avec `for p in liste`.', 'La moyenne est le total divisé par le nombre d’éléments, `len(primes)`.', 'Erreur classique : placer `return somme` dans la boucle. On n’obtiendrait que la première prime.'],
                     depart='primes = «l»\n\ndef total(liste):\n    somme = 0\n    # À compléter\n    return somme\n\nprint(total(primes), ...)', format='Deux nombres, séparés par une espace',
                     donnees=lambda r: dict(l=[r.randint(16, 500) for _ in range(r.randint(8, 12))]),
                     erreurs=[('l=«l»\nprint(l[0], l[0]//len(l))', 'Vous n’avez que la première prime : `return` est sans doute dans la boucle.'), ('l=«l»\nprint(sum(l), sum(l)/len(l))', 'La moyenne doit être un nombre entier : utilisez `//`.')],
                     apres='`sum(liste)` existe déjà, mais savoir l’écrire permet de faire toutes les variantes.'),
            question('q3', 'Les pirates dangereux', '''<p>La Marine surveille les primes <b>strictement supérieures</b> à «s» millions. Construisez la liste `surveilles` qui contient seulement ces primes, dans le même ordre, puis affichez-la.</p>''',
                     'primes = «l»\nsurveilles = []\nfor p in primes:\n    if p > «s»:\n        surveilles.append(p)\nprint(surveilles)',
                     ['Partez d’une liste vide, `[]`, et ajoutez-y les éléments qui conviennent.', 'Dans la boucle, un `if`, puis `surveilles.append(p)`.', 'Erreur classique : écrire `surveilles = surveilles.append(p)`. La méthode `append` modifie la liste mais ne renvoie rien : on obtiendrait `None`.'],
                     depart='primes = «l»\nsurveilles = []\n# À compléter\n\nprint(surveilles)', format='La liste affichée, avec ou sans les crochets',
                     donnees=lambda r: (lambda s: dict(s=s, l=(lambda a: (r.shuffle(a), a)[1])([s] + r.sample(range(20, s), 5) + r.sample(range(s + 1, 500), r.randint(3, 4)))))(r.choice([100, 150, 200])),
                     erreurs=[('print([p for p in «l» if p >= «s»])', '« Strictement supérieures » : une prime égale à «s» n’est pas surveillée.'), ('print([p for p in «l» if p < «s»])', 'Vous avez gardé les autres : vérifiez le sens de la comparaison.')],
                     apres='Partir d’une liste vide et la remplir dans une boucle : c’est l’un des gestes les plus utiles en Python.'),
            question('q4', 'La plus grosse prime', '''<p>Deux listes vont ensemble : `primes[i]` est la prime du pirate `noms[i]`. Affichez <b>le nom</b> du pirate qui a la plus grosse prime, puis sa prime. N’utilisez pas `max`.</p><p>Ici, il faut connaître l’<b>indice</b> : parcourez donc avec `for i in range(len(primes))`.</p>''',
                     'noms = «noms»\nprimes = «primes»\nimax = 0\nfor i in range(len(primes)):\n    if primes[i] > primes[imax]:\n        imax = i\nprint(noms[imax], primes[imax])',
                     ['Gardez en mémoire l’indice du « champion provisoire », en partant de 0.', 'Si `primes[i] > primes[imax]`, alors `imax = i`. À la fin, affichez `noms[imax]`.', 'Erreur classique : confondre l’indice et la valeur. `imax` est une position, et non une prime.'],
                     depart='noms = «noms»\nprimes = «primes»\n\nimax = 0          # indice du champion provisoire\nfor i in range(len(primes)):\n    # À compléter\n    ...\nprint(... , ...)', min=8, format='Le nom et la prime, séparés par une espace', donnees=chasse,
                     erreurs=[('n=«noms»\np=«primes»\nprint(p.index(max(p)), max(p))', 'Vous affichez l’indice. Il reste à l’utiliser : `noms[imax]`.'), ('n=«noms»\np=«primes»\nk=p.index(min(p))\nprint(n[k], p[k])', 'C’est la plus petite prime : vérifiez le sens de la comparaison.'), ('n=«noms»\np=«primes»\nprint(n[0], p[0])', 'Le champion n’a jamais changé. Vérifiez que `imax = i` est bien dans le `if`.')],
                     apres='`for x in liste` quand la valeur suffit, `for i in range(len(liste))` quand on a besoin de la position.'),
        ]),
        dict(t='Messages codés', blocs=[
            lecon('Un texte se parcourt comme une liste', '<p>`for c in texte:` donne chaque caractère. On peut aussi lire `texte[0]` ou `len(texte)`. En revanche, on ne peut pas modifier un caractère : on construit un <b>nouveau</b> texte, en partant de `""`.</p>',
                  'secret = ""\nfor c in "L-U-N-E":\n    if c != "-":\n        secret = secret + c\nprint(secret)', 'LUNE'),
            question('q5', 'Le message parasité', '''<p>Un escargophone a reçu ce message, brouillé par des caractères parasites `«p»`. Retirez-les et affichez le texte obtenu, <b>suivi de</b> son nombre de caractères.</p>''',
                     'message = "«!m»"\npropre = ""\nfor c in message:\n    if c != "«!p»":\n        propre = propre + c\nprint(propre, len(propre))',
                     ['Parcourez le message, et ne gardez que les bons caractères.', 'La condition est `if c != "«p»":`, puis `propre = propre + c`.', 'Erreur classique : écrire `propre = c`. Il ne resterait que le dernier caractère.'],
                     depart='message = "«!m»"\npropre = ""\n# À compléter\n\nprint(propre, ...)', format='Le texte puis le nombre, séparés par une espace',
                     donnees=lambda r: (lambda p, s: dict(p=p, m=''.join(c + p * r.choice([0, 1, 1, 2]) for c in s)))(r.choice(['#', '*', '@', '%']), r.choice(['CAP_SUR_' + i.upper() for i in ILES] + ['LA_MARINE_ARRIVE', 'TEMPETE_AU_NORD', 'PLUS_DE_PROVISIONS', 'RENDEZ_VOUS_AU_PORT'])),
                     erreurs=[('m="«!m»"\ns=m.replace("«!p»","")\nprint(s[-1], 1)', 'Il ne reste que le dernier caractère : il faut <b>ajouter</b> c au texte déjà construit.'), ('m="«!m»"\nprint(m.replace("«!p»",""), len(m))', 'Le texte est juste, mais vous avez compté les caractères du message d’origine.')],
                     apres='`message.replace("«p»", "")` fait la même chose en une ligne. Vous savez maintenant ce qui se passe à l’intérieur.'),
            question('q6', 'Les premières lettres', '''<p>Le mot de passe est caché dans une liste : il est formé de la <b>première lettre</b> de chaque mot. Écrivez la fonction `mot_cache(mots)` qui le renvoie, puis affichez-le.</p>''',
                     'mots = «mots»\n\ndef mot_cache(mots):\n    resultat = ""\n    for mot in mots:\n        resultat = resultat + mot[0]\n    return resultat\n\nprint(mot_cache(mots))',
                     ['À chaque tour, `mot` est un texte. Comment obtenir son premier caractère ?', 'La première lettre est `mot[0]`. Ajoutez-la au résultat.', 'Erreur classique : écrire `mots[0]`, avec un s. C’est le premier mot de la liste, et non une lettre.'],
                     depart='mots = «mots»\n\ndef mot_cache(mots):\n    resultat = ""\n    # À compléter\n    return resultat\n\nprint(mot_cache(mots))', donnees=acrostiche,
                     erreurs=[('print("".join(m[1] for m in «mots»))', 'Vous avez pris la deuxième lettre : la première est à l’indice 0.'), ('print("".join(m[-1] for m in «mots»))', 'Vous avez pris la dernière lettre de chaque mot.'), ('print(«mots»[0][0])', 'Une seule lettre : `return` est sans doute dans la boucle.')],
                     apres='Une liste de textes contient deux niveaux : `mots[2]` est un mot, `mots[2][0]` sa première lettre.'),
            question('q7', 'Suivre les indications', '''<p>La carte donne un trajet, lettre par lettre : N (nord, y augmente de 1), S (sud, y diminue de 1), E (est, x augmente de 1), O (ouest, x diminue de 1). On part du point x = 0, y = 0.</p><p>Affichez la position finale : `print(x, y)`.</p>''',
                     'trajet = "«!t»"\nx = 0\ny = 0\nfor pas in trajet:\n    if pas == "N":\n        y = y + 1\n    elif pas == "S":\n        y = y - 1\n    elif pas == "E":\n        x = x + 1\n    elif pas == "O":\n        x = x - 1\nprint(x, y)',
                     ['Parcourez le trajet caractère par caractère, avec quatre cas.', 'Attention : N et S changent y, E et O changent x.', 'Erreur classique : oublier les guillemets. `pas == N` cherche une variable nommée N.'],
                     depart='trajet = "«!t»"\nx = 0\ny = 0\n# À compléter\n\nprint(x, y)', min=7, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: (lambda a, b: dict(t=''.join(r.choice([a, a, b, 'NSEO'[r.randrange(4)]]) for _ in range(r.randint(18, 26)))))(r.choice('NS'), r.choice('EO')),
                     erreurs=[('t="«!t»"\nprint(t.count("N")-t.count("S"), t.count("E")-t.count("O"))', 'Vous avez échangé x et y. Est et ouest correspondent à x.'), ('t="«!t»"\nprint(t.count("O")-t.count("E"), t.count("N")-t.count("S"))', 'Vers l’est, x augmente. Vers l’ouest, il diminue.')],
                     apres='C’est exactement ainsi qu’un robot ou un personnage de jeu vidéo exécute une suite d’ordres.'),
        ]),
        dict(t='La grande route', intro='Un problème complet, pour finir la partie classique.', blocs=[
            question('q8', 'Jusqu’où ira le navire ?', '''<p>La liste `distances` donne le nombre de jours de mer entre chaque île et la suivante. Le navire a des vivres pour «v» jours. Il s’arrête à la dernière île qu’il peut atteindre, <b>sans jamais dépasser</b> ses réserves.</p>
<p>Écrivez la fonction `iles_atteintes(distances, vivres)`, qui renvoie le nombre d’îles atteintes. Affichez ce nombre, puis le nombre de jours de vivres restants.</p>''',
                     'distances = «l»\nvivres = «v»\n\ndef iles_atteintes(distances, vivres):\n    nb = 0\n    while nb < len(distances) and distances[nb] <= vivres:\n        vivres = vivres - distances[nb]\n        nb = nb + 1\n    return nb\n\nn = iles_atteintes(distances, vivres)\nreste = vivres\nfor i in range(n):\n    reste = reste - distances[i]\nprint(n, reste)',
                     ['On avance tant que la prochaine étape est possible : c’est un `while`.', 'La condition est double : il reste des îles, `nb < len(distances)`, et les vivres suffisent, `distances[nb] <= vivres`.', 'Erreur classique : sauter une étape trop longue pour prendre la suivante. Le navire suit la route dans l’ordre et s’arrête à la première étape impossible.'],
                     depart='distances = «l»\nvivres = «v»\n\ndef iles_atteintes(distances, vivres):\n    nb = 0\n    # À compléter\n\n    return nb\n\nn = iles_atteintes(distances, vivres)\nreste = vivres\n# À compléter : retirez les n premières distances\n\nprint(n, reste)', min=10, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: (lambda l, k: dict(l=l, v=sum(l[:k]) + r.randint(1, l[k] - 1)))(*(lambda l: (l, r.randint(4, 7)))([r.randint(4, 15) for _ in range(6)] + [r.randint(9, 15) for _ in range(3)] + [2, 1, 3])),
                     erreurs=[('l=«l»\nv=«v»\nn=0\nfor d in l:\n    if d<=v:\n        v-=d\n        n+=1\nprint(n, v)', 'Vous avez sauté une étape trop longue pour continuer plus loin. Le voyage s’arrête à la première étape impossible.'), ('l=«l»\nv=«v»\nn=0\nwhile v>0:\n    v-=l[n]\n    n+=1\nprint(n, v)', 'Les vivres sont négatifs : vous avez fait une étape de trop. Vérifiez <b>avant</b> de partir que les vivres suffisent.')],
                     apres='Dans `A and B`, Python ne calcule pas B si A est faux. Ici, cela évite de lire une île qui n’existe pas. L’ordre des deux conditions est donc important.'),
            question('q9', 'Le partage du butin', '''<p>L’équipage a trouvé des sacs de pièces. Luffy prend le <b>plus gros</b> sac et Nami le <b>plus petit</b>. Les sacs restants sont réunis et partagés en parts égales entre «n» pirates.</p><p>Combien de pièces reçoit chaque pirate, et combien en reste-t-il ? Ici, vous pouvez utiliser `sum`, `max` et `min`.</p>''',
                     'sacs = «l»\nbutin = sum(sacs) - max(sacs) - min(sacs)\nprint(butin // «n», butin % «n»)',
                     ['Calculez d’abord combien de pièces il reste à partager.', '`sum(sacs) - max(sacs) - min(sacs)`, puis le quotient entier et le reste du TP 1.', 'Erreur classique : utiliser `/` au lieu de `//` et `%`.'],
                     depart='sacs = «l»\n\n# À compléter\nbutin = ...\nprint(... , ...)', min=4, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: dict(l=r.sample(range(40, 400), 9), n=r.randint(6, 9)),
                     erreurs=[('print(sum(«l») // «n», sum(«l») % «n»)', 'Vous n’avez pas retiré les sacs de Luffy et de Nami.'), ('b=sum(«l»)-max(«l»)\nprint(b // «n», b % «n»)', 'Vous n’avez pas retiré le sac de Nami, le plus petit.')],
                     apres='`sum`, `max`, `min` et `len` fonctionnent sur toutes les listes de nombres.'),
        ]),
        dict(t='Le One Piece', plus=True, blocs=[
            lecon('Construire une liste en une ligne', '<p>Une <b>liste en compréhension</b> crée une liste à partir d’une autre, avec un filtre facultatif.</p>',
                  'l = [5, 12, 8, 20]\nprint([2 * x for x in l])\nprint([x for x in l if x > 10])', '[10, 24, 16, 40]\n[12, 20]'),
            question('q10', '★ Le code de César', '''<p>Le message a été chiffré en <b>avançant</b> chaque lettre de «k» positions dans l’alphabet (après z, on revient à a). Pour le lire, il faut donc reculer.</p>
<p>`ord("a")` vaut 97 et donne le numéro d’un caractère. `chr(97)` vaut "a" et fait l’inverse. Pour une lettre c, le rang de 0 à 25 est `ord(c) - 97`. Déchiffrez le message.</p>''',
                     'message = "«!m»"\nclair = ""\nfor c in message:\n    rang = (ord(c) - 97 - «k») % 26\n    clair = clair + chr(97 + rang)\nprint(clair)',
                     ['Pour chaque lettre : calculez son rang, reculez, puis retrouvez la lettre.', '`rang = (ord(c) - 97 - «k») % 26`, puis `chr(97 + rang)`. Le `% 26` fait revenir à la fin de l’alphabet.', 'Erreur classique : avancer au lieu de reculer. Le résultat serait encore plus illisible.'],
                     depart='message = "«!m»"\nclair = ""\n# À compléter\n\nprint(clair)', min=8, format='Le message déchiffré (un ou plusieurs mots collés)',
                     donnees=lambda r: (lambda k, s: dict(k=k, m=''.join(chr(97 + (ord(c) - 97 + k) % 26) for c in s)))(r.randint(3, 22), r.choice(['sousletroisiemepalmier', 'derrierelacascade', 'aufonddelagrotte', 'danslaboiteamusique', 'souslapierreplate', 'danslacaledunavire', 'ausommetduvolcan', 'danslephareabandonne', 'souslestatue', 'danslepuitssec', 'derriereletableau', 'aupieddelafalaise'])),
                     erreurs=[('print("".join(chr(97+(ord(c)-97+«k»)%26) for c in "«!m»"))', 'Vous avez avancé les lettres une seconde fois. Pour déchiffrer, il faut reculer.')],
                     apres='Il n’y a que 25 décalages possibles : on casse ce code en les essayant tous. Les chiffrements modernes en ont bien plus.'),
            question('q11', '★ Le trésor sur la grille', '''<p>La carte est une <b>liste de listes</b> : `carte[i][j]` est la valeur à la ligne i et à la colonne j. Le trésor est la seule valeur <b>supérieure ou égale à 50</b>.</p><p>Affichez sa ligne et sa colonne (numérotées à partir de 0), puis la <b>somme de toute sa ligne</b>.</p>''',
                     'carte = «carte»\nfor i in range(len(carte)):\n    for j in range(len(carte[i])):\n        if carte[i][j] >= 50:\n            print(i, j, sum(carte[i]))',
                     ['Il faut deux boucles imbriquées, l’une pour les lignes, l’autre pour les colonnes.', '`len(carte)` est le nombre de lignes, `len(carte[i])` le nombre de colonnes. `carte[i]` est une ligne entière.', 'Erreur classique : inverser i et j. La ligne vient toujours en premier.'],
                     depart='carte = «!aff»\n\n# À compléter\n', min=8, format='Trois nombres, séparés par des espaces', donnees=grille,
                     erreurs=[('c=«carte»\nfor i in range(len(c)):\n    for j in range(len(c[i])):\n        if c[i][j]>=50: print(j, i, sum(c[i]))', 'Vous avez inversé la ligne et la colonne.'), ('c=«carte»\nfor i in range(len(c)):\n    for j in range(len(c[i])):\n        if c[i][j]>=50: print(i+1, j+1, sum(c[i]))', 'Vous avez numéroté à partir de 1. Les indices commencent à 0.')],
                     apres='Une photo numérique est exactement cela : une liste de lignes, chacune étant une liste de pixels.'),
            question('q12', '★ La recherche de Nami', '''<p>Les numéros de la liste sont <b>triés</b>. Pour trouver un numéro, Nami regarde celui du milieu, puis ne garde que la bonne moitié, et recommence. C’est la <b>recherche dichotomique</b>.</p>
<pre>debut = 0
fin = len(liste) - 1
milieu = (debut + fin) // 2</pre><p>Si `liste[milieu]` est trop petit, le nouveau début est `milieu + 1`. S’il est trop grand, la nouvelle fin est `milieu - 1`. Affichez l’indice du numéro «cible», puis le nombre de numéros regardés (celui qui est trouvé compte aussi).</p>''',
                     'liste = «liste»\ncible = «cible»\ndebut = 0\nfin = len(liste) - 1\nregards = 0\nwhile debut <= fin:\n    milieu = (debut + fin) // 2\n    regards = regards + 1\n    if liste[milieu] == cible:\n        break\n    elif liste[milieu] < cible:\n        debut = milieu + 1\n    else:\n        fin = milieu - 1\nprint(milieu, regards)',
                     ['La boucle continue tant que `debut <= fin`. On peut en sortir avec `break` dès que la cible est trouvée.', 'À chaque tour : recalculez `milieu`, ajoutez 1 au compteur, puis comparez.', 'Erreur classique : calculer `milieu` une seule fois, avant la boucle.'],
                     depart='liste = «liste»\ncible = «cible»\ndebut = 0\nfin = len(liste) - 1\nregards = 0\n\n# À compléter\n\nprint(milieu, regards)', min=10, format='Deux nombres, séparés par une espace', donnees=dicho, bug=True,
                     erreurs=[('l=«liste»\nprint(l.index(«cible»), l.index(«cible»)+1)', 'C’est le nombre de regards en parcourant la liste depuis le début. Avec la dichotomie, il en faut beaucoup moins.')],
                     apres='31 numéros demandent 5 regards au plus. Pour un million, il en suffit de 20. La complexité est <b>logarithmique</b>.'),
        ]),
    ],
    cours=[
        cours('listes', 'Les listes', '''<table><thead><tr><th>Écriture</th><th>Effet</th></tr></thead><tbody><tr><td>`l = [4, 7, 9]`</td><td>crée une liste de 3 éléments</td></tr><tr><td>`l[0]`</td><td>premier élément : 4</td></tr><tr><td>`l[-1]`</td><td>dernier élément : 9</td></tr><tr><td>`l[1] = 5`</td><td>remplace l’élément d’indice 1</td></tr><tr><td>`l.append(3)`</td><td>ajoute 3 à la fin</td></tr><tr><td>`len(l)`</td><td>nombre d’éléments</td></tr><tr><td>`7 in l`</td><td>`True` si 7 est dans la liste</td></tr></tbody></table><div class="retain"><b>À retenir.</b> Une liste de n éléments a des indices de 0 à n − 1. Au-delà, Python signale une `IndexError`.</div>'''),
        cours('parcours', 'Parcourir', '''<pre>for x in liste:                # quand la valeur suffit
    print(x)

for i in range(len(liste)):    # quand il faut la position
    print(i, liste[i])</pre><p>Ne confondez pas l’<b>indice</b> (la position) et la <b>valeur</b> (le contenu).</p>'''),
        cours('recettes', 'Les recettes à connaître', '''<pre># filtrer
resultat = []
for x in liste:
    if x > 10:
        resultat.append(x)

# chercher le maximum
maxi = liste[0]
for x in liste:
    if x > maxi:
        maxi = x</pre><div class="retain"><b>À retenir.</b> Pour le maximum, on part du premier élément, et non de 0 : si tous les nombres sont négatifs, 0 serait faux.</div>'''),
        cours('textes', 'Les textes', '''<ul><li>`texte[0]`, `len(texte)` et `for c in texte` fonctionnent comme avec une liste.</li><li>On ne peut pas modifier un caractère : on construit un nouveau texte à partir de `""`.</li><li>`texte.upper()`, `texte.lower()`, `texte.replace("a", "b")` renvoient un nouveau texte.</li><li>`"a" in "pirate"` vaut `True`.</li></ul>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li>Liste en compréhension : `[x * 2 for x in l if x > 0]`.</li><li>Liste de listes : `carte[i][j]`, ligne puis colonne.</li><li>`ord` et `chr` relient un caractère et son numéro.</li><li>Recherche dichotomique dans une liste triée : on divise par 2 à chaque étape.</li><li>Attention : `b = a` ne copie pas une liste, les deux noms désignent la même. Pour copier : `b = a[:]`.</li></ul>'''),
    ],
    quiz=[
        quiz('Avec `l = [8, 3, 5]`, que vaut `l[1]` ?', ['8', '3', '5', 'Une erreur'], 1, 'Les indices commencent à 0 : `l[1]` est le deuxième élément.'),
        quiz('Avec `l = [8, 3, 5]`, que donne `l[3]` ?', ['5', '3', '0', 'Une `IndexError`'], 3, 'Les indices vont de 0 à 2.'),
        quiz('Que fait `l.append(4)` ?', ['Il ajoute 4 à la fin de la liste', 'Il ajoute 4 à tous les éléments', 'Il remplace l’élément 4', 'Il crée une nouvelle liste sans changer l'], 0, '`append` modifie la liste elle-même et ne renvoie rien.'),
        quiz('Dans `for x in ["a", "b", "c"]`, que vaut x au premier tour ?', ['0', '1', '"a"', '["a", "b", "c"]'], 2, 'x prend directement la valeur des éléments, et non leur position.'),
        quiz('Pour chercher le maximum d’une liste `l`, par quoi commencer ?', ['`maxi = 0`', '`maxi = l[0]`', '`maxi = len(l)`', '`maxi = []`'], 1, 'On part d’un élément de la liste. Avec 0, le résultat serait faux si tout est négatif.'),
        quiz('Comment obtenir le dernier élément de `l` ?', ['`l[len(l)]`', '`l[len(l) - 1]`', '`l[last]`', '`l[0]`'], 1, '`l[len(l) - 1]`, ou `l[-1]`.'),
        quiz('Avec `mot = "pirate"`, que fait `mot[0] = "P"` ?', ['Il donne « Pirate »', 'Il provoque une erreur', 'Il donne « P »', 'Il ne fait rien'], 1, 'Un texte ne peut pas être modifié. On écrit par exemple `mot = "P" + mot[1:]`.'),
        quiz('★ Une liste triée contient 1 000 éléments. Combien de comparaisons au plus avec une dichotomie ?', ['10', '100', '500', '1 000'], 0, '2<sup>10</sup> = 1 024 : dix divisions par 2 suffisent.'),
    ])
