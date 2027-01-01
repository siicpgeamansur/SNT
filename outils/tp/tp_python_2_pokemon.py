from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Une créature dans les hautes herbes, au pied des montagnes">' + ciel('#8fd0f2', '#e6f6e2') + '''
<circle cx="120" cy="44" r="24" fill="#fff3b0"/>
<path d="M0 120l130-70 90 50 120-80 150 90 130-60 140 70 100-40 100 50v40H0z" fill="#7fb894"/><path d="M340 20l-32 22 14 4 12-6 14 10 16-8 12 2z" fill="#fff"/>
<path d="M0 132q240-26 480 0t480 0v38H0z" fill="#4c9a55"/>
<g><ellipse cx="640" cy="112" rx="42" ry="34" fill="#f2a33a"/><path d="M610 88l-12-32 26 18zM668 88l14-32-28 16z" fill="#f2a33a"/><path d="M606 76l-5-14 11 8zM674 76l6-14-12 7z" fill="#7a3d12"/><circle cx="626" cy="106" r="5" fill="#26160a"/><circle cx="654" cy="106" r="5" fill="#26160a"/><circle cx="628" cy="104" r="1.6" fill="#fff"/><circle cx="656" cy="104" r="1.6" fill="#fff"/><path d="M632 118q8 8 16 0" stroke="#26160a" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M680 124q40 0 34-36 24 40-26 52z" fill="#e0641f"/></g>
<g stroke="#2f7439" stroke-width="5" stroke-linecap="round"><path d="M560 168l-8-34M574 168l2-42M588 168l10-34M606 168l-6-28M622 168l4-32M640 168l-6-26M656 168l8-32M674 168l-4-28M690 168l8-34M706 168l-2-40M722 168l10-34M80 168l-8-26M94 168l2-32M108 168l9-26M300 168l-8-26M314 168l2-32M328 168l9-26M850 168l-8-26M864 168l2-32M878 168l9-26"/></g></svg>'''

def evo(r):
    a, b, c = r.randint(5, 15), r.randint(16, 35), r.randint(36, 70)
    l = [a, b, c, r.choice([16, 36])]; r.shuffle(l)
    return dict(liste=', '.join(map(str, l)), cas=[{'niveau': x} for x in l])

def duel(r):
    a, d = r.randint(50, 95), r.randint(20, 45)
    a2 = r.randint(20, 40); d2 = a2 + r.randint(5, 40)
    return dict(a1=a, d1=d, a2=a2, d2=d2, cas=[dict(attaque=a, defense=d), dict(attaque=a2, defense=d2)])

def capture(r):
    l = [(r.randint(3, 19), r.randint(1, 9)), (r.randint(3, 19), 0), (r.randint(25, 80), r.randint(1, 9)), (20, r.randint(1, 9))]
    r.shuffle(l)
    return dict(liste=' ; '.join(f'{p} PV et {b} ball' + ('s' if b > 1 else '') for p, b in l), cas=[dict(pv=p, balls=b) for p, b in l])

def types(r):
    l = [('eau', 'feu'), ('feu', 'eau'), ('plante', 'eau'), ('feu', 'feu'), ('plante', 'feu'), ('eau', 'plante')]; r.shuffle(l); l = l[:3]
    p = r.randrange(40, 122, 2)
    return dict(p=p, liste=' ; '.join(f'{a} contre {b}' for a, b in l), cas=[dict(att=a, cib=b) for a, b in l])

def marche(r):
    l = [r.randint(2, 9), r.choice([10, 20, 30]), r.randint(51, 90)]; r.shuffle(l)
    return dict(liste=', '.join(map(str, l)), prix=r.choice([100, 200, 300, 400, 600]), cas=[dict(nb=x) for x in l])

def combat(r):
    l = [r.choice([20, 40, 60, 80]), r.choice([5, 15, 25, 35, 45]), r.choice([7, 12, 18, 23, 31, 44]), r.choice([10, 30, 50, 70])]; r.shuffle(l)
    return dict(liste=', '.join(map(str, l)), cas=[dict(n=x) for x in l])

def trois(r):
    def t():
        l = r.sample(range(5, 99), 3); return l
    a = sorted(t()); b = sorted(t(), reverse=True); c = sorted(t()); c = [c[0], c[2], c[1]]
    l = [a, b, c]; r.shuffle(l)
    return dict(liste=' ; '.join(f'{x[0]}, {x[1]}, {x[2]}' for x in l), cas=[dict(a=x[0], b=x[1], c=x[2]) for x in l])

def heures(r):
    l = [r.randint(20, 23), r.randint(0, 5), r.randint(7, 19), 6, 20]; r.shuffle(l)
    return dict(liste=', '.join(map(str, l)), cas=[dict(h=x) for x in l])

TP = dict(
    numero=2, titre='Le carnet du dresseur', univers='Pokémon', court='TP2',
    desc='TP de Python en ligne pour la seconde, dans l’univers de Pokémon : conditions if, elif, else, comparaisons et opérateurs logiques, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Vous voilà dresseur débutant. Évoluer ou non ? Attaquer ou fuir ? Lancer une ball ou attendre ? Un jeu vidéo prend des milliers de <b>décisions</b> de ce genre chaque seconde. Dans ce TP, c’est vous qui écrivez les règles.</p>',
    notions=['Comparer deux valeurs avec `== != < > <= >=`', 'Exécuter des lignes sous condition avec `if` et `else`', 'Traiter plusieurs cas avec `elif`, dans le bon ordre', 'Combiner des conditions avec `and`, `or`, `not`', 'Tester un programme sur plusieurs cas'],
    acquis=['variables', 'calculs', '`%`', '`print`'],
    parties=[
        dict(t='Évoluer ou attendre', blocs=[
            lecon('Si… sinon…', '<p>`if` exécute un bloc seulement si une condition est vraie. `else` donne le bloc à exécuter dans le cas contraire.</p><p>Deux règles d’écriture : les deux-points `:` à la fin de la ligne, et <b>4 espaces</b> au début des lignes du bloc. C’est l’<b>indentation</b>.</p>',
                  'niveau = 12\nif niveau >= 16:\n    print("Il évolue !")\nelse:\n    print("Encore un effort.")\nprint("Fin")', 'Encore un effort.\nFin'),
            question('q1', 'Carapuce s’entraîne', '''<p>Carapuce évolue à partir du niveau 16. <b>Sans ordinateur, quel nombre affiche ce programme ?</b></p>''',
                     'niveau = «n»\npv = «p»\nniveau = niveau + «g»\nif niveau >= 16:\n    pv = pv + 30\nelse:\n    pv = pv + 5\nprint(pv)',
                     ['Calculez d’abord le nouveau niveau, puis regardez si la condition est vraie.', 'Le nouveau niveau est «n» + «g». Une seule des deux lignes `pv = ...` est exécutée.', 'Erreur classique : exécuter les deux blocs. C’est soit le `if`, soit le `else`, jamais les deux.'],
                     depart='niveau = «n»\npv = «p»\nniveau = niveau + «g»\nif niveau >= 16:\n    pv = pv + 30\nelse:\n    pv = pv + 5\nprint(pv)', mode='tete', min=4,
                     donnees=lambda r: (lambda n: dict(n=n, g=16 - n + r.choice([0, 0, 1, 2, -1, -2]), p=r.randint(21, 58)))(r.randint(9, 13)),
                     erreurs=[('print(«p» + (5 if «n» + «g» >= 16 else 30))', 'Vous avez choisi l’autre bloc. Comparez «n» + «g» avec 16 : `>=` est vrai aussi quand les deux valeurs sont égales.'), ('print(«p» + 35)', 'Vous avez exécuté les deux blocs. Python n’en choisit qu’un.')],
                     apres='`>=` signifie « supérieur <b>ou égal</b> ». La valeur limite est toujours le cas à vérifier.'),
            question('q2', 'Le coup critique', '''<p>Règle : si l’attaque est <b>strictement supérieure</b> à la défense, les dégâts valent `attaque - defense`. Sinon, ils valent 1.</p>
