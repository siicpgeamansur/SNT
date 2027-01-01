from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Une ville la nuit, une barricade et des silhouettes de zombies">' + ciel('#1b2440', '#4a5a78') + '''
<circle cx="800" cy="44" r="27" fill="#f3edc6"/><circle cx="792" cy="38" r="5" fill="#ddd5a5"/><circle cx="808" cy="52" r="4" fill="#ddd5a5"/>
<path d="M0 138V78h70V54h60v40h56V40h74v58h60V66h80v40h70V50h60v46h66V74h80v28h60V58h74v40h70V72h70v22h60v44z" fill="#121a2e"/>
<g fill="#ffd66b"><path d="M84 66h10v10H84zM106 66h10v10h-10zM204 54h10v10h-10zM228 76h10v10h-10zM344 78h10v10h-10zM464 62h10v10h-10zM488 84h10v10h-10zM626 86h10v10h-10zM764 74h10v10h-10z"/></g>
<path d="M0 136h960v34H0z" fill="#2b3a2e"/>
<g fill="#6f9a5e"><circle cx="170" cy="92" r="13"/><circle cx="262" cy="98" r="12"/><circle cx="352" cy="90" r="13"/></g>
<g stroke="#6f9a5e" stroke-width="7" stroke-linecap="round" fill="none"><path d="M176 114l34-6M176 121l34 2M268 118l31-8M268 125l32 0M358 112l34-7M358 119l35 1"/></g>
<g fill="#465a72"><path d="M157 106h26v30h-26zM250 110h24v28h-24zM339 104h26v32h-26z"/></g><g stroke="#2c3442" stroke-width="9" stroke-linecap="round"><path d="M163 138l-5 20M177 138l6 20M256 140l-6 18M268 140l5 18M345 138l-4 20M359 138l7 20"/></g>
<g fill="#fff"><circle cx="175" cy="90" r="3"/><circle cx="267" cy="96" r="3"/><circle cx="357" cy="88" r="3"/></g>
<g><path d="M560 84h14v74h-14zM640 84h14v74h-14zM720 84h14v74h-14z" fill="#6e4526"/><path d="M546 94l202 12v14L546 108zM546 130l202-12v14l-202 12z" fill="#9a6537"/></g>
<g><circle cx="826" cy="100" r="11" fill="#f0c49a"/><path d="M814 97q12-18 24 0z" fill="#c9302c"/><path d="M814 113h24v28h-24z" fill="#2f74c0"/><path d="M818 141v18M834 141v18" stroke="#22304a" stroke-width="8" stroke-linecap="round"/><path d="M816 120l-26-6" stroke="#f0c49a" stroke-width="6" stroke-linecap="round"/><path d="M792 110l-58-22v44z" fill="#fff3b0" opacity=".45"/></g></svg>'''

NOMS = ['Inès', 'Karim', 'Léa', 'Tom', 'Zoé', 'Hugo', 'Maya', 'Noé', 'Lina', 'Sacha']

def groupe(r):
    noms = r.sample(NOMS, 7); e = [r.randint(5, 95) for _ in range(7)]
    s = r.choice([40, 50, 60]); e[r.randrange(7)] = s
    while sum(x >= s for x in e) < 2: e[r.randrange(7)] = r.randint(s, 95)
    return dict(noms=noms, energies=e, s=s)

def radio(r):
    lieu = r.choice(['ECOLE', 'PORT', 'GARE', 'STADE', 'PHARE', 'MUSEE', 'HOPITAL', 'FERME', 'TOUR', 'MAIRIE'])
    h = r.randint(5, 23); brut = []
    for c in lieu + str(h):
        brut.append(c)
        for _ in range(r.randint(0, 2)): brut.append(r.choice('.~?'))
    return dict(m=''.join(brut))

def nuit(r):
    return dict(z=r.randint(70, 140), m=r.randint(70, 120), p=r.randint(9, 16), a=r.randint(4, 7), b=r.randint(100, 180))

def plan(r):
    L, C = 5, 7
    g = [''.join(r.choice('..Z.#') for _ in range(C)) for _ in range(L)]
    return dict(plan=g, aff='[\n    ' + ',\n    '.join(map(repr, g)) + '\n]')

TP = dict(
    numero=6, titre='Survivre jusqu’à l’aube', univers='Attaque de zombies', court='TP6',
    desc='TP bilan de Python en ligne pour la seconde, dans un univers de zombies : variables, conditions, boucles, fonctions, listes et textes, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>22 h. La ville est envahie et votre groupe s’est réfugié dans le lycée. Il faut tenir jusqu’à l’aube. Vous avez un ordinateur, et tout ce que vous avez appris dans les cinq premiers TP. Aucune notion nouvelle ici : à vous de <b>choisir le bon outil</b> pour chaque problème.</p>',
    notions=['Reconnaître l’outil adapté à un problème', 'Combiner variables, conditions, boucles, fonctions et listes', 'Découper un problème en étapes', 'Simuler une situation tour par tour'],
    acquis=['tout le contenu des TP 1 à 5'],
    parties=[
        dict(t='22 h : l’inventaire', blocs=[
            lecon('Votre boîte à outils', '''<table><thead><tr><th>Je veux…</th><th>J’utilise…</th><th>TP</th></tr></thead><tbody><tr><td>retenir une valeur, calculer, afficher</td><td>variable, `//`, `%`, `print`</td><td>1</td></tr><tr><td>choisir selon la situation</td><td>`if`, `elif`, `else`</td><td>2</td></tr><tr><td>répéter un nombre connu de fois</td><td>`for`</td><td>3</td></tr><tr><td>répéter jusqu’à un événement</td><td>`while`</td><td>3</td></tr><tr><td>réutiliser un calcul</td><td>`def` et `return`</td><td>4</td></tr><tr><td>ranger et parcourir plusieurs valeurs</td><td>liste</td><td>5</td></tr></tbody></table><p>Bloqué ? L’onglet « Cours » de cette page rassemble l’essentiel.</p>'''),
            question('q1', 'Les rations', '''<p>Vous avez «c» cartons de «b» barres de céréales, et «v» barres en vrac. Le groupe compte «n» personnes. Chacune reçoit le même nombre de barres, le plus grand possible.</p><p>Affichez le nombre de barres par personne, puis le nombre de barres restantes.</p>''',
                     'barres = «c» * «b» + «v»\nprint(barres // «n», barres % «n»)',
                     ['Calculez d’abord le nombre total de barres, dans une variable.', 'Il faut un quotient entier et un reste (TP 1).', 'Erreur classique : utiliser `/`, qui donne un nombre à virgule.'],
                     min=3, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: dict(c=r.randint(6, 19), b=r.randint(12, 24), v=r.randint(3, 11), n=r.randint(13, 29)),
                     erreurs=[('print(«c» * «b» // «n», «c» * «b» % «n»)', 'Vous avez oublié les «v» barres en vrac.'), ('b = «c» * «b» + «v»\nprint(b / «n», b % «n»)', 'Le nombre de barres par personne doit être entier : utilisez `//`.')],
                     apres='Outils du TP 1 : variables, `//` et `%`.'),
            question('q2', 'Le niveau d’alerte', '''<p>Écrivez la fonction `alerte(zombies, distance)` qui renvoie :</p><ul><li>`"rouge"` si un zombie est à moins de 10 mètres, ou s’il y a plus de 50 zombies ;</li><li>sinon, `"orange"` s’il y a plus de 20 zombies <b>et</b> que la distance est inférieure à 100 mètres ;</li><li>sinon, `"verte"`.</li></ul>
