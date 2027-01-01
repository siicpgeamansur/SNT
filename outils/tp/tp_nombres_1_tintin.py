from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Une fusée s’élève au-dessus de la Lune, la Terre au loin">' + ciel('#0c1233', '#2b3d78') + '''
<g fill="#fff"><circle cx="60" cy="30" r="1.6"/><circle cx="150" cy="70" r="1.4"/><circle cx="250" cy="24" r="1.8"/><circle cx="350" cy="60" r="1.3"/><circle cx="590" cy="26" r="1.7"/><circle cx="690" cy="76" r="1.4"/><circle cx="900" cy="96" r="1.6"/><circle cx="460" cy="20" r="1.3"/></g>
<circle cx="810" cy="52" r="34" fill="#3f8fd6"/><path d="M788 34q14-10 26-4t4 16-18 8-18-6zM812 64q16-6 22 2t-8 14-16-6z" fill="#67b26b"/>
<path d="M0 142q240-40 480-22t480 8v42H0z" fill="#c9c6bb"/><g fill="#aaa79b"><ellipse cx="130" cy="148" rx="40" ry="8"/><ellipse cx="330" cy="140" rx="26" ry="5"/><ellipse cx="700" cy="146" rx="46" ry="8"/><ellipse cx="880" cy="150" rx="24" ry="5"/></g>
<g transform="translate(470 74) rotate(16)"><path d="M0-58c20 20 24 50 16 84h-32c-8-34-4-64 16-84z" fill="#e4453a"/><path d="M-19-14h38l1 16h-40z" fill="#fff"/><circle cy="-26" r="7" fill="#cfe9ff" stroke="#8f211a" stroke-width="2.5"/><path d="M-16 10l-20 30 20-10zM16 10l20 30-20-10z" fill="#a92b22"/><path d="M-10 28h20l-10 36z" fill="#ffb53d"/><path d="M-5 28h10l-5 20z" fill="#fff2b0"/></g>
<g font-family="ui-monospace,monospace" font-size="17" fill="#9fd0ff" opacity=".75"><text x="70" y="108">01001100</text><text x="210" y="84">01010101</text><text x="560" y="112">01001110</text></g></svg>'''

def bits(r, n, un=True):
    while True:
        b = ''.join(r.choice('01') for _ in range(n))
        if (not un or b[0] == '1') and b != b[::-1]: return b

def parite(r):
    l, k = [], r.sample(range(8), r.randint(2, 3))
    for i in range(8):
        b = bits(r, 7, False); p = b.count('1') % 2
        l.append(b + str(1 - p if i in k else p))
    return dict(l=l)

BIN = 'def binaire(n):\n    texte = ""\n    while n > 0:\n        texte = str(n % 2) + texte\n        n = n // 2\n    return texte\n'

TP = dict(
    numero=1, label='TP Nombres 1', titre='Le calculateur de la fusée', univers='Tintin', court='TPN1',
    desc='TP de Python en ligne pour la seconde, dans l’univers de Tintin : compter en binaire, convertir et vérifier des octets, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Le professeur Tournesol prépare une fusée pour la Lune. Son calculateur ne comprend que des <b>0</b> et des <b>1</b>, et Milou vient d’arracher la notice. À vous d’écrire en Python les conversions de l’atelier <a href="activite_snt_representation_nombres.html">Représentation des nombres</a>, avant la fin du compte à rebours.</p>',
    notions=['Lire un nombre binaire grâce aux <b>poids</b>', 'Convertir un nombre décimal par <b>divisions successives</b>', 'Construire un texte par la gauche : `texte = c + texte`', 'Passer du nombre au texte et inversement : `str`, `int(texte, 2)`', 'Détecter une erreur de transmission'],
    acquis=['`//` et `%`', 'boucles `for` et `while`', 'fonctions', 'listes et textes'],
    parties=[
        dict(t='Lire le binaire', blocs=[
            lecon('Le poids de chaque bit', '<p>Dans un nombre binaire, chaque chiffre (un <b>bit</b>) a un poids. De droite à gauche : 1, 2, 4, 8, 16… On additionne les poids des bits à 1. En Python, `int(texte, 2)` fait cette lecture : le 2 indique la base.</p>',
                  '# 1101 : 8 + 4 + 1\nprint(int("1101", 2))', '13'),
            question('q1', 'Le voyant de contrôle', '''<p>Le tableau de bord affiche `«!b»`. <b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'print(int("«!b»", 2))',
                     ['Écrivez sous chaque bit son poids, en partant de la droite : 1, 2, 4, 8, 16, 32.', 'N’additionnez que les poids placés sous un 1.', 'Erreur classique : commencer les poids par la gauche. Le bit de droite vaut toujours 1.'],
                     depart='print(int("«!b»", 2))', mode='tete', min=4, donnees=lambda r: dict(b=bits(r, 6)),
                     erreurs=[('print(int("«!b»"[::-1], 2))', 'Vous avez placé les poids de gauche à droite. Le poids 1 est à droite.'), ('print("«!b»".count("1"))', 'Vous avez compté les bits à 1. Il faut additionner leurs poids.')],
                     apres='C’est le même principe qu’en décimal : 352 = 3 × 100 + 5 × 10 + 2 × 1.'),
            question('q2', 'Combien de bits ?', '''<p>Avec n bits, on peut écrire 2<sup>n</sup> valeurs différentes. Le calculateur doit distinguer «v» positions de la fusée.</p><p>Quel est le <b>plus petit nombre de bits</b> suffisant ? En Python, 2<sup>n</sup> s’écrit `2 ** n`.</p>''',
                     'n = 0\nwhile 2 ** n < «v»:\n    n = n + 1\nprint(n)',
                     ['On augmente n jusqu’à ce que 2<sup>n</sup> soit assez grand : c’est un `while`.', 'La boucle continue tant que `2 ** n < «v»`.', 'Erreur classique : écrire `2 * n` au lieu de `2 ** n`. Le nombre de bits serait énorme.'],
                     depart='n = 0\nwhile ... :\n    n = n + 1\nprint(n)', min=4, donnees=lambda r: (lambda k: dict(v=r.randint(2 ** (k - 1) + 2, 2 ** k - 1)))(r.randint(6, 20)),
                     erreurs=[('n = 0\nwhile 2 ** n < «v»:\n    n = n + 1\nprint(n - 1)', 'Il manque un bit : avec ce nombre, on n’a pas assez de valeurs différentes.'), ('print((«v» + 1) // 2)', 'Avez-vous écrit `2 * n` au lieu de `2 ** n` ?')],
                     apres='Un bit de plus double le nombre de valeurs. 10 bits suffisent pour 1 000 positions, 20 bits pour un million.'),
            question('q3', 'Lire bit après bit', '''<p>Voici une méthode sans tableau de poids. On part de 0, et pour chaque bit lu <b>de gauche à droite</b> : on <b>double</b> la valeur, puis on ajoute le bit.</p><p>Écrivez la fonction `valeur(bits)` avec cette méthode, sans utiliser `int(..., 2)`. Affichez `valeur("«!b»")`. Vérifiez d’abord que `valeur("1101")` vaut 13.</p>''',
                     'def valeur(bits):\n    v = 0\n    for c in bits:\n        v = 2 * v + int(c)\n    return v\n\nprint(valeur("«!b»"))',
                     ['On parcourt le texte comme au TP 5 : `for c in bits:`.', 'c est un texte, "0" ou "1". Pour l’ajouter à un nombre : `int(c)`.', 'Erreur classique : ajouter le bit avant de doubler. L’ordre est : doubler, puis ajouter.'],
                     depart='def valeur(bits):\n    v = 0\n    for c in bits:\n        v = ...\n    return v\n\nprint(valeur("1101"))     # doit afficher 13\nprint(valeur("«!b»"))', min=6, donnees=lambda r: dict(b=bits(r, 14)),
                     erreurs=[('v = 0\nfor c in "«!b»":\n    v = 2 * (v + int(c))\nprint(v)', 'C’est le double du bon résultat : vous ajoutez le bit avant de doubler.'), ('print(int("«!b»"[::-1], 2))', 'Le nombre a été lu de droite à gauche.')],
                     apres='Cette méthode évite de calculer les puissances de 2. Elle fonctionne dans toutes les bases : il suffit de remplacer 2.'),
        ]),
        dict(t='Écrire en binaire', blocs=[
            lecon('Les divisions par 2', '<p>Pour passer en binaire, on divise par 2 plusieurs fois. Les <b>restes</b>, lus du dernier au premier, donnent les bits. `n % 2` est le reste, `n // 2` le quotient.</p><p>Comme le premier reste est le bit de droite, chaque nouveau reste s’ajoute <b>à gauche</b> du texte.</p>',
                  'texte = "B"\ntexte = texte + "C"    # à droite\ntexte = "A" + texte    # à gauche\nprint(texte)', 'ABC'),
            question('q4', 'Le programme de Milou', '''<p>Milou a marché sur le clavier. <b>Sans ordinateur</b>, qu’affiche ce programme ? Attention au sens.</p>''',
                     'n = «n»\ntexte = ""\nwhile n > 0:\n    texte = texte + str(n % 2)\n    n = n // 2\nprint(texte)',
                     ['Faites un tableau à deux colonnes : n et n % 2. À chaque ligne, n est divisé par 2.', 'Le reste est ajouté à droite du texte. Recopiez donc les restes dans l’ordre où ils apparaissent.', 'Erreur classique : donner la bonne écriture binaire de «n». Ce programme a un défaut, il l’écrit à l’envers.'],
                     depart='n = «n»\ntexte = ""\nwhile n > 0:\n    texte = texte + str(n % 2)\n    n = n // 2\nprint(texte)', mode='tete', min=5, donnees=lambda r: dict(n=int(bits(r, 5), 2)),
                     erreurs=[('print(bin(«n»)[2:])', 'C’est la bonne écriture binaire de «n», mais ce programme l’affiche à l’envers, car il ajoute les restes à droite.')],
                     apres='Pour le corriger, une seule ligne à changer : `texte = str(n % 2) + texte`.'),
            question('q5', 'La fonction binaire', '''<p>Écrivez la fonction `binaire(n)` qui renvoie l’écriture binaire de n, sous forme de texte, <b>sans</b> utiliser `bin`. Affichez `binaire(«n»)`.</p>''',
                     BIN + '\nprint(binaire(«n»))',
                     ['C’est le programme de Milou, corrigé et placé dans une fonction.', 'Dans la boucle : `texte = str(n % 2) + texte`, puis `n = n // 2`.', 'Erreur classique : oublier `str`. Python refuse d’ajouter un nombre à un texte.'],
                     depart='def binaire(n):\n    texte = ""\n    # À compléter\n\n    return texte\n\nprint(binaire(6))     # doit afficher 110\nprint(binaire(«n»))', min=6, donnees=lambda r: dict(n=int(bits(r, r.randint(9, 11)), 2)),
                     erreurs=[('print(bin(«n»)[2:][::-1])', 'Les bits sont à l’envers : ajoutez chaque reste à gauche.'), ('print(bin(«n»)[3:])', 'Il manque le premier bit. La boucle doit continuer tant que `n > 0`.')],
                     apres='Gardez cette fonction : elle resservira dans les deux questions suivantes.'),
            question('q6', 'Toujours huit bits', '''<p>La mémoire range les nombres par <b>octets</b> : 8 bits, ni plus ni moins. Le nombre 5 s’y écrit `00000101`.</p><p>Écrivez la fonction `octet(n)`, qui utilise `binaire(n)` puis ajoute des `"0"` à gauche tant qu’il manque des bits. Affichez `octet(«a»)` et `octet(«b»)` avec un seul `print`.</p>''',
                     BIN + '\ndef octet(n):\n    texte = binaire(n)\n    while len(texte) < 8:\n        texte = "0" + texte\n    return texte\n\nprint(octet(«a»), octet(«b»))',
                     ['On ne sait pas combien de zéros il faut : encore un `while`.', 'La condition est `len(texte) < 8`. Dans la boucle, ajoutez `"0"` à gauche.', 'Erreur classique : ajouter les zéros à droite. Cela change la valeur, comme 5 et 500 en décimal.'],
                     depart=BIN + '\ndef octet(n):\n    texte = binaire(n)\n    # À compléter\n\n    return texte\n\nprint(octet(«a»), octet(«b»))', min=6, format='Deux octets, séparés par une espace',
                     donnees=lambda r: dict(a=r.randint(5, 31), b=r.randint(33, 126)),
                     erreurs=[('print(bin(«a»)[2:].ljust(8, "0"), bin(«b»)[2:].ljust(8, "0"))', 'Vous avez ajouté les zéros à droite : la valeur a changé.')],
                     apres='Un octet va de 0 à 255. C’est la raison pour laquelle on retrouve souvent 255 en informatique : couleurs, adresses IP…'),
        ]),
        dict(t='Décollage', blocs=[
            question('q7', 'La consommation', '''<p>Dans le calculateur, chaque bit à 1 allume une lampe. Voici les valeurs à afficher, l’une après l’autre :</p><p>`«l»`</p><p>Combien de lampes s’allument <b>en tout</b> ? Comptez les `"1"` dans l’écriture binaire de chaque nombre.</p>''',
                     BIN + '\nnb = 0\nfor n in «l»:\n    for c in binaire(n):\n        if c == "1":\n            nb = nb + 1\nprint(nb)',
                     ['Il faut parcourir la liste et, pour chaque nombre, parcourir les bits de son écriture.', 'Deux boucles imbriquées : `for n in valeurs:`, puis `for c in binaire(n):`. Le compteur est créé avant les deux.', 'Erreur classique : comparer `c == 1`. Ici c est un texte : `c == "1"`.'],
                     depart=BIN + '\nvaleurs = «l»\nnb = 0\n# À compléter\n\nprint(nb)', min=6, donnees=lambda r: dict(l=[r.randint(20, 250) for _ in range(9)]),
                     erreurs=[('print(sum(len(bin(n)) - 2 for n in «l»))', 'Vous avez compté tous les bits, même ceux à 0.'), ('print(sum(bin(n).count("0") - 1 for n in «l»))', 'Vous avez compté les 0.'), ('print(bin(«l»[-1]).count("1"))', 'Seul le dernier nombre a été compté : le compteur est remis à 0 dans la boucle.')],
                     apres='`texte.count("1")` donne le même résultat sans la boucle intérieure.'),
            question('q8', 'Les messages abîmés', '''<p>La Lune est loin, et des bits changent en route. Tournesol ajoute donc à la fin de chaque message un <b>bit de parité</b>, choisi pour que le nombre total de 1 soit toujours <b>pair</b>. Un message qui contient un nombre <b>impair</b> de 1 a été abîmé.</p>
<p>Affichez la <b>liste des indices</b> des messages abîmés (le premier message a l’indice 0).</p>''',
                     'messages = «l»\nabimes = []\nfor i in range(len(messages)):\n    nb = 0\n    for c in messages[i]:\n        if c == "1":\n            nb = nb + 1\n    if nb % 2 == 1:\n        abimes.append(i)\nprint(abimes)',
                     ['Pour chaque message : compter les 1, puis tester si ce nombre est impair.', 'Il faut l’indice : `for i in range(len(messages)):`. Remettez le compteur à 0 <b>au début de chaque tour</b>.', 'Erreur classique : créer le compteur avant la grande boucle. Il additionnerait les 1 de tous les messages.'],
                     depart='messages = «l»\nabimes = []\n# À compléter\n\nprint(abimes)', min=9, format='La liste affichée, avec ou sans les crochets', donnees=parite,
                     erreurs=[('print([i for i, m in enumerate(«l») if m.count("1") % 2 == 0])', 'Ce sont les messages corrects. On veut ceux qui ont un nombre impair de 1.'), ('print([i + 1 for i, m in enumerate(«l») if m.count("1") % 2 == 1])', 'Les bons messages, mais vous comptez à partir de 1. Le premier indice est 0.'), ('nb = 0\nl = []\nfor i, m in enumerate(«l»):\n    nb = nb + m.count("1")\n    if nb % 2 == 1:\n        l.append(i)\nprint(l)', 'Le compteur n’est pas remis à 0 pour chaque message.')],
                     apres='Un seul bit modifié est toujours détecté. Deux bits modifiés dans le même message passent inaperçus : les vrais réseaux utilisent des contrôles plus complets.'),
        ]),
        dict(t='On a marché dans la base 16', plus=True, blocs=[
            question('q9', '★ Toutes les bases', '''<p>La méthode des divisions marche dans toutes les bases. En hexadécimal (base 16), les chiffres sont `0123456789ABCDEF`. Le reste r correspond au caractère `"0123456789ABCDEF"[r]`.</p><p>Écrivez la fonction `en_base(n, b)`. Affichez `en_base(«n», 16)`, puis `en_base(«n», «b»)`.</p>''',
                     'def en_base(n, b):\n    texte = ""\n    while n > 0:\n        texte = "0123456789ABCDEF"[n % b] + texte\n        n = n // b\n    return texte\n\nprint(en_base(«n», 16), en_base(«n», «b»))',
                     ['Partez de la fonction `binaire`, et remplacez 2 par b.', 'Remplacez `str(n % b)` par `"0123456789ABCDEF"[n % b]`.', 'Erreur classique : garder `str(n % b)`. Un reste de 11 donnerait « 11 » au lieu de « B ».'],
                     depart='def en_base(n, b):\n    chiffres = "0123456789ABCDEF"\n    # À compléter\n    ...\n\nprint(en_base(«n», 16), en_base(«n», «b»))', min=6, format='Deux écritures, séparées par une espace',
                     donnees=lambda r: dict(n=int(''.join(r.choice('ABCDEF' if i % 2 else '123456789') for i in range(4)), 16), b=r.choice([3, 5, 7, 8])),
                     erreurs=[('def f(n, b):\n    t = ""\n    while n > 0:\n        t = str(n % b) + t\n        n = n // b\n    return t\nprint(f(«n», 16), f(«n», «b»))', 'En base 16, les restes de 10 à 15 s’écrivent avec une lettre, de A à F.')],
                     apres='Un chiffre hexadécimal vaut exactement 4 bits. C’est pourquoi les informaticiens préfèrent la base 16 pour écrire des octets.'),
            question('q10', '★ Le compteur déborde', '''<p>Un compteur de carburant tient sur <b>un octet</b> : après 255, il revient à 0. Il vaut «d» au départ, et on lui ajoute «p» à chaque seconde, pendant «n» secondes.</p><p>Affichez la valeur finale du compteur, puis le <b>nombre de débordements</b>.</p>''',
                     'c = «d»\nnb = 0\nfor i in range(«n»):\n    c = c + «p»\n    if c > 255:\n        c = c - 256\n        nb = nb + 1\nprint(c, nb)',
                     ['À chaque seconde : on ajoute, puis on teste si le compteur a dépassé 255.', 'En cas de débordement, retirez 256, et non 255 : la valeur 256 devient 0.', 'Erreur classique : remettre le compteur à 0. S’il atteint 260, il doit afficher 4.'],
                     min=6, format='Deux nombres, séparés par une espace', donnees=lambda r: dict(d=r.randint(10, 200), p=r.randint(17, 99), n=r.randint(30, 90)),
                     erreurs=[('c = «d»\nnb = 0\nfor i in range(«n»):\n    c += «p»\n    if c > 255:\n        c -= 255\n        nb += 1\nprint(c, nb)', 'Un octet a 256 valeurs, de 0 à 255. Il faut retirer 256.'), ('c = «d»\nnb = 0\nfor i in range(«n»):\n    c += «p»\n    if c > 255:\n        c = 0\n        nb += 1\nprint(c, nb)', 'Le compteur ne repart pas de 0 : il garde ce qui dépasse.')],
                     apres='C’est un <b>dépassement</b>. En 1996, un dépassement du même type a causé la perte de la fusée Ariane 5, 37 secondes après l’allumage de son moteur principal.'),
            question('q11', '★ Températures négatives', '''<p>Sur la Lune, il fait parfois −170 °C. Pour écrire des négatifs sur un octet, on utilise le <b>complément à 2</b> : si le premier bit est 1, on retire 256 à la valeur ordinaire. Ainsi, `11111111` vaut 255 − 256 = −1.</p><p>Écrivez la fonction `signe(octet)`, puis affichez la <b>plus basse</b> température de la liste et la <b>somme</b> de toutes.</p>''',
                     'mesures = «l»\n\ndef signe(octet):\n    v = int(octet, 2)\n    if octet[0] == "1":\n        v = v - 256\n    return v\n\nt = []\nfor m in mesures:\n    t.append(signe(m))\nprint(min(t), sum(t))',
                     ['Lisez l’octet avec `int(octet, 2)`, puis corrigez si le premier bit est à 1.', 'Le premier bit est `octet[0]`, à comparer à `"1"`. Rangez ensuite les valeurs dans une liste.', 'Erreur classique : retirer 128 ou 255. Le décalage est de 256.'],
                     depart='mesures = «l»\n\ndef signe(octet):\n    # À compléter\n    ...\n\nprint(signe("11111111"))     # doit afficher -1\n', min=8, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: dict(l=[f'{x % 256:08b}' for x in (lambda a: (r.shuffle(a), a)[1])([-r.randint(20, 127) for _ in range(4)] + [r.randint(5, 120) for _ in range(3)])]),
                     erreurs=[('t = [int(m, 2) for m in «l»]\nprint(min(t), sum(t))', 'Les négatifs n’ont pas été corrigés : si le premier bit est 1, retirez 256.'), ('t = [int(m, 2) - 255 * (m[0] == "1") for m in «l»]\nprint(min(t), sum(t))', 'Il faut retirer 256, et non 255.')],
                     apres='Sur un octet, on va ainsi de −128 à 127. L’avantage : l’addition fonctionne sans rien changer aux circuits.'),
            question('q12', '★ Le code Gray', '''<p>L’antenne tourne grâce à un capteur en <b>code Gray</b> : d’un cran au suivant, un seul bit change. Pour passer du binaire au Gray : le premier bit est recopié, puis chaque bit vaut `"1"` s’il est <b>différent</b> de son voisin de gauche <b>en binaire</b>, et `"0"` sinon.</p><p>Écrivez la fonction `gray(bits)` et affichez `gray("«!b»")`.</p>''',
                     'def gray(bits):\n    texte = bits[0]\n    for i in range(1, len(bits)):\n        if bits[i] != bits[i - 1]:\n            texte = texte + "1"\n        else:\n            texte = texte + "0"\n    return texte\n\nprint(gray("«!b»"))',
                     ['Il faut comparer deux caractères voisins : on parcourt avec les indices.', 'Partez de `texte = bits[0]`, puis faites `for i in range(1, len(bits)):`.', 'Erreur classique : comparer avec le résultat déjà construit, `texte[i - 1]`. On compare bien avec le binaire de départ.'],
                     depart='def gray(bits):\n    texte = bits[0]\n    # À compléter\n\n    return texte\n\nprint(gray("0111"))     # doit afficher 0100\nprint(gray("«!b»"))', min=8, donnees=lambda r: dict(b=bits(r, 12)),
                     erreurs=[('b = "«!b»"\nt = b[0]\nfor i in range(1, len(b)):\n    t += "1" if b[i] != t[i - 1] else "0"\nprint(t)', 'Vous comparez avec le code Gray déjà construit. Comparez avec le bit voisin du nombre <b>binaire</b>.')],
                     apres='Avec l’opérateur XOR, une ligne suffit : `n ^ (n // 2)`. Vous pouvez vérifier vos résultats dans l’atelier « Code Gray » de la page sur les nombres.'),
        ]),
    ],
    cours=[
        cours('binaire', 'Bits, octets et poids', '''<table><thead><tr><th>Poids</th><th>128</th><th>64</th><th>32</th><th>16</th><th>8</th><th>4</th><th>2</th><th>1</th></tr></thead><tbody><tr><td>Bits</td><td>0</td><td>1</td><td>0</td><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td></tr></tbody></table><p>01001101 vaut 64 + 8 + 4 + 1 = 77.</p><div class="retain"><b>À retenir.</b> Avec n bits, on écrit 2<sup>n</sup> valeurs, de 0 à 2<sup>n</sup> − 1. Un octet : 8 bits, 256 valeurs, de 0 à 255.</div>'''),
        cours('vers', 'Du décimal au binaire', '''<table><thead><tr><th>n</th><th>`n // 2`</th><th>`n % 2`</th></tr></thead><tbody><tr><td>13</td><td>6</td><td>1</td></tr><tr><td>6</td><td>3</td><td>0</td></tr><tr><td>3</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr></tbody></table><p>On lit les restes de bas en haut : 1101.</p><pre>def binaire(n):
    texte = ""
    while n > 0:
        texte = str(n % 2) + texte
        n = n // 2
    return texte</pre><p>Cas particulier : cette fonction renvoie un texte vide pour 0.</p>'''),
        cours('python', 'Les outils de Python', '''<table><thead><tr><th>Écriture</th><th>Résultat</th></tr></thead><tbody><tr><td>`int("1101", 2)`</td><td>13</td></tr><tr><td>`bin(13)`</td><td>"0b1101"</td></tr><tr><td>`0b1101`</td><td>13</td></tr><tr><td>`2 ** 8`</td><td>256</td></tr></tbody></table><div class="retain"><b>À retenir.</b> `"1101"` est un texte, `1101` est le nombre mille cent un. Seul `int("1101", 2)` comprend qu’il s’agit de binaire.</div>'''),
        cours('erreurs', 'Détecter une erreur', '''<p>Le <b>bit de parité</b> rend pair le nombre total de 1. À l’arrivée, un nombre impair signale une erreur. On ne sait pas quel bit est faux : il faut redemander le message.</p><p>Le même principe protège un numéro de carte bancaire ou un code-barres : le dernier chiffre sert de contrôle.</p>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Hexadécimal</b> : 16 chiffres, de 0 à F. Un chiffre vaut 4 bits. `int("FF", 16)` donne 255.</li><li><b>Dépassement</b> : sur un octet, 255 + 1 donne 0.</li><li><b>Complément à 2</b> : si le premier bit vaut 1, on retire 256.</li><li><b>Code Gray</b> : un seul bit change entre deux nombres consécutifs.</li></ul>'''),
    ],
    quiz=[
        quiz('Que vaut le nombre binaire 1010 ?', ['5', '10', '12', '1010'], 1, '8 + 2 = 10.'),
        quiz('Combien de valeurs peut-on écrire avec 5 bits ?', ['5', '10', '31', '32'], 3, '2<sup>5</sup> = 32 valeurs, de 0 à 31.'),
        quiz('Quel est le plus grand nombre sur un octet ?', ['8', '128', '255', '256'], 2, '2<sup>8</sup> − 1 = 255.'),
        quiz('Que donne `int("100", 2)` ?', ['100', '4', '200', 'Une erreur'], 1, '100 en binaire vaut 4.'),
        quiz('Un nombre binaire se termine par 1. Que peut-on dire ?', ['Il est impair', 'Il est pair', 'Il est négatif', 'Il est plus grand que 128'], 0, 'Le bit de poids 1 est le seul qui rende un nombre impair.'),
        quiz('Pour ajouter c à gauche de `texte`, on écrit…', ['`texte = texte + c`', '`texte = c + texte`', '`texte + c`', '`c = texte`'], 1, 'L’ordre compte quand on assemble des textes.'),
        quiz('On ajoute un 0 à droite d’un nombre binaire. Sa valeur…', ['ne change pas', 'est multipliée par 2', 'est multipliée par 10', 'est divisée par 2'], 1, 'Chaque bit passe au poids suivant, deux fois plus grand.'),
        quiz('Le message 1011000 contient-il une erreur, si le nombre de 1 doit être pair ?', ['Oui', 'Non', 'On ne peut pas savoir', 'Oui, au premier bit'], 0, 'Il contient trois 1, un nombre impair : un bit au moins a changé.'),
        quiz('★ Sur un octet, en complément à 2, que vaut 11111110 ?', ['254', '−2', '−126', '−1'], 1, '254 − 256 = −2.'),
    ])