<p>Complétez le programme. Exécutez-le une première fois avec attaque = «a1» et défense = «d1», puis <b>changez les valeurs</b> : attaque = «a2» et défense = «d2».</p>''',
                     'attaque = «attaque»\ndefense = «defense»\nif attaque > defense:\n    degats = attaque - defense\nelse:\n    degats = 1\nprint(degats)',
                     ['Il manque la condition après `if`, et le calcul dans chaque bloc.', 'La structure est : `if attaque > defense:`, une ligne décalée de 4 espaces, `else:`, puis une autre ligne décalée.', 'Erreur classique : oublier de relancer le programme avec les secondes valeurs. Il faut vérifier les deux chemins.'],
                     depart='attaque = «attaque»\ndefense = «defense»\n\n# À compléter\nif ... :\n    degats = ...\nelse:\n    degats = ...\nprint(degats)', format='Les deux résultats, dans l’ordre, séparés par une espace', donnees=duel,
                     erreurs=[('print(«attaque» - «defense»)', 'Dans le second combat, les dégâts sont négatifs : la cible gagnerait des points de vie ! C’est le rôle du `else`.')],
                     apres='Un programme avec un `if` a plusieurs chemins. On le teste toujours sur <b>chacun</b> d’eux.'),
            question('q3', 'Égal ou égal égal ?', '''<p>Le centre Pokémon soigne gratuitement les Pokémon de type feu. Ce programme contient <b>deux erreurs d’écriture</b>. Corrigez-les en lisant les messages de Python. <b>Quel prix s’affiche ?</b></p>''',
                     'type_pokemon = "«!t»"\nprix = «p»\nif type_pokemon == "feu":\n    prix = 0\nelse:\n    prix = prix - «r»\nprint(prix)',
                     ['Python signale une `SyntaxError` et montre la ligne. Corrigez une erreur, relancez, puis corrigez la suivante.', 'Dans une condition, on compare avec `==`. Un seul `=` sert à ranger une valeur.', 'Erreur classique : oublier les deux-points, qui sont obligatoires aussi après `else`.'],
                     depart='type_pokemon = "«!t»"\nprix = «p»\nif type_pokemon = "feu":\n    prix = 0\nelse\n    prix = prix - «r»\nprint(prix)', bug=True,
                     donnees=lambda r: dict(t=r.choice(['eau', 'plante', 'roche', 'vol']), p=r.randint(60, 150), r=r.randint(7, 40)),
                     erreurs=[('print(0)', 'Ce Pokémon n’est pas de type feu : la condition est fausse, c’est donc le bloc `else` qui s’exécute.'), ('print(«p»)', 'Vous affichez le prix de départ. Vérifiez que la ligne `prix = prix - «r»` est bien conservée dans le `else`.')],
                     apres='`=` range une valeur, `==` pose une question.'),
            lecon('Plus de deux cas : elif', '<p>`elif` veut dire « sinon, si ». Python teste les conditions <b>dans l’ordre</b> et s’arrête à la <b>première</b> qui est vraie. `else` récupère tout le reste.</p>',
                  'note = 14\nif note >= 16:\n    print("or")\nelif note >= 12:\n    print("argent")\nelse:\n    print("bronze")', 'argent'),
            question('q4', 'Salamèche, Reptincel, Dracaufeu', '''<p>Salamèche devient <b>Reptincel</b> à partir du niveau 16, puis <b>Dracaufeu</b> à partir du niveau 36.</p><p>Écrivez le programme qui affiche le bon nom selon le niveau. Exécutez-le pour les niveaux «liste».</p>''',
                     'niveau = «niveau»\nif niveau >= 36:\n    print("Dracaufeu")\nelif niveau >= 16:\n    print("Reptincel")\nelse:\n    print("Salamèche")',
                     ['Il y a trois cas, donc un `if`, un `elif` et un `else`.', 'Commencez par la condition la plus exigeante : `if niveau >= 36:`.', 'Erreur classique : tester `niveau >= 16` en premier. Un niveau 50 serait déjà accepté, et Dracaufeu n’apparaîtrait jamais.'],
                     depart='niveau = «niveau»\n\n# À compléter\nif ... :\n    print("Dracaufeu")\n', min=7, format='Les quatre noms, dans l’ordre, séparés par des espaces', donnees=evo,
                     bug=True,
                     erreurs=[('if «niveau» >= 16:\n    print("Reptincel")\nelif «niveau» >= 36:\n    print("Dracaufeu")\nelse:\n    print("Salamèche")', 'Dracaufeu n’apparaît jamais : la première condition vraie l’emporte. Testez 36 avant 16.'), ('if «niveau» > 36:\n    print("Dracaufeu")\nelif «niveau» > 16:\n    print("Reptincel")\nelse:\n    print("Salamèche")', 'Regardez les valeurs limites : « à partir du niveau 16 » comprend le niveau 16. Il faut `>=`.')],
                     apres='Dans une suite de `elif`, l’ordre compte autant que les conditions.'),
        ]),
        dict(t='Conditions combinées', blocs=[
            lecon('and, or, not', '<p>`A and B` est vrai si les <b>deux</b> sont vrais. `A or B` est vrai si <b>au moins un</b> est vrai. `not A` est vrai si A est faux. Une condition vaut `True` ou `False`, et on peut l’afficher.</p>',
                  'pv = 15\nprint(pv < 20 and pv > 0)\nprint(pv > 100 or pv == 15)\nprint(not pv == 15)', 'True\nTrue\nFalse'),
            question('q5', 'Vrai ou faux', '''<p><b>Sans ordinateur</b>, donnez les trois valeurs affichées : `True` ou `False`.</p>''',
                     'pv = «p»\nniveau = «n»\nprint(pv > «a» and niveau > «b», pv > «a» or niveau > «b», not niveau == «k»)',
                     ['Évaluez d’abord chaque petite comparaison séparément.', '`and` demande que les deux soient vraies, `or` se contente d’une seule, `not` inverse.', 'Erreur classique : croire que `or` veut dire « l’un ou l’autre, mais pas les deux ». Si les deux sont vraies, `or` est vrai.'],
                     depart='pv = «p»\nniveau = «n»\nprint(pv > «a» and niveau > «b», pv > «a» or niveau > «b», not niveau == «k»)', mode='tete', min=4, format='Trois valeurs, séparées par des espaces',
                     donnees=lambda r: (lambda p, n: dict(p=p, n=n, a=p + r.choice([-9, 9]), b=n + r.choice([-4, 4]), k=n + r.choice([0, 0, 1])))(r.randint(30, 80), r.randint(12, 40)),
                     erreurs=[('pv=«p»\nn=«n»\nprint(pv > «a» or n > «b», pv > «a» and n > «b», not n == «k»)', 'Vous avez peut-être échangé `and` et `or` : `and` demande que les deux conditions soient vraies.'), ('pv=«p»\nn=«n»\nprint(pv > «a» and n > «b», pv > «a» or n > «b», n == «k»)', 'Regardez la dernière : `not` donne le contraire de `niveau == «k»`.')],
                     apres='Ces trois opérateurs se retrouvent partout : moteurs de recherche, filtres de photos, circuits électroniques.'),
            question('q6', 'Lancer la ball', '''<p>On lance une ball si le Pokémon a <b>strictement moins de 20 PV</b> <b>et</b> s’il reste <b>au moins une ball</b>. Le programme affiche alors `oui`, et `non` dans tous les autres cas.</p><p>Exécutez-le pour : «liste».</p>''',
                     'pv = «pv»\nballs = «balls»\nif pv < 20 and balls >= 1:\n    print("oui")\nelse:\n    print("non")',
                     ['Il y a deux conditions à réunir dans un seul `if`.', 'Écrivez deux comparaisons complètes de part et d’autre de `and` : `pv < 20 and ...`.', 'Erreur classique : écrire `or`. On lancerait une ball qu’on n’a pas.'],
                     depart='pv = «pv»\nballs = «balls»\n\n# À compléter\nif ... :\n    print("oui")\nelse:\n    print("non")', format='Les quatre réponses, dans l’ordre, séparées par des espaces', donnees=capture,
                     erreurs=[('print("oui" if «pv» < 20 or «balls» >= 1 else "non")', 'Avec `or`, une seule condition suffit. Ici il faut les deux à la fois.'), ('print("oui" if «pv» <= 20 and «balls» >= 1 else "non")', 'Attention au cas des 20 PV : « strictement moins de 20 » ne comprend pas 20.'), ('print("oui" if «pv» < 20 else "non")', 'Vous n’avez pas vérifié qu’il reste une ball.')],
                     apres='Chaque côté de `and` doit être une comparaison complète : `pv > 0 and pv < 20`.'),
            question('q7', 'Feu, eau, plante', '''<p>Une attaque a une puissance de «p». L’eau bat le feu, le feu bat la plante, la plante bat l’eau.</p>