<p>`distance` est celle du zombie le plus proche. Affichez, avec un seul `print`, `alerte(«a», «b»)`, `alerte(«c», «d»)`, `alerte(«e», «g»)` et `alerte(«h», «i»)`.</p>''',
                     'def alerte(zombies, distance):\n    if distance < 10 or zombies > 50:\n        return "rouge"\n    elif zombies > 20 and distance < 100:\n        return "orange"\n    else:\n        return "verte"\n\nprint(alerte(«a», «b»), alerte(«c», «d»), alerte(«e», «g»), alerte(«h», «i»))',
                     ['Une fonction à deux paramètres, et trois cas avec `if`, `elif`, `else`.', 'Repérez les mots « ou » et « et » de l’énoncé : ils deviennent `or` et `and`.', 'Erreur classique : confondre « plus de 50 » et « au moins 50 ». Ici, 50 zombies ne suffisent pas.'],
                     min=6, format='Quatre couleurs, séparées par des espaces',
                     donnees=lambda r: (lambda l: (r.shuffle(l), dict(zip('abcdeghi', [x for c in l[:4] for x in c])))[1])([(r.randint(1, 15), r.randint(2, 9)), (r.randint(51, 90), r.randint(100, 300)), (r.randint(21, 49), r.randint(11, 99)), (r.randint(21, 49), r.randint(100, 250)), (r.choice([20, 50]), r.choice([10, 100]))]),
                     erreurs=[('f=lambda z,d: "rouge" if d<10 and z>50 else "orange" if z>20 and d<100 else "verte"\nprint(f(«a»,«b»), f(«c»,«d»), f(«e»,«g»), f(«h»,«i»))', 'Pour le niveau rouge, une seule des deux conditions suffit : `or`, et non `and`.'), ('f=lambda z,d: "rouge" if d<10 or z>50 else "orange" if z>20 or d<100 else "verte"\nprint(f(«a»,«b»), f(«c»,«d»), f(«e»,«g»), f(«h»,«i»))', 'Pour le niveau orange, il faut les deux conditions à la fois : `and`.')],
                     apres='Outils des TP 2 et 4 : conditions et fonctions.'),
            question('q3', 'Le message radio', '''<p>Un message arrive, brouillé par des points, des `~` et des `?`. Ne gardez que les <b>lettres et les chiffres</b>, et affichez le texte obtenu : il donne le lieu et l’heure du rendez-vous.</p>''',
                     'message = "«!m»"\ntexte = ""\nfor c in message:\n    if c != "." and c != "~" and c != "?":\n        texte = texte + c\nprint(texte)',
                     ['Parcourez le message caractère par caractère, et construisez un nouveau texte (TP 5).', 'Le test peut s’écrire avec trois comparaisons reliées par `and`, ou avec `c not in ".~?"`.', 'Erreur classique : relier les trois comparaisons par `or`. La condition serait toujours vraie.'],
                     depart='message = "«!m»"\n', min=5, format='Un mot suivi d’un nombre, collés', donnees=radio,
                     erreurs=[('print("«!m»")', 'Rien n’a été retiré : vous avez sans doute utilisé `or` au lieu de `and`.'), ('print("".join(c for c in "«!m»" if c.isalpha()))', 'Le lieu est juste, mais il manque l’heure : gardez aussi les chiffres.')],
                     apres='Outil du TP 5 : parcourir un texte. `c.isalnum()` vaut `True` pour une lettre ou un chiffre, ce qui simplifie le test.'),
        ]),
        dict(t='Minuit : la menace', blocs=[
            question('q4', 'La contamination', '''<p>Il y a «z» zombies à minuit. Chaque heure, leur nombre est multiplié par «k», mais l’armée en élimine ensuite «e». La ville compte «h» habitants.</p><p>Au bout de <b>combien d’heures</b> le nombre de zombies atteint-il ou dépasse-t-il ce nombre ? Affichez le nombre d’heures, puis le nombre de zombies à ce moment.</p>''',
                     'zombies = «z»\nheures = 0\nwhile zombies < «h»:\n    zombies = zombies * «k» - «e»\n    heures = heures + 1\nprint(heures, zombies)',
                     ['On ne connaît pas le nombre de tours : c’est un `while`.', 'On continue <b>tant que</b> `zombies < «h»`. À chaque tour, on met à jour les zombies et les heures.', 'Erreur classique : écrire la condition d’arrêt, `zombies >= «h»`, au lieu de la condition pour continuer.'],
                     min=5, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: dict(z=r.randint(40, 80), k=r.randint(2, 4), e=r.randint(5, 18), h=r.randrange(20000, 90000, 1000)),
                     erreurs=[('print(0, «z»)', 'La boucle n’a fait aucun tour : la condition est à l’envers.'), ('z=«z»\nn=0\nwhile z<«h»:\n    z=(z-«e»)*«k»\n    n+=1\nprint(n, z)', 'L’ordre compte : on multiplie d’abord, puis l’armée élimine «e» zombies.')],
                     apres='Outil du TP 3 : la boucle `while`. C’est le même modèle que la propagation d’une rumeur sur un réseau social.'),
            question('q5', 'Le zombie le plus proche', '''<p>Un capteur donne la distance de chaque zombie, en mètres. Affichez la <b>plus petite distance</b>, puis le <b>nombre</b> de zombies à moins de «s» mètres. N’utilisez ni `min` ni `count`.</p>''',
                     'distances = «l»\nproche = distances[0]\nnb = 0\nfor d in distances:\n    if d < proche:\n        proche = d\n    if d < «s»:\n        nb = nb + 1\nprint(proche, nb)',
                     ['Un seul parcours suffit, avec un « champion provisoire » et un compteur.', 'Partez de `proche = distances[0]`. Dans la boucle, écrivez deux `if` séparés.', 'Erreur classique : partir de `proche = 0`. Aucune distance n’est plus petite que 0.'],
                     depart='distances = «l»\n', min=6, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: (lambda s: dict(s=s, l=(lambda a: (r.shuffle(a), a)[1])([s] + r.sample(range(6, s), r.randint(3, 5)) + r.sample(range(s + 1, 300), r.randint(5, 7)))))(r.choice([40, 50, 60])),
                     erreurs=[('print(0, sum(d < «s» for d in «l»))', 'Vous êtes sans doute parti de `proche = 0`. Partez de la première distance de la liste.'), ('print(min(«l»), sum(d <= «s» for d in «l»))', '« À moins de «s» mètres » : un zombie à exactement «s» mètres ne compte pas.'), ('print(max(«l»), sum(d < «s» for d in «l»))', 'C’est le zombie le plus éloigné : vérifiez le sens de la comparaison.')],
                     apres='Outils des TP 3 et 5 : parcours de liste, minimum et comptage.'),
            question('q6', 'Qui monte la garde ?', '''<p>`noms[i]` a pour énergie `energies[i]`. Seuls ceux qui ont <b>au moins «s»</b> points d’énergie peuvent monter la garde.</p><p>Construisez la liste de leurs noms, dans l’ordre, et affichez-la.</p>''',
                     'noms = «noms»\nenergies = «energies»\ngarde = []\nfor i in range(len(noms)):\n    if energies[i] >= «s»:\n        garde.append(noms[i])\nprint(garde)',
                     ['Il faut la position pour passer d’une liste à l’autre : parcourez avec `range(len(noms))`.', 'Testez `energies[i]`, et ajoutez `noms[i]` avec `append`.', 'Erreur classique : ajouter `i` ou `energies[i]` au lieu du nom.'],
                     depart='noms = «noms»\nenergies = «energies»\n', min=6, format='La liste affichée, avec ou sans les crochets', donnees=groupe,
                     erreurs=[('print([n for n, e in zip(«noms», «energies») if e > «s»])', '« Au moins «s» » : celui qui a exactement «s» points monte aussi la garde.'), ('print([e for e in «energies» if e >= «s»])', 'Vous avez ajouté les énergies. On veut les noms.'), ('print([i for i, e in enumerate(«energies») if e >= «s»])', 'Vous avez ajouté les indices. Utilisez-les pour lire les noms : `noms[i]`.')],
                     apres='Outil du TP 5 : deux listes parallèles et un filtre.'),
        ]),
        dict(t='5 h : tenir bon', intro='Un dernier grand problème. Il utilise tout. Avancez étape par étape, et affichez les valeurs à chaque tour pour vérifier.', blocs=[
            question('q7', 'Les munitions', '''<p>Les «n» barricades sont numérotées de 1 à «n». La barricade numéro i demande «a» × i planches. Une barricade sur trois (les numéros divisibles par 3) est renforcée, et demande «r» planches <b>de plus</b>.</p><p>Écrivez la fonction `planches(n)` qui renvoie le total pour n barricades, et affichez `planches(«n»)`.</p>''',
                     'def planches(n):\n    total = 0\n    for i in range(1, n + 1):\n        total = total + «a» * i\n        if i % 3 == 0:\n            total = total + «r»\n    return total\n\nprint(planches(«n»))',
                     ['Le nombre de tours est connu : une boucle `for` avec un accumulateur, dans une fonction.', 'Les numéros vont de 1 à n : `range(1, n + 1)`. Le test de divisibilité est `i % 3 == 0`.', 'Erreur classique : écrire `range(n)`. La dernière barricade serait oubliée.'],
                     min=6, donnees=lambda r: dict(a=r.randint(2, 7), r=r.randint(5, 19), n=r.randint(20, 60)),
                     erreurs=[('print(sum(«a»*i + («r» if i%3==0 else 0) for i in range(1, «n»)))', 'Il manque la dernière barricade : `range(1, n)` s’arrête à n − 1.'), ('print(sum(«a»*i for i in range(1, «n»+1)))', 'Vous avez oublié les renforts des barricades divisibles par 3.'), ('print(sum(«r» if i%3==0 else «a»*i for i in range(1, «n»+1)))', 'Les renforts s’<b>ajoutent</b> aux planches habituelles : ils ne les remplacent pas.')],
                     apres='Outils des TP 2, 3 et 4 : fonction, boucle et condition.'),
            question('q8', 'La dernière vague', '''<p>L’assaut final ! Situation au départ : «z» zombies, une barricade de «b» points de solidité et «m» munitions.</p><p>À chaque minute, dans cet ordre :</p>
