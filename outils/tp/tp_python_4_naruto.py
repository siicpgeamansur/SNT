from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Un village au coucher du soleil, des toits courbes et un shuriken">' + ciel('#f7a35c', '#ffe3b3') + '''
<circle cx="480" cy="92" r="48" fill="#fff0c4"/><path d="M0 120l90-54 80 30 110-66 130 80 90-30 100 34 120-76 110 60 130-34v106H0z" fill="#b8633d" opacity=".55"/>
<path d="M0 140q240-20 480 0t480 0v30H0z" fill="#5d7a3a"/>
<g><path d="M120 150V98h100v52z" fill="#f1dfc2"/><path d="M96 102q40-4 74-36 34 32 74 36-12 8-22 4H118q-10 4-22-4z" fill="#b3342b"/><path d="M158 150v-30h24v30z" fill="#5b3420"/><path d="M700 150V86h130v64z" fill="#f1dfc2"/><path d="M670 92q52-4 95-46 43 42 95 46-14 10-28 4H698q-14 6-28-4z" fill="#b3342b"/><path d="M724 52q22-4 41-22 19 18 41 22-8 6-16 3h-50q-8 3-16-3z" fill="#8d241d"/><path d="M750 150v-34h30v34z" fill="#5b3420"/><circle cx="720" cy="112" r="8" fill="#6b4a2f"/><circle cx="810" cy="112" r="8" fill="#6b4a2f"/></g>
<g transform="translate(390 62) rotate(18)"><path d="M0-34l9 25 25 9-25 9-9 25-9-25-25-9 25-9z" fill="#3d4754"/><circle r="6" fill="#ffd9a0"/></g>
<g stroke="#3d4754" stroke-width="2" opacity=".5"><path d="M300 52h46M288 66h54M304 80h40"/></g>
<g><path d="M560 138h70v-34h-70z" fill="#fbf3dc"/><rect x="552" y="98" width="86" height="9" rx="4" fill="#7c4a26"/><rect x="552" y="134" width="86" height="9" rx="4" fill="#7c4a26"/><path d="M572 115h46M572 123h34" stroke="#3d4754" stroke-width="3" stroke-linecap="round"/></g></svg>'''

TP = dict(
    numero=4, titre='L’examen des ninjas', univers='Naruto', court='TP4',
    desc='TP de Python en ligne pour la seconde, dans l’univers de Naruto : définir et utiliser des fonctions, paramètres et return, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Pour devenir genin, il faut maîtriser des <b>techniques</b>. On les apprend une fois, on leur donne un nom, puis on les utilise autant qu’on veut, dans n’importe quel combat. En Python, une technique s’appelle une <b>fonction</b>. Vous en avez déjà utilisé : `print`, `len`, `int`. Aujourd’hui, vous créez les vôtres.</p>',
    notions=['Définir une fonction avec `def`', 'Lui transmettre des valeurs : les <b>paramètres</b>', 'Récupérer un résultat avec `return`', 'Ne pas confondre `return` et `print`', 'Faire appel à une fonction dans une autre'],
    acquis=['variables', '`if`, `elif`, `else`', 'boucles `for` et `while`'],
    parties=[
        dict(t='Apprendre une technique', blocs=[
            lecon('Définir, puis appeler', '<p>`def` définit une fonction : on lui donne un <b>nom</b> et des <b>paramètres</b>. Le bloc décalé est exécuté seulement quand on <b>appelle</b> la fonction. `return` renvoie le résultat à l’endroit de l’appel.</p>',
                  'def puissance(chakra):\n    return 3 * chakra + 1\n\nprint(puissance(10))\nx = puissance(2) + puissance(4)\nprint(x)', '31\n20'),
            question('q1', 'Suivre le parchemin', '''<p><b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''',
                     'def technique(chakra):\n    return «a» * chakra + «b»\n\nx = technique(«c»)\nprint(technique(«d») + x)',
                     ['La fonction est appelée deux fois, avec des valeurs différentes.', 'Calculez `technique(«c»)` : remplacez chakra par «c» dans «a» × chakra + «b». Puis faites de même avec «d».', 'Erreur classique : n’ajouter «b» qu’une seule fois. Chaque appel fait le calcul en entier.'],
                     depart='def technique(chakra):\n    return «a» * chakra + «b»\n\nx = technique(«c»)\nprint(technique(«d») + x)', mode='tete', min=4,
                     donnees=lambda r: dict(a=r.randint(2, 5), b=r.randint(3, 9), c=r.randint(2, 6), d=r.randint(7, 12)),
                     erreurs=[('print(«a» * («c» + «d») + «b»)', 'Vous n’avez compté «b» qu’une fois, alors que la fonction est appelée deux fois.'), ('print(«a» * «d» + «b»)', 'Vous avez oublié d’ajouter x, le résultat du premier appel.')],
                     apres='Une fonction, c’est comme en mathématiques : f(x) = ax + b, puis on calcule f(2), f(7)…'),
            question('q2', 'Le multiclonage', '''<p>Créer un clone coûte «c» points de chakra, et la technique coûte en plus «f» points, une seule fois.</p><p>Écrivez la fonction `cout(nb_clones)` qui <b>renvoie</b> le chakra nécessaire. Affichez ensuite `cout(«n»)`.</p>''',
                     'def cout(nb_clones):\n    return «c» * nb_clones + «f»\n\nprint(cout(«n»))',
                     ['La première ligne est `def cout(nb_clones):`. La suivante est décalée de 4 espaces.', 'Après `return`, écrivez le calcul avec le paramètre `nb_clones`, et non avec «n».', 'Erreur classique : définir la fonction et oublier de l’appeler. Dans ce cas, rien ne s’affiche.'],
                     depart='def cout(nb_clones):\n    return ...\n\nprint(cout(«n»))', min=4,
                     donnees=lambda r: dict(c=r.randint(6, 19), f=r.randint(21, 60), n=r.randint(12, 80)),
                     erreurs=[('print((«c» + «f») * «n»)', 'Le coût fixe de «f» points ne se paie qu’une fois, et non pour chaque clone.'), ('print(«c» * «n»)', 'Vous avez oublié le coût fixe de «f» points.')],
                     apres='Le nom du paramètre est libre. Il ne prend une valeur qu’au moment de l’appel.'),
            question('q3', 'Plusieurs paramètres', '''<p>Les dégâts d’un coup valent `force * vitesse // 10`, moins la protection de l’adversaire.</p><p>Écrivez la fonction `degats(force, vitesse, protection)`. Affichez <b>la somme</b> des dégâts de deux coups : `degats(«a», «b», «c»)` et `degats(«d», «e», «g»)`.</p>''',
                     'def degats(force, vitesse, protection):\n    return force * vitesse // 10 - protection\n\nprint(degats(«a», «b», «c») + degats(«d», «e», «g»))',
                     ['Les paramètres sont séparés par des virgules, dans la définition comme dans l’appel.', 'Les valeurs sont transmises dans l’ordre : la première va dans `force`, la deuxième dans `vitesse`, la troisième dans `protection`.', 'Erreur classique : afficher les deux résultats séparément. On demande leur somme, dans un seul `print`.'],
                     depart='def degats(... , ... , ...):\n    return ...\n\nprint(...)',
                     donnees=lambda r: dict(a=r.randint(31, 59), b=r.randint(21, 49), c=r.randint(4, 19), d=r.randint(31, 59), e=r.randint(21, 49), g=r.randint(4, 19)),
                     erreurs=[('print(«d» * «e» // 10 - «g»)', 'C’est seulement le second coup. Ajoutez les deux résultats.'), ('print(«a» * «b» / 10 - «c» + «d» * «e» / 10 - «g»)', 'Vous avez utilisé `/` au lieu de `//`.')],
                     apres='Comme un appel renvoie une valeur, on peut l’utiliser dans un calcul.', bug=True),
            lecon('return ou print ?', '<p>`print` <b>montre</b> une valeur à l’écran, et c’est tout. `return` <b>donne</b> la valeur au programme, qui peut s’en servir. Une fonction sans `return` renvoie `None`, c’est-à-dire rien.</p><p>`return` arrête aussi la fonction : ce qui suit n’est pas exécuté.</p>',
                  'def f(x):\n    print(x * 2)\n\ny = f(5)\nprint(y)', '10\nNone'),
            question('q4', 'La technique qui ne rend rien', '''<p>Ce programme affiche un nombre, puis une erreur : `unsupported operand type(s) for +: NoneType and int`. Autrement dit, Python refuse d’ajouter « rien » à un nombre.</p><p>Corrigez la <b>fonction</b>, sans toucher au reste. <b>Quel est le résultat ?</b></p>''',
                     'def soin(points):\n    resultat = points * «k»\n    return resultat\n\nvie = soin(«p») + «v»\nprint(vie)',
                     ['Que renvoie la fonction `soin` ? Cherchez le mot `return`.', 'Remplacez `print(resultat)` par `return resultat`.', 'Erreur classique : garder les deux, ou recopier le nombre à la main. Une fonction doit renvoyer son résultat.'],
                     depart='def soin(points):\n    resultat = points * «k»\n    print(resultat)\n\nvie = soin(«p») + «v»\nprint(vie)', bug=True, min=4,
                     donnees=lambda r: dict(k=r.randint(3, 9), p=r.randint(12, 39), v=r.randint(15, 90)),
                     erreurs=[('print(«p» * «k»)', 'C’est ce que la fonction affichait avant l’erreur. On veut la valeur de `vie`.')],
                     apres='Règle simple : une fonction calcule et renvoie, le programme principal affiche.'),
        ]),
        dict(t='Techniques avancées', blocs=[
            question('q5', 'Le rang du ninja', '''<p>Écrivez la fonction `rang(points)` qui renvoie un texte :</p><ul><li>`"jonin"` à partir de 80 points ;</li><li>`"chunin"` à partir de 50 points ;</li><li>`"genin"` à partir de 20 points ;</li><li>`"élève"` sinon.</li></ul><p>Une fonction se teste facilement sur plusieurs valeurs : affichez `rang(«a»)`, `rang(«b»)`, `rang(«c»)` et `rang(«d»)` avec un seul `print`.</p>''',
                     'def rang(points):\n    if points >= 80:\n        return "jonin"\n    elif points >= 50:\n        return "chunin"\n    elif points >= 20:\n        return "genin"\n    else:\n        return "élève"\n\nprint(rang(«a»), rang(«b»), rang(«c»), rang(«d»))',
                     ['C’est le programme d’évolution du TP 2, placé dans une fonction.', 'Le `if` est décalé de 4 espaces, et les `return` de 8 espaces.', 'Erreur classique : commencer par la condition la moins exigeante, `points >= 20`. Tout le monde serait genin.'],
                     depart='def rang(points):\n    if points >= 80:\n        return "jonin"\n    # À compléter\n\nprint(rang(«a»), rang(«b»), rang(«c»), rang(«d»))', min=6, format='Les quatre rangs, dans l’ordre, séparés par des espaces',
                     donnees=lambda r: (lambda l: (r.shuffle(l), dict(zip('abcd', l)))[1])([r.choice([80, r.randint(81, 99)]), r.choice([50, r.randint(51, 79)]), r.choice([20, r.randint(21, 49)]), r.randint(1, 19)]),
                     erreurs=[('f=lambda p: "genin" if p>=20 else "élève"\nprint(f(«a»), f(«b»), f(«c»), f(«d»))', 'Personne ne dépasse le rang de genin : la condition `points >= 20` est testée trop tôt.'), ('f=lambda p: "jonin" if p>=80 else None\nprint(f(«a»), f(«b»), f(«c»), f(«d»))', '`None` apparaît quand la fonction se termine sans `return`. Complétez les autres cas.')],
                     apres='Un seul programme, quatre tests en une ligne : voilà pourquoi on écrit des fonctions.'),
            question('q6', 'L’entraînement quotidien', '''<p>Le premier jour, Rock Lee fait «p» pompes. Chaque jour suivant, il en fait «s» de plus que la veille.</p><p>Écrivez la fonction `total(jours)` qui renvoie le nombre de pompes faites <b>en tout</b>. Affichez `total(«j»)`.</p><p>Vérification : pour 2 jours, la réponse est «deux».</p>''',
                     'def total(jours):\n    somme = 0\n    pompes = «p»\n    for jour in range(jours):\n        somme = somme + pompes\n        pompes = pompes + «s»\n    return somme\n\nprint(total(«j»))',
                     ['Il faut un accumulateur, comme au TP 3, mais à l’intérieur d’une fonction.', 'À chaque tour : ajoutez les pompes du jour au total, puis augmentez les pompes du lendemain.', 'Erreur classique : décaler `return` dans la boucle. La fonction s’arrêterait dès le premier tour.'],
                     depart='def total(jours):\n    somme = 0\n    pompes = «p»\n    # À compléter\n\n    return somme\n\nprint(total(2))     # pour vérifier\nprint(total(«j»))', min=8,
                     donnees=lambda r: (lambda p, s: dict(p=p, s=s, j=r.randint(12, 60), deux=2 * p + s))(r.randint(20, 60), r.randint(3, 15)),
                     erreurs=[('print(«p»)', '`return` est sans doute dans la boucle : la fonction s’arrête dès le premier tour. Reculez-le au niveau du `for`.'), ('print(«p» + «s» * («j» - 1))', 'C’est le nombre de pompes du dernier jour. Il faut additionner tous les jours.'), ('print(sum(«p» + «s» * k for k in range(1, «j» + 1)))', 'Vous avez augmenté les pompes avant de les ajouter : le premier jour doit compter «p» pompes.')],
                     apres='La place de `return` compte : dans la boucle ou après la boucle, ce n’est pas du tout le même programme.'),
            lecon('Ce qui se passe dans la fonction y reste', '<p>Une variable créée dans une fonction est <b>locale</b> : elle n’existe que pendant l’appel. Une variable de même nom, à l’extérieur, n’est pas modifiée.</p>',
                  'def entrainer(niveau):\n    niveau = niveau + 10\n    return niveau\n\nniveau = 5\nprint(entrainer(niveau))\nprint(niveau)', '15\n5'),
            question('q7', 'Le clone et l’original', '''<p><b>Sans ordinateur</b>, quels sont les deux nombres affichés par la dernière ligne ?</p>''',
                     'def frapper(vie):\n    vie = vie - «d»\n    return vie\n\nvie = «v»\nfrapper(vie)\nreste = frapper(vie)\nprint(vie, reste)',
                     ['La variable `vie` de la fonction et celle du programme sont deux variables différentes.', 'À la ligne `frapper(vie)`, le résultat est calculé, mais il n’est rangé nulle part.', 'Erreur classique : croire que `vie` a diminué. Il aurait fallu écrire `vie = frapper(vie)`.'],
                     depart='def frapper(vie):\n    vie = vie - «d»\n    return vie\n\nvie = «v»\nfrapper(vie)\nreste = frapper(vie)\nprint(vie, reste)', mode='tete', min=4, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: dict(v=r.randint(60, 120), d=r.randint(7, 25)),
                     erreurs=[('print(«v» - 2 * «d», «v» - 2 * «d»)', 'La fonction ne modifie pas la variable `vie` du programme. Son résultat est perdu s’il n’est pas rangé.'), ('print(«v» - «d», «v» - 2 * «d»)', 'Le premier appel `frapper(vie)` ne range son résultat nulle part : `vie` n’a pas changé.'), ('print(«v», «v» - 2 * «d»)', '`vie` est juste. Mais comme elle n’a pas changé, le second appel repart aussi de «v».')],
                     apres='Pour garder un résultat, il faut le ranger : `vie = frapper(vie)`.'),
        ]),
        dict(t='L’examen final', intro='Plusieurs fonctions vont travailler ensemble. Écrivez-les et testez-les <b>une par une</b>.', blocs=[
            question('q8', 'Le bon élève de Kakashi', '''<p>La fonction `peut_lancer(chakra, cout)` renvoie `True` si le chakra est suffisant, et `False` sinon. Une seule ligne suffit : `return chakra >= cout`.</p>