<ul><li>Si l’attaquant <b>bat</b> la cible, les dégâts sont <b>doublés</b>.</li><li>Si les deux types sont <b>identiques</b>, les dégâts ne changent pas.</li><li>Sinon, les dégâts sont <b>divisés par 2</b> (utilisez `// 2`).</li></ul><p>Exécutez le programme pour : «liste» (attaquant contre cible).</p>''',
                     'puissance = «p»\nattaquant = "«!att»"\ncible = "«!cib»"\nif (attaquant == "eau" and cible == "feu") or (attaquant == "feu" and cible == "plante") or (attaquant == "plante" and cible == "eau"):\n    degats = puissance * 2\nelif attaquant == cible:\n    degats = puissance\nelse:\n    degats = puissance // 2\nprint(degats)',
                     ['Traitez les trois situations dans l’ordre de l’énoncé : bat, identique, sinon.', 'Chaque duel gagnant s’écrit avec `and`, par exemple `attaquant == "eau" and cible == "feu"`. Reliez les trois duels par `or`, ou utilisez trois `elif`.', 'Erreur classique : oublier l’un des trois duels gagnants, ou écrire les types dans le mauvais ordre.'],
                     depart='puissance = «p»\nattaquant = "«!att»"\ncible = "«!cib»"\n\n# À compléter\nif attaquant == "eau" and cible == "feu":\n    degats = puissance * 2\n\nprint(degats)', min=8, format='Les trois résultats, dans l’ordre, séparés par des espaces', donnees=types,
                     erreurs=[('print(«p» * 2 if («att», «cib») in [("feu", "eau"), ("plante", "feu"), ("eau", "plante")] else «p» if «att» == «cib» else «p» // 2)', 'Vous avez inversé l’attaquant et la cible.')],
                     apres='Les parenthèses autour de chaque `and` ne sont pas obligatoires, mais elles rendent la condition lisible.'),
        ]),
        dict(t='La Ligue', intro='Deux programmes plus complets, qui réutilisent les calculs du TP 1.', blocs=[
            question('q8', 'La boutique', '''<p>Une ball coûte «prix» pokédollars. La boutique applique une remise sur <b>tout</b> l’achat :</p><ul><li>à partir de 10 balls : 10 % de remise ;</li><li>à partir de 50 balls : 25 % de remise.</li></ul><p>Affichez le prix à payer pour «liste» balls. Une remise de 10 % revient à payer 90 % du prix : `total * 90 // 100`.</p>''',
                     'nb = «nb»\ntotal = nb * «prix»\nif nb >= 50:\n    total = total * 75 // 100\nelif nb >= 10:\n    total = total * 90 // 100\nprint(total)',
                     ['Calculez d’abord le prix sans remise, puis corrigez-le selon la quantité.', 'Deux conditions suffisent, avec `if` et `elif`. Sans remise, il n’y a rien à faire : le `else` n’est pas obligatoire.', 'Erreur classique : tester 10 avant 50, ou écrire deux `if` séparés. Les deux remises s’appliqueraient alors l’une après l’autre.'],
                     depart='nb = «nb»\ntotal = nb * «prix»\n\n# À compléter : la remise\n\n\nprint(total)', min=7, format='Les trois prix, dans l’ordre, séparés par des espaces', donnees=marche,
                     erreurs=[('t = «nb» * «prix»\nprint(t * 90 // 100 if «nb» >= 10 else t)', 'La remise de 25 % n’est jamais appliquée : testez 50 avant 10.'), ('t = «nb» * «prix»\nif «nb» >= 50: t = t * 75 // 100\nif «nb» >= 10: t = t * 90 // 100\nprint(t)', 'Pour la grosse commande, vous avez appliqué les deux remises. Remplacez le second `if` par `elif`.'), ('t = «nb» * «prix»\nprint(t * 25 // 100 if «nb» >= 50 else t * 10 // 100 if «nb» >= 10 else t)', 'Vous avez calculé la remise, et non le prix à payer. Après 25 % de remise, on paie 75 %.')],
                     apres='Un `if` peut exister seul, sans `else`.'),
            question('q9', 'Le programme des combats', '''<p>Dans la tour de combat, tout dépend du numéro n du combat :</p><ul><li>si n est un multiple de 10 : `boss` ;</li><li>sinon, si n est un multiple de 5 : `soin` ;</li><li>sinon, si n est pair : `duel` ;</li><li>sinon : `dresseur`.</li></ul><p>n est un multiple de 5 quand le <b>reste</b> de sa division par 5 est nul. Exécutez pour les combats «liste».</p>''',
                     'n = «n»\nif n % 10 == 0:\n    print("boss")\nelif n % 5 == 0:\n    print("soin")\nelif n % 2 == 0:\n    print("duel")\nelse:\n    print("dresseur")',
                     ['Quel opérateur du TP 1 donne le reste d’une division ?', 'n est un multiple de 10 si `n % 10 == 0`. Le même principe sert pour 5 et pour 2.', 'Erreur classique : tester les multiples de 5 avant ceux de 10. Or 20 est aussi un multiple de 5.'],
                     depart='n = «n»\n\n# À compléter\nif n % 10 == 0:\n    print("boss")\n', min=7, format='Les quatre mots, dans l’ordre, séparés par des espaces', donnees=combat,
                     erreurs=[('n = «n»\nprint("soin" if n % 5 == 0 else "boss" if n % 10 == 0 else "duel" if n % 2 == 0 else "dresseur")', 'Il n’y a jamais de boss : un multiple de 10 est aussi un multiple de 5. Testez 10 en premier.'), ('n = «n»\nprint("duel" if n % 2 == 0 else "soin" if n % 5 == 0 else "dresseur")', 'Vous avez testé « pair » trop tôt : un multiple de 10 est toujours pair.')],
                     apres='`n % 2 == 0` teste si n est pair. C’est un grand classique, à connaître par cœur.'),
        ]),
        dict(t='Maître Pokémon', plus=True, blocs=[
            question('q10', '★ Le plus fort des trois', '''<p>Affichez le plus grand de trois niveaux a, b et c, <b>sans</b> utiliser la fonction `max`. Exécutez pour : «liste».</p>''',
                     'a = «a»\nb = «b»\nc = «c»\nplus_fort = a\nif b > plus_fort:\n    plus_fort = b\nif c > plus_fort:\n    plus_fort = c\nprint(plus_fort)',
                     ['Partez d’un champion provisoire, puis comparez-le aux autres.', '`plus_fort = a`, puis : si b est plus grand, b devient le plus fort. Même chose pour c.', 'Erreur classique : écrire `elif` pour c. Si b a déjà gagné, c ne serait plus comparé.'],
                     depart='a = «a»\nb = «b»\nc = «c»\n\nplus_fort = a\n# À compléter\n\nprint(plus_fort)', min=7, format='Les trois résultats, dans l’ordre, séparés par des espaces', donnees=trois,
                     erreurs=[('m = «a»\nif «b» > m: m = «b»\nelif «c» > m: m = «c»\nprint(m)', 'Avec `elif`, c n’est pas comparé quand b l’a déjà emporté (ou alors vous l’avez oublié). Il faut deux `if` séparés.')],
                     apres='L’idée du « champion provisoire » s’étend à 1 000 valeurs : vous la retrouverez avec les listes.'),
            question('q11', '★ Les Pokémon de la nuit', '''<p>Certains Pokémon n’apparaissent que la nuit, de <b>20 h comprises à 6 h non comprises</b>. Python accepte les encadrements, comme `8 <= h < 12`, mais la nuit passe par minuit.</p><p>Affichez `nuit` ou `jour` pour les heures «liste».</p>''',
                     'h = «h»\nif h >= 20 or h < 6:\n    print("nuit")\nelse:\n    print("jour")',
                     ['Existe-t-il un nombre à la fois supérieur à 20 et inférieur à 6 ?', 'La nuit est formée de deux morceaux : de 20 à 23, <b>ou</b> de 0 à 5.', 'Erreur classique : écrire `and`, parce qu’on dit « entre 20 h et 6 h ». La condition serait toujours fausse.'],
                     depart='h = «h»\n\n# À compléter\n', format='Les cinq mots, dans l’ordre, séparés par des espaces', donnees=heures,
                     erreurs=[('print("nuit" if «h» >= 20 and «h» < 6 else "jour")', 'C’est toujours le jour : aucune heure n’est à la fois après 20 et avant 6. Il faut `or`.'), ('print("nuit" if «h» > 20 or «h» <= 6 else "jour")', 'Vérifiez les limites : 20 h est comprise dans la nuit, 6 h ne l’est pas.')],
                     apres='Autre solution : `not (6 <= h < 20)`. Le contraire de « A et B » est « non A ou non B » : c’est une loi de De Morgan.'),
            lecon('Une condition en une ligne', '<p>L’<b>expression conditionnelle</b> choisit entre deux valeurs : `valeur1 if condition else valeur2`. Elle est pratique dans un calcul ou un affichage.</p>',
                  'pv = 0\nprint("K.O." if pv == 0 else "debout")', 'K.O.'),
            question('q12', '★ Les dégâts réels', '''<p>La formule simplifiée des dégâts est :</p><p>`(niveau * 2 // 5 + 2) * puissance * attaque // defense // 50 + 2`</p>