<ol><li>vous tirez «p» munitions, ou <b>toutes celles qui restent</b> s’il y en a moins. Chaque munition élimine un zombie (le nombre de zombies ne descend pas sous 0) ;</li><li>s’il reste des zombies, la barricade perd 1 point par groupe de «a» zombies (`zombies // «a»`) ;</li><li>quand les munitions sont épuisées, le groupe se défend à la main et élimine 2 zombies de plus par minute, après l’attaque de la barricade.</li></ol>
<p>La simulation s’arrête quand il n’y a plus de zombies, ou quand la barricade est à 0 ou moins. Affichez le nombre de minutes, puis les zombies restants, puis la solidité de la barricade (sans la ramener à 0 si elle est négative).</p>''',
                     '''zombies = «z»
barricade = «b»
munitions = «m»
minutes = 0
while zombies > 0 and barricade > 0:
    minutes = minutes + 1
    # 1. les tirs
    tirs = «p»
    if munitions < tirs:
        tirs = munitions
    munitions = munitions - tirs
    zombies = zombies - tirs
    if zombies < 0:
        zombies = 0
    # 2. la barricade
    barricade = barricade - zombies // «a»
    # 3. la défense à la main
    if munitions == 0:
        zombies = zombies - 2
        if zombies < 0:
            zombies = 0