<p>Un ninja a «c» points de chakra. La technique numéro n coûte `n * n + «k»` points. <b>Combien de techniques</b>, parmi les numéros 1 à 50, peut-il lancer ? (On les teste une par une, sans dépenser de chakra.)</p>''',
                     'def peut_lancer(chakra, cout):\n    return chakra >= cout\n\nnb = 0\nfor n in range(1, 51):\n    if peut_lancer(«c», n * n + «k»):\n        nb = nb + 1\nprint(nb)',
                     ['Il faut la fonction, puis une boucle avec un compteur dans le programme principal.', 'Dans la boucle : `if peut_lancer(«c», n * n + «k»):`, puis on ajoute 1 au compteur.', 'Erreur classique : mettre la boucle dans la fonction. Ici, la fonction ne répond que pour une technique à la fois.'],
                     depart='def peut_lancer(chakra, cout):\n    return ...\n\nnb = 0\nfor n in range(1, 51):\n    # À compléter\n    ...\nprint(nb)', min=7,
                     donnees=lambda r: dict(c=r.randint(150, 1900), k=r.randint(10, 60)),
                     erreurs=[('print(50 - sum(1 for n in range(1, 51) if «c» >= n * n + «k»))', 'Vous avez compté les techniques impossibles.'), ('print(sum(n for n in range(1, 51) if «c» >= n * n + «k»))', 'Vous avez additionné les numéros au lieu de compter.')],
                     apres='Inutile d’écrire `if chakra >= cout: return True`, puis `else: return False` : la comparaison vaut déjà `True` ou `False`.'),
            question('q9', 'Le combat final', '''<p>Naruto a «va» points de vie, une attaque de «aa» et une défense de «da». Son adversaire a «vb» points de vie, une attaque de «ab» et une défense de «db».</p>