<p>Le résultat est multiplié par 1,5 si l’attaque est du même type que le Pokémon, puis par 2 si le coup est critique. À la fin, on garde la partie entière avec `int(...)`.</p>
<p>Ici : niveau «n», puissance «p», attaque «a», défense «d», <b>même type : «!mt»</b>, <b>coup critique : «!cr»</b>. Combien de dégâts ?</p>''',
                     'niveau = «n»\npuissance = «p»\nattaque = «a»\ndefense = «d»\nmeme_type = «mt»\ncritique = «cr»\n\ndegats = (niveau * 2 // 5 + 2) * puissance * attaque // defense // 50 + 2\ndegats = degats * (1.5 if meme_type else 1)\ndegats = degats * (2 if critique else 1)\nprint(int(degats))',
                     ['Calculez d’abord la formule sans bonus et affichez-la.', '`meme_type` contient déjà `True` ou `False` : on peut écrire directement `if meme_type:`.', 'Erreur classique : arrondir avant d’appliquer les bonus. `int` ne s’utilise qu’à la toute fin.'],
                     depart='niveau = «n»\npuissance = «p»\nattaque = «a»\ndefense = «d»\nmeme_type = «mt»\ncritique = «cr»\n\ndegats = (niveau * 2 // 5 + 2) * puissance * attaque // defense // 50 + 2\n# À compléter : les bonus\n\nprint(degats)', min=8,
                     donnees=lambda r: (lambda t: dict(n=r.randint(20, 80), p=r.choice([40, 60, 80, 90, 120]), a=r.randint(60, 160), d=r.randint(50, 120), mt=t[0], cr=t[1]))(r.choice([(True, False), (False, True), (True, True)])),
                     erreurs=[('print((«n» * 2 // 5 + 2) * «p» * «a» // «d» // 50 + 2)', 'Vous n’avez appliqué aucun bonus.')],
                     apres='Une variable booléenne se teste sans `== True` : `if critique:` suffit.'),
            question('q13', '★ La fuite', '''<p>Un Pokémon essaie de fuir. La règle officielle ressemble à ceci :</p><ul><li>s’il est <b>plus rapide ou aussi rapide</b> que l’adversaire, il fuit ;</li><li>sinon, on calcule `score = vitesse * 32 // (adversaire // 4) + 30 * essais` ; si le score est <b>supérieur à 255</b>, il fuit ;</li><li>sinon, il fuit si le score est <b>supérieur ou égal au tirage</b>.</li></ul>