print(minutes, zombies, barricade)''',
                     ['On continue tant qu’il reste des zombies <b>et</b> que la barricade tient : `while zombies > 0 and barricade > 0:`.', 'Calculez d’abord le nombre de tirs : «p», ou `munitions` s’il y en a moins. Retirez-le ensuite des munitions et des zombies.', 'Erreur classique : respecter les règles, mais pas l’ordre. Affichez `minutes, zombies, barricade, munitions` à la fin de chaque tour, et vérifiez les deux premières minutes à la main.'],
                     depart='zombies = «z»\nbarricade = «b»\nmunitions = «m»\nminutes = 0\nwhile ... :\n    minutes = minutes + 1\n    # 1. les tirs\n\n    # 2. la barricade\n\n    # 3. la défense à la main\n\nprint(minutes, zombies, barricade)', bug=True, min=14, format='Trois nombres, séparés par des espaces', donnees=nuit,
                     erreurs=[('z,b,m,t=«z»,«b»,«m»,0\nwhile z>0 and b>0:\n    t+=1\n    z=max(0,z-«p»)\n    b-=z//«a»\nprint(t,z,b)', 'Vos munitions semblent infinies. Il faut les diminuer, et ne jamais tirer plus que ce qui reste.'), ('z,b,m,t=«z»,«b»,«m»,0\nwhile z>0 and b>0 and t<500:\n    t+=1\n    k=min(m,«p»)\n    b-=z//«a»\n    m-=k\n    z=max(0,z-k)\n    if m==0: z=max(0,z-2)\nprint(t,z,b)', 'Vous avez attaqué la barricade avant de tirer. Respectez l’ordre des étapes.'), ('z,b,m,t=«z»,«b»,«m»,0\nwhile z>0 and b>0:\n    t+=1\n    k=min(m,«p»)\n    m-=k\n    z=max(0,z-k)\n    if m==0: z=max(0,z-2)\n    b-=z//«a»\nprint(t,z,b)', 'La défense à la main vient après l’attaque de la barricade, et non avant.')],
                     apres='Le jour se lève. Vous venez d’écrire une <b>simulation</b> : la même méthode sert à prévoir la météo, une épidémie ou le trafic routier.'),
        ]),
        dict(t='Le laboratoire secret', plus=True, blocs=[
            lecon('Le dictionnaire', '<p>Un <b>dictionnaire</b> range des valeurs sous des <b>clés</b>, et non sous des numéros. On le retrouvera dans les TP suivants.</p>',
                  'stock = {"eau": 12, "pansements": 5}\nstock["eau"] = stock["eau"] - 2\nstock["piles"] = 8\nprint(stock["eau"], "piles" in stock)\nfor cle in stock:\n    print(cle, stock[cle])', '10 True\neau 10\npansements 5\npiles 8'),
            question('q9', '★ Le recensement', '''<p>Un guetteur note chaque créature vue. Comptez-les avec un dictionnaire, puis affichez le nombre de `"marcheur"`, de `"coureur"` et de `"hurleur"`, dans cet ordre.</p>''',
                     'vues = «l»\nnombre = {}\nfor v in vues:\n    if v in nombre:\n        nombre[v] = nombre[v] + 1\n    else:\n        nombre[v] = 1\nprint(nombre["marcheur"], nombre["coureur"], nombre["hurleur"])',
                     ['Partez d’un dictionnaire vide, `{}`, et parcourez la liste.', 'Si la clé existe déjà, ajoutez 1. Sinon, créez-la avec la valeur 1.', 'Erreur classique : faire `nombre[v] = nombre[v] + 1` pour une clé qui n’existe pas encore. Python signale une `KeyError`.'],
                     depart='vues = «l»\nnombre = {}\n# À compléter\n\nprint(nombre["marcheur"], nombre["coureur"], nombre["hurleur"])', min=6, format='Trois nombres, séparés par des espaces',
                     donnees=lambda r: dict(l=(lambda a: (r.shuffle(a), a)[1])(['marcheur'] * r.randint(5, 9) + ['coureur'] * r.randint(3, 6) + ['hurleur'] * r.randint(1, 4))),
                     erreurs=[('print(1, 1, 1)', 'Les compteurs sont remis à 1 à chaque fois. Testez d’abord si la clé existe déjà.')],
                     apres='Retrouver une valeur par sa clé est presque immédiat, même avec un million d’entrées.'),
            question('q10', '★ Les zones sûres', '''<p>Voici le plan du quartier : `Z` est un zombie, `#` un mur, `.` une case libre. Combien de cases <b>libres</b> n’ont <b>aucun zombie</b> parmi leurs voisines directes (haut, bas, gauche, droite) ?</p><p>Attention aux bords du plan : une case en dehors du plan n’existe pas.</p>''',
                     '''plan = «plan»