<ol><li>Écrivez `degats(attaque, defense)`, qui renvoie `attaque - defense` si c’est au moins 1, et 1 sinon.</li><li>Écrivez `tours(vie, attaque, defense)`, qui renvoie le nombre de coups nécessaires pour amener une vie à 0 ou moins. Elle utilise la fonction `degats` et un `while`.</li></ol>
<p>Affichez le nombre de coups dont Naruto a besoin pour gagner, puis le nombre de coups dont son adversaire a besoin.</p>''',
                     'def degats(attaque, defense):\n    if attaque - defense >= 1:\n        return attaque - defense\n    else:\n        return 1\n\ndef tours(vie, attaque, defense):\n    nb = 0\n    while vie > 0:\n        vie = vie - degats(attaque, defense)\n        nb = nb + 1\n    return nb\n\nprint(tours(«vb», «aa», «db»), tours(«va», «ab», «da»))',
                     ['Testez d’abord `degats` toute seule : `degats(30, 10)` vaut 20, `degats(5, 10)` vaut 1.', 'Dans `tours` : tant que la vie est positive, on retire `degats(attaque, defense)` et on ajoute 1 au compteur.', 'Erreur classique : mélanger les combattants. Quand Naruto attaque, on utilise <b>son</b> attaque, mais la vie et la défense de l’<b>adversaire</b>.'],
                     depart='def degats(attaque, defense):\n    # À compléter\n    return ...\n\ndef tours(vie, attaque, defense):\n    nb = 0\n    # À compléter\n    return nb\n\nprint(tours(«vb», «aa», «db»), tours(«va», «ab», «da»))', min=10, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: (lambda da, ab: dict(va=r.randint(90, 200), aa=r.randint(40, 60), da=da, vb=r.randint(200, 480), ab=ab, db=r.randint(15, 32)))(r.randint(12, 28), r.randint(18, 50)),
                     erreurs=[('d=lambda a,b: max(1,a-b)\nt=lambda v,a,b: -(-v//d(a,b))\nprint(t(«va», «ab», «da»), t(«vb», «aa», «db»))', 'Les deux nombres sont justes, mais dans le mauvais ordre : Naruto d’abord.'), ('d=lambda a,b: max(1,a-b)\nt=lambda v,a,b: v//d(a,b)\nprint(t(«vb», «aa», «db»), t(«va», «ab», «da»))', 'Il manque le dernier coup : tant qu’il reste un seul point de vie, le combat continue.')],
                     apres='`tours` utilise `degats` sans savoir comment elle est écrite. Découper un gros problème en petites fonctions, c’est le cœur du métier de programmeur.'),
        ]),
        dict(t='Les techniques interdites', plus=True, blocs=[
            lecon('Une fonction qui s’appelle elle-même', '<p>Une fonction <b>récursive</b> s’appelle elle-même, sur un problème plus petit. Il lui faut un <b>cas de base</b>, qui arrête tout.</p>',
                  'def somme(n):\n    if n == 0:\n        return 0          # cas de base\n    return n + somme(n - 1)\n\nprint(somme(4))           # 4 + 3 + 2 + 1 + 0', '10'),
            question('q10', '★ Les clones de clones', '''<p>Chaque ninja présent crée «k» clones à chaque seconde, et les clones en créent aussi. Au départ, il y a 1 ninja. Après chaque seconde, «d» clones disparaissent.</p><p>`nombre(0)` vaut 1, et `nombre(n)` vaut `nombre(n - 1) * («k» + 1) - «d»`. Écrivez cette fonction de façon <b>récursive</b>, puis affichez `nombre(«n»)`.</p>''',
                     'def nombre(n):\n    if n == 0:\n        return 1\n    return nombre(n - 1) * («k» + 1) - «d»\n\nprint(nombre(«n»))',
                     ['L’énoncé donne déjà le cas de base et la formule.', 'Le cas de base : `if n == 0: return 1`. Ensuite, `return nombre(n - 1) * ...`.', 'Erreur classique : oublier le cas de base. Python s’arrête alors avec une `RecursionError`.'],
                     depart='def nombre(n):\n    # À compléter : le cas de base, puis le cas général\n    ...\n\nprint(nombre(«n»))', min=7,
                     donnees=lambda r: (lambda k: dict(k=k, d=r.randint(1, k - 1), n=r.randint(5, 9)))(r.randint(2, 5)),
                     erreurs=[('def f(n): return 1 if n == 0 else f(n - 1) * «k» - «d»\nprint(f(«n»))', 'Les ninjas déjà présents restent : on multiplie par «k» + 1, et non par «k».')],
                     apres='Toute fonction récursive peut aussi s’écrire avec une boucle. On choisit la version la plus claire.'),
            question('q11', '★ Combien d’appels ?', '''<p>La suite de Fibonacci s’écrit facilement de façon récursive, mais attention au temps de calcul. Cette fonction <b>compte les appels</b> : un pour elle-même, plus ceux qu’elle provoque.</p>