<p>Affichez `fuite` ou `bloqué`, suivi du score. Le score vaut 0 quand il n’est pas calculé. Ici : vitesse «v», adversaire «w», essais «e», tirage «t».</p>''',
                     'vitesse = «v»\nadversaire = «w»\nessais = «e»\ntirage = «t»\n\nscore = 0\nif vitesse >= adversaire:\n    resultat = "fuite"\nelse:\n    score = vitesse * 32 // (adversaire // 4) + 30 * essais\n    if score > 255 or score >= tirage:\n        resultat = "fuite"\n    else:\n        resultat = "bloqué"\nprint(resultat, score)',
                     ['Un `if` peut contenir un autre `if` : on décale alors de 8 espaces.', 'Le score ne se calcule que dans le `else` du premier test. Le second test se place juste après, dans ce même bloc.', 'Erreur classique : mal aligner le second `if`. S’il est au bord gauche, il s’exécute dans tous les cas.'],
                     depart='vitesse = «v»\nadversaire = «w»\nessais = «e»\ntirage = «t»\n\nscore = 0\n# À compléter\n\nprint(resultat, score)', min=8, format='Le mot et le score, séparés par une espace',
                     donnees=lambda r: (lambda v: dict(v=v, w=v + r.randint(5, 60), e=r.randint(1, 3), t=r.randint(120, 250)))(r.randint(40, 100)),
                     erreurs=[('s = «v» * 32 // («w» // 4) + 30 * «e»\nprint("bloqué" if s > 255 or s >= «t» else "fuite", s)', 'Le score est bon, mais la décision est inversée.')],
                     apres='Des conditions imbriquées se lisent mal au-delà de deux niveaux. Les fonctions, au TP 4, aident à les découper.'),
        ]),
    ],
    cours=[
        cours('if', 'if et else', '''<pre>if pv == 0:
    print("K.O.")