def zombie(i, j):
    if i < 0 or i >= len(plan) or j < 0 or j >= len(plan[0]):
        return False
    return plan[i][j] == "Z"

nb = 0
for i in range(len(plan)):
    for j in range(len(plan[0])):
        if plan[i][j] == "." and not (zombie(i-1, j) or zombie(i+1, j) or zombie(i, j-1) or zombie(i, j+1)):
            nb = nb + 1
print(nb)''',
                     ['Écrivez une fonction `zombie(i, j)` qui renvoie `False` si la case est en dehors du plan.', 'Puis deux boucles imbriquées, et un test sur la case et ses quatre voisines.', 'Erreur classique : oublier les bords. `plan[-1]` ne provoque pas d’erreur, mais lit la <b>dernière</b> ligne.'],
                     depart='plan = «!aff»\n\ndef zombie(i, j):\n    """Renvoie True si la case (i, j) existe et contient un zombie."""\n    # À compléter\n    ...\n\n# À compléter\n', min=10, donnees=plan,
                     erreurs=[('print(sum(l.count(".") for l in «plan»))', 'Vous avez compté toutes les cases libres, sans regarder les voisines.'), ('p=«plan»\nL=len(p)\nC=len(p[0])\nprint(sum(1 for i in range(L) for j in range(C) if p[i][j]=="." and not any(p[(i+a)%L][(j+b)%C]=="Z" for a,b in ((1,0),(-1,0),(0,1),(0,-1)))))', 'Attention aux bords : un indice négatif lit l’autre côté du plan.')],
                     apres='Les jeux de stratégie, les filtres d’images et les simulations d’épidémies reposent sur ce parcours des voisins.'),
            question('q11', '★ Une classe Zombie', '''<p>Une <b>classe</b> décrit un type d’objet : ses données (les <b>attributs</b>) et ses actions (les <b>méthodes</b>). `self` désigne l’objet concerné.</p>