<p>`appels(0)` et `appels(1)` valent 1. Sinon, `appels(n)` vaut `1 + appels(n - 1) + appels(n - 2)`. Écrivez-la et affichez `appels(«n»)`.</p>''',
                     'def appels(n):\n    if n <= 1:\n        return 1\n    return 1 + appels(n - 1) + appels(n - 2)\n\nprint(appels(«n»))',
                     ['Il y a deux cas de base : 0 et 1. Une seule condition suffit pour les deux.', '`if n <= 1: return 1`, puis recopiez la formule après `return`.', 'Erreur classique : oublier le « 1 + », qui compte l’appel en cours.'],
                     depart='def appels(n):\n    # À compléter\n    ...\n\nprint(appels(«n»))', min=6,
                     donnees=lambda r: dict(n=r.randint(10, 23)),
                     erreurs=[('def f(n): return 1 if n <= 1 else f(n-1) + f(n-2)\nprint(f(«n»))', 'Vous avez oublié de compter l’appel en cours : ajoutez 1.')],
                     apres='Pour n = 40, il faudrait plus de 300 millions d’appels, alors qu’une boucle n’en demande que 40 tours. La complexité est <b>exponentielle</b>.'),
            question('q12', '★ Une fonction en paramètre', '''<p>En Python, une fonction est une valeur comme une autre : on peut la transmettre à une autre fonction. `lambda x: 2 * x` crée une petite fonction sans nom.</p>