else:
    print("Le combat continue")</pre><ul><li>La ligne se termine par `:`.</li><li>Le bloc est décalé de 4 espaces. C’est l’indentation qui dit à Python ce qui dépend du `if`.</li><li>Une ligne qui revient au bord gauche s’exécute dans tous les cas.</li></ul><div class="retain"><b>À retenir.</b> Un seul des deux blocs est exécuté.</div>'''),
        cours('comp', 'Comparer', '''<table><thead><tr><th>Écriture</th><th>Sens</th></tr></thead><tbody><tr><td>`==`</td><td>égal à</td></tr><tr><td>`!=`</td><td>différent de</td></tr><tr><td>`<` et `>`</td><td>strictement inférieur, strictement supérieur</td></tr><tr><td>`<=` et `>=`</td><td>inférieur ou égal, supérieur ou égal</td></tr></tbody></table><p>Une comparaison vaut `True` ou `False`. On compare aussi des textes : `"feu" == "Feu"` est faux, à cause de la majuscule.</p><div class="retain"><b>À retenir.</b> `=` range une valeur, `==` compare.</div>'''),
        cours('elif', 'Plusieurs cas : elif', '''<p>Python lit les conditions dans l’ordre et s’arrête à la première qui est vraie. Commencez donc par la plus exigeante.</p><pre>if niveau >= 36:
    nom = "Dracaufeu"