<pre>class Zombie:
    def __init__(self, vie):
        self.vie = vie

    def subir(self, degats):
        self.vie = self.vie - degats</pre>
<p>Ajoutez la méthode `manger(self)`, qui <b>double</b> la vie du zombie puis lui ajoute «g». Créez un zombie de «v» points de vie. Il mange, subit «d» dégâts, mange encore, puis subit «e» dégâts. Affichez sa vie.</p>''',
                     '''class Zombie:
    def __init__(self, vie):
        self.vie = vie

    def subir(self, degats):
        self.vie = self.vie - degats

    def manger(self):
        self.vie = 2 * self.vie + «g»

z = Zombie(«v»)
z.manger()
z.subir(«d»)
z.manger()
z.subir(«e»)
print(z.vie)''',
                     ['On crée l’objet avec `z = Zombie(«v»)`, et on appelle une méthode avec `z.manger()`.', 'La méthode modifie `self.vie`. Elle n’a pas besoin de `return`.', 'Erreur classique : écrire `vie` au lieu de `self.vie`. Ce serait une variable locale, qui disparaît.'],
                     depart='class Zombie:\n    def __init__(self, vie):\n        self.vie = vie\n\n    def subir(self, degats):\n        self.vie = self.vie - degats\n\n    # À compléter : la méthode manger\n\nz = Zombie(«v»)\n# À compléter\nprint(z.vie)', min=7,
                     donnees=lambda r: dict(v=r.randint(20, 60), g=r.randint(3, 15), d=r.randint(8, 29), e=r.randint(8, 39)),
                     erreurs=[('print(«v» - «d» - «e»)', 'Le zombie n’a pas mangé : vérifiez que `manger` modifie bien `self.vie`, et que vous l’appelez avec des parenthèses.'), ('print(2 * (2 * «v» - «d») - «e»)', 'Vous avez oublié d’ajouter «g» après avoir doublé la vie.')],
                     apres='C’est la <b>programmation orientée objet</b>. Vous utilisez déjà des objets : `liste.append(x)` est un appel de méthode.'),
            question('q12', '★ Trop de poignées de main', '''<p>Pour repérer les contacts, un programme compare <b>chaque zombie avec chaque autre</b>, une seule fois par paire :</p><pre>for i in range(n):
    for j in range(i + 1, n):
        # une comparaison</pre><p>Combien de comparaisons faut-il pour n = «n» ? Et pour n = «m», soit deux fois plus de zombies ?</p>''',
                     'def comparaisons(n):\n    nb = 0\n    for i in range(n):\n        for j in range(i + 1, n):\n            nb = nb + 1\n    return nb\n\nprint(comparaisons(«n»), comparaisons(«m»))',
                     ['Ajoutez un compteur dans la boucle intérieure.', 'Placez le tout dans une fonction de paramètre n, et appelez-la deux fois. La formule n × (n − 1) / 2 permet de vérifier.', 'Erreur classique : compter n × n. Chaque paire serait comptée deux fois, et chaque zombie comparé à lui-même.'],
                     min=5, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: (lambda n: dict(n=n, m=2 * n))(r.randint(60, 400)),
                     erreurs=[('print(«n»**2, «m»**2)', 'Chaque paire est comptée deux fois. Vérifiez le départ de la boucle intérieure : `i + 1`.'), ('print(«n»*(«n»-1), «m»*(«m»-1))', 'Chaque paire est comptée deux fois.')],
                     apres='Deux fois plus de zombies demandent environ <b>quatre fois</b> plus de travail. La complexité est <b>quadratique</b>. Pour un million de zombies, il faudra une meilleure idée.'),
        ]),
    ],
    cours=[
        cours('vars', 'Variables et calculs (TP 1)', '''<pre>vie = 50
vie = vie - 8            # on remplace l’ancienne valeur
print(17 // 5, 17 % 5)   # quotient 3, reste 2
print(f"Il reste {vie} points")</pre><ul><li>`int("12")` transforme un texte en nombre, `str(12)` fait l’inverse.</li></ul>'''),
        cours('cond', 'Conditions (TP 2)', '''<pre>if distance &lt; 10 or zombies &gt; 50:
    niveau = "rouge"
elif zombies &gt; 20 and distance &lt; 100:
    niveau = "orange"
else:
    niveau = "verte"</pre><ul><li>`=` range une valeur, `==` compare.</li><li>Un seul bloc est exécuté : le premier dont la condition est vraie.</li></ul>'''),
        cours('boucles', 'Boucles (TP 3)', '''<pre>total = 0
for i in range(1, 11):       # de 1 à 10
    total = total + i

while zombies &lt; 1000:        # tant que
    zombies = zombies * 2</pre><ul><li>`for` quand le nombre de tours est connu, `while` sinon.</li><li>Dans un `while`, quelque chose doit changer à chaque tour.</li></ul>'''),
        cours('fonctions', 'Fonctions (TP 4)', '''<pre>def planches(n):
    return 4 * n + 3

print(planches(10))</pre><ul><li>`return` donne le résultat au programme, `print` le montre à l’écran.</li></ul>'''),
        cours('listes', 'Listes et textes (TP 5)', '''<pre>garde = []
for i in range(len(noms)):
    if energies[i] &gt;= 50:
        garde.append(noms[i])</pre><ul><li>Le premier indice est 0, le dernier est `len(liste) - 1`.</li><li>Un texte se parcourt comme une liste, mais ne se modifie pas.</li></ul>'''),
        cours('methode', 'Méthode pour un long problème', '''<ol><li>Lister ce qu’il faut <b>retenir</b> : ce sont les variables.</li><li>Écrire les étapes d’un tour en français, dans des commentaires.</li><li>Traduire une étape, tester, puis passer à la suivante.</li><li>Afficher les variables à chaque tour, et vérifier les premiers à la main.</li></ol><div class="retain"><b>À retenir.</b> Si le résultat est faux, ne réécrivez pas tout : cherchez le <b>premier</b> tour où une valeur est inattendue.</div>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Dictionnaire</b> : `d["eau"] = 12`, `"eau" in d`, `for cle in d`.</li><li><b>Classe</b> : attributs (`self.vie`) et méthodes (`z.manger()`).</li><li><b>Complexité quadratique</b> : deux boucles imbriquées sur n éléments. Doubler n multiplie le temps par 4.</li></ul>'''),
    ],
    quiz=[
        quiz('Vous devez répéter une action jusqu’à ce que la barricade cède. Quel outil ?', ['`for`', '`while`', '`if`', 'Une liste'], 1, 'Le nombre de tours est inconnu : `while`.'),
        quiz('Que vaut `29 % 6` ?', ['4', '5', '4,83', '6'], 1, '29 = 4 × 6 + 5.'),
        quiz('Pour accepter tout caractère sauf `.` et `~`, quelle condition faut-il ?', ['`c != "." or c != "~"`', '`c != "." and c != "~"`', '`c == "." and c == "~"`', '`not c`'], 1, 'Il faut que les deux comparaisons soient vraies. Avec `or`, la condition serait toujours vraie.'),
        quiz('Quels nombres parcourt `range(1, 5)` ?', ['1, 2, 3, 4', '1, 2, 3, 4, 5', '0, 1, 2, 3, 4', '5 fois le nombre 1'], 0, 'La fin n’est jamais comprise.'),
        quiz('`def f(x): print(x + 1)`. Que vaut `y` après `y = f(4)` ?', ['5', '4', '`None`', 'Une erreur'], 2, 'La fonction affiche 5 mais ne renvoie rien.'),
        quiz('`noms` et `energies` vont ensemble. Comment trouver l’énergie de `noms[3]` ?', ['`energies[noms]`', '`energies[3]`', '`energies[4]`', '`noms[3][3]`'], 1, 'Même indice dans les deux listes.'),
        quiz('`total = 0` est écrit <b>dans</b> la boucle. Que se passe-t-il ?', ['Rien de grave', 'Le total repart de 0 à chaque tour', 'Python signale une erreur', 'La boucle est infinie'], 1, 'L’initialisation se place avant la boucle.'),
        quiz('Votre simulation donne un résultat faux. Quelle est la meilleure première étape ?', ['Tout effacer', 'Afficher les variables à chaque tour et vérifier les premiers à la main', 'Changer les nombres au hasard', 'Ajouter des `if`'], 1, 'On cherche le premier tour où une valeur est inattendue.'),
        quiz('★ Deux boucles imbriquées parcourent n éléments chacune. Si n double, le temps est multiplié par environ…', ['2', '4', '8', 'il ne change pas'], 1, '(2n)² = 4n² : la complexité est quadratique.'),
    ])