<p>Écrivez `repeter(f, x, n)`, qui applique n fois la fonction f à partir de x : f(f(f(…x…))). Affichez `repeter(lambda x: «a» * x - «b», «x», «n»)`.</p>''',
                     'def repeter(f, x, n):\n    for i in range(n):\n        x = f(x)\n    return x\n\nprint(repeter(lambda x: «a» * x - «b», «x», «n»))',
                     ['À l’intérieur de `repeter`, on appelle la fonction reçue avec `f(x)`.', 'Une boucle de n tours, et à chaque tour `x = f(x)`.', 'Erreur classique : écrire `f(x)` sans ranger le résultat dans x.'],
                     depart='def repeter(f, x, n):\n    # À compléter\n    return x\n\nprint(repeter(lambda x: «a» * x - «b», «x», «n»))', min=7,
                     donnees=lambda r: dict(a=r.randint(2, 4), b=r.randint(1, 6), x=r.randint(7, 12), n=r.randint(4, 7)),
                     erreurs=[('print(«a» * «x» - «b»)', 'La fonction n’a été appliquée qu’une fois. `return` est peut-être dans la boucle.'), ('print(«x»)', 'x n’a pas changé : il faut ranger le résultat, avec `x = f(x)`.')],
                     apres='Les fonctions de tri, les boutons d’une page web et les filtres d’images reçoivent tous des fonctions en paramètre.'),
            question('q13', '★ La puissance du Rasengan', '''<p>Pour calculer x<sup>n</sup>, on peut faire n multiplications. Il y a bien plus rapide :</p><ul><li>si n = 0, le résultat est 1 ;</li><li>si n est pair, x<sup>n</sup> = y × y, avec y = x<sup>n/2</sup> ;</li><li>si n est impair, x<sup>n</sup> = x × x<sup>n−1</sup>.</li></ul>