elif niveau >= 16:
    nom = "Reptincel"
else:
    nom = "Salamèche"</pre><div class="retain"><b>À retenir.</b> Au deuxième test, on sait déjà que le premier est faux : inutile d’écrire `niveau >= 16 and niveau < 36`.</div>'''),
        cours('logique', 'and, or, not', '''<table><thead><tr><th>A</th><th>B</th><th>`A and B`</th><th>`A or B`</th><th>`not A`</th></tr></thead><tbody><tr><td>vrai</td><td>vrai</td><td>vrai</td><td>vrai</td><td>faux</td></tr><tr><td>vrai</td><td>faux</td><td>faux</td><td>vrai</td><td>faux</td></tr><tr><td>faux</td><td>vrai</td><td>faux</td><td>vrai</td><td>vrai</td></tr><tr><td>faux</td><td>faux</td><td>faux</td><td>faux</td><td>vrai</td></tr></tbody></table><p>`n % 2 == 0` teste si n est pair. `n % 5 == 0` teste si n est un multiple de 5.</p>'''),
        cours('tester', 'Tester son programme', '''<p>Un programme qui marche une fois n’est pas forcément juste. Essayez-le :</p><ul><li>avec une valeur pour <b>chaque cas</b> ;</li><li>avec les <b>valeurs limites</b> : 15, 16 et 17 si la règle change à 16.</li></ul>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li>Encadrement : `10 <= x < 20`.</li><li>Expression conditionnelle : `x = 1 if pv > 0 else 0`.</li><li>Conditions imbriquées : un `if` dans un `if`.</li><li>Lois de De Morgan : `not (A and B)` équivaut à `(not A) or (not B)`.</li></ul>'''),
    ],
    quiz=[
        quiz('Quelle ligne est correcte ?', ['`if pv = 0:`', '`if pv == 0`', '`if pv == 0:`', '`if (pv == 0) then:`'], 2, 'Il faut `==` pour comparer et `:` à la fin.'),
        quiz('À quoi sert l’indentation ?', ['À rendre le code plus joli', 'À indiquer quelles lignes dépendent du `if`', 'À accélérer le programme', 'À écrire un commentaire'], 1, 'Les lignes décalées forment le bloc du `if`.'),
        quiz('Avec `x = 20`, combien de mots affiche `if x > 10: print("A")`, suivi de `elif x > 15: print("B")`, puis de `else: print("C")` ?', ['Aucun', 'Un seul : A', 'Deux : A et B', 'Un seul : B'], 1, 'La première condition vraie l’emporte. Les suivantes ne sont pas testées.'),
        quiz('Que teste `n % 3 == 0` ?', ['Que n vaut 3', 'Que n est un multiple de 3', 'Que n est égal à 3 %', 'Que n est plus petit que 3'], 1, 'Le reste de la division par 3 est nul.'),
        quiz('Pour `pv = 20`, que vaut `pv > 0 and pv < 20` ?', ['`True`', '`False`', '`20`', 'Une erreur'], 1, '20 n’est pas strictement inférieur à 20, donc la seconde condition est fausse.'),
        quiz('On veut entrer si on a un billet <b>ou</b> si on est invité. Une personne a les deux. Que donne `or` ?', ['`False`, car il faut choisir', '`True`', 'Une erreur', 'Cela dépend de l’ordre'], 1, '`or` est vrai dès qu’au moins une condition est vraie, donc aussi quand les deux le sont.'),
        quiz('Une règle change à partir de 18 ans. Quelles valeurs faut-il surtout tester ?', ['10 et 50', '17, 18 et 19', '18 seulement', '0 et 100'], 1, 'Les erreurs se cachent autour de la limite.'),
        quiz('★ Quel est le contraire de `h >= 8 and h < 18` ?', ['`h < 8 and h >= 18`', '`h < 8 or h >= 18`', '`h <= 8 or h > 18`', '`h > 8 or h < 18`'], 1, 'On inverse chaque comparaison, et `and` devient `or`.'),
    ])