<p>Écrivez la fonction récursive `multiplications(n)` qui renvoie le <b>nombre de multiplications</b> faites par cette méthode : 0 si n = 0, sinon 1 de plus que pour le cas plus petit. Affichez `multiplications(«n»)`.</p>''',
                     'def multiplications(n):\n    if n == 0:\n        return 0\n    if n % 2 == 0:\n        return 1 + multiplications(n // 2)\n    return 1 + multiplications(n - 1)\n\nprint(multiplications(«n»))',
                     ['Il y a trois cas, donc trois `return`.', 'Si n est pair : `return 1 + multiplications(n // 2)`. Sinon, on passe à n − 1.', 'Erreur classique : utiliser `/`. Le nombre n deviendrait un `float`.'],
                     depart='def multiplications(n):\n    # À compléter\n    ...\n\nprint(multiplications(«n»))', min=8,
                     donnees=lambda r: dict(n=r.choice([r.randint(500, 1000), r.randint(10**6, 10**7), r.randint(10**9, 10**10), r.randint(10**4, 10**5)])),
                     erreurs=[('print(«n».bit_length())', 'Un cas est mal compté. Vérifiez à la main que `multiplications(3)` vaut 3 : on passe par 3, 2, 1, puis 0.')],
                     apres='Pour n = 1 000 000 000, il faut moins de 60 multiplications au lieu d’un milliard. C’est l’<b>exponentiation rapide</b>, utilisée en cryptographie. Sa complexité est <b>logarithmique</b>.'),
        ]),
    ],
    cours=[
        cours('def', 'Définir et appeler', '''<pre>def cout(nb_clones):          # définition
    return 15 * nb_clones + 20

print(cout(4))                # appel : affiche 80</pre><ul><li>La <b>définition</b> n’exécute rien : elle apprend la technique.</li><li>L’<b>appel</b> exécute la fonction, avec des valeurs.</li><li>Il faut définir une fonction avant de l’appeler.</li></ul><div class="retain"><b>À retenir.</b> Le paramètre (`nb_clones`) est un nom. L’argument (`4`) est la valeur transmise.</div>'''),
        cours('return', 'return n’est pas print', '''<table><thead><tr><th></th><th>`return`</th><th>`print`</th></tr></thead><tbody><tr><td>Rôle</td><td>donne une valeur au programme</td><td>montre une valeur à l’écran</td></tr><tr><td>Utilisable dans un calcul</td><td>oui</td><td>non</td></tr><tr><td>Effet</td><td>termine la fonction</td><td>la fonction continue</td></tr></tbody></table><div class="retain"><b>À retenir.</b> Une fonction sans `return` renvoie `None`.</div>'''),
        cours('local', 'Variables locales', '''<p>Une variable créée dans une fonction disparaît à la fin de l’appel. Pour garder un résultat, on le range : `vie = frapper(vie)`.</p><p>Une fonction bien écrite reçoit ce dont elle a besoin par ses paramètres, et rend son résultat par `return`.</p>'''),
        cours('pourquoi', 'Pourquoi des fonctions ?', '''<ul><li>Ne pas recopier le même code plusieurs fois.</li><li>Donner un nom clair à une étape.</li><li>Tester chaque morceau séparément.</li><li>Découper un gros problème en petits problèmes.</li></ul><p>On peut décrire une fonction par un texte, appelé <b>docstring</b>, et la vérifier avec `assert` :</p><pre>def double(x):
    """Renvoie le double de x."""
    return 2 * x

assert double(4) == 8      # ne dit rien si tout va bien</pre>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Récursivité</b> : un cas de base, et un appel sur un problème plus petit.</li><li><b>Fonction en paramètre</b> : `repeter(f, x, n)`. `lambda x: 2 * x` crée une fonction sans nom.</li><li><b>Complexité</b> : exponentielle (Fibonacci récursif), linéaire (une boucle), logarithmique (exponentiation rapide).</li></ul>'''),
    ],
    quiz=[
        quiz('Que se passe-t-il si on définit une fonction sans jamais l’appeler ?', ['Elle s’exécute une fois', 'Rien ne s’affiche', 'Python signale une erreur', 'Elle s’exécute à la fin'], 1, 'Une définition n’exécute rien. Il faut un appel.'),
        quiz('Avec `def f(x): return x + 3`, que vaut `f(2) * f(1)` ?', ['9', '20', '6', '12'], 1, 'f(2) = 5 et f(1) = 4, donc 5 × 4 = 20.'),
        quiz('Une fonction contient `print(x)` mais aucun `return`. Que vaut `y` après `y = f(5)` ?', ['5', '0', '`None`', 'Une erreur'], 2, 'Sans `return`, la fonction renvoie `None`.'),
        quiz('Que fait `return` placé dans une boucle ?', ['Il passe au tour suivant', 'Il arrête immédiatement la fonction', 'Il affiche la valeur', 'Il recommence la boucle'], 1, '`return` termine la fonction, même au milieu d’une boucle.'),
        quiz('Dans `def degats(force, vitesse)`, comment appelle-t-on `force` et `vitesse` ?', ['Des arguments', 'Des paramètres', 'Des variables globales', 'Des résultats'], 1, 'Ce sont les paramètres. Les valeurs données à l’appel sont les arguments.'),
        quiz('`x = 10`, puis on appelle `f(x)`, où f contient `x = x + 1` et `return x`. Que vaut ensuite `x` dans le programme principal ?', ['10', '11', '`None`', '21'], 0, 'Le x de la fonction est local. Pour modifier l’autre, il faut écrire `x = f(x)`.'),
        quiz('Quelle fonction renvoie `True` si n est pair ?', ['`def pair(n): print(n % 2 == 0)`', '`def pair(n): return n % 2 == 0`', '`def pair(n): return n / 2`', '`def pair(n): n % 2 == 0`'], 1, 'La comparaison vaut déjà `True` ou `False` : il suffit de la renvoyer.'),
        quiz('★ Que se passe-t-il si une fonction récursive n’a pas de cas de base ?', ['Elle renvoie 0', 'Elle s’appelle sans fin, puis Python signale une `RecursionError`', 'Elle renvoie `None`', 'Elle s’exécute une seule fois'], 1, 'Python limite le nombre d’appels imbriqués à environ 1 000.'),
    ])
