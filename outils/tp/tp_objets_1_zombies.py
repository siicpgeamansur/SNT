from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Un refuge équipé d’une antenne, d’un projecteur et d’un panneau solaire, face à des zombies">' + ciel('#27304f', '#7d6b8f') + '''
<circle cx="120" cy="42" r="22" fill="#f3ecd0"/><path d="M0 132q240-14 480-4t480-4v46H0z" fill="#3c4a38"/>
<path d="M300 76l-240 20v44l250-40z" fill="#ffe98a" opacity=".45"/>
<g><path d="M318 138V84h190v54z" fill="#8d9aa6"/><path d="M304 88l30-32h158l30 32z" fill="#5b6773"/><path d="M350 138v-36h34v36z" fill="#3b4650"/><path d="M410 100h30v20h-30zM456 100h30v20h-30z" fill="#ffe27a"/><path d="M300 66l20 6v14l-20 4z" fill="#333c45"/><path d="M420 46l56-14 10 22-56 14z" fill="#2c5f9e" stroke="#dfe7ee" stroke-width="2"/><path d="M438 42l10 22M456 37l10 22" stroke="#dfe7ee" stroke-width="2"/><path d="M350 56V22" stroke="#dfe7ee" stroke-width="4"/><circle cx="350" cy="20" r="5" fill="#ff5a4d"/><path d="M334 30q-8-12 0-22M366 30q8-12 0-22M324 36q-14-18 0-34M376 36q14-18 0-34" fill="none" stroke="#ff9b8f" stroke-width="3" stroke-linecap="round"/></g>
<g fill="none" stroke="#c9ced6" stroke-width="4"><path d="M560 140V98M600 140V98M640 140V98M680 140V98M552 108h136M552 124h136"/></g>
<g><path d="M736 142v-36q14-12 28 0v36z" fill="#4c6b8a"/><circle cx="750" cy="88" r="14" fill="#9fc07f"/><path d="M738 110l-26-4M738 118l-26 2" stroke="#9fc07f" stroke-width="7" stroke-linecap="round"/><circle cx="745" cy="86" r="3" fill="#fff"/><circle cx="756" cy="86" r="3" fill="#fff"/><path d="M744 95h11" stroke="#35512a" stroke-width="2.5"/><path d="M820 142v-40q15-12 30 0v40z" fill="#7a4b52"/><circle cx="835" cy="84" r="15" fill="#86ad6a"/><path d="M822 108l-28-8M822 118l-28 0" stroke="#86ad6a" stroke-width="7" stroke-linecap="round"/><circle cx="829" cy="82" r="3" fill="#fff"/><circle cx="841" cy="82" r="3" fill="#fff"/><path d="M828 92q7-5 13 0" stroke="#35512a" stroke-width="2.5" fill="none"/><path d="M900 142v-34q13-10 26 0v34z" fill="#55704c"/><circle cx="913" cy="92" r="13" fill="#9fc07f"/><path d="M902 114l-24-2" stroke="#9fc07f" stroke-width="6" stroke-linecap="round"/><circle cx="908" cy="90" r="2.6" fill="#fff"/><circle cx="918" cy="90" r="2.6" fill="#fff"/></g></svg>'''

def d1(r): return dict(l=[r.randint(5, 30) for _ in range(6)], s=r.randint(14, 20))
def d2(r): return dict(l=[r.randint(100, 900) for _ in range(6)], a=r.choice([80, 100, 120, 165]), b=r.choice([20, 30, 40, 50]))
def d3(r):
    while True:
        l = [r.randint(30, 99) for _ in range(14)]; s = r.randint(65, 85); k = [i for i, v in enumerate(l) if v > s]
        if k and 2 <= k[0] and 2 <= len(k) <= 8: return dict(l=l, s=s)
def lampe(l, d, reset=True):
    r = n = 0
    for p in l:
        if p and (reset or r == 0): r = d
        if r > 0: n += 1; r -= 1
    return n
def d4(r):
    while True:
        l = [int(r.random() < .2) for _ in range(30)]; d = r.randint(3, 6)
        if sum(l) > 3 and lampe(l, d) != lampe(l, d, False) and lampe(l, d) < 28: return dict(l=l, d=d)
def d5(r):
    while True:
        a = r.randint(15, 18); b = a + r.randint(2, 4); t = b; l = []
        for _ in range(20): t = max(10, min(26, t + r.choice([-3, -2, -1, 1, 2, 3]))); l.append(t)
        e = False; n = c = 0
        for v in l:
            o = e; e = True if v < a else False if v > b else e; n += e; c += e != o
        if c > 2 and n != sum(v < a for v in l): return dict(l=l, a=a, b=b)
def d6(r):
    while True:
        k = r.randint(3, 4); l = [int(r.random() < .55) for _ in range(24)]; s = ''.join(map(str, l)); i = s.find('1' * k)
        if i > 6: return dict(l=l, k=k)
def d7(r):
    return dict(t=r.randint(8, 16), e=r.randint(-5, 8), c=r.randint(18, 22), g=r.choice([1, 1.5, 2]), p=r.choice([.02, .04, .05]), n=r.choice([60, 90, 120]))
def d8(r):
    while True:
        C = r.choice([1200, 2000, 2400, 3000]); a = r.choice([20, 40, 60, 80]); k = r.choice([5, 10, 20, 30]); v = r.choice([.01, .05, .1]); c = (k * a + (3600 - k) * v) / 3600; d = C / c / 24
        if .05 < d % 1 < .95 and d > 10: return dict(C=C, a=a, k=k, v=v)
def d9(r):
    while True:
        l = [r.randint(20, 40) for _ in range(12)]; i = r.randint(2, 9); l[i] = r.randint(85, 99)
        return dict(l=l, k=3)
def d10(r):
    l = [r.randint(-4, 9) for _ in range(12)]; return dict(l=l, m=r.randint(20, 40), x=r.randint(60, 80), v=[r.randint(-25, 30) for _ in range(8)])
def d11(r):
    c = [r.randint(1, 9) for _ in range(3)]; l = []
    while len(l) < 12: l += r.choice([c, c[:2], [c[0]], [r.randint(1, 9)], [c[0], c[0]]])
    l += c; e = 0; n = 0
    return dict(c=c, l=l)
def d12(r):
    return dict(t=r.randint(8, 14), e=r.randint(-5, 5), c=r.randint(18, 22), k=r.choice([.2, .3, .4, .5]), p=r.choice([.05, .1]), i=r.choice([.01, .02]))

TP = dict(
    numero=1, label='TP Objets connectés 1', titre='Le refuge automatique', univers='Attaque de zombies', court='TPO1',
    desc='TP de Python en ligne pour la seconde, dans un univers de zombies : capteurs, actionneurs, états et régulation d’un système embarqué, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Votre groupe a tenu jusqu’à l’aube. Mais on ne peut pas monter la garde toutes les nuits ! Il faut <b>automatiser</b> le refuge : une alarme, un projecteur, un chauffage. Chacun suit le même schéma : des <b>capteurs</b> mesurent, un <b>programme</b> décide, des <b>actionneurs</b> agissent. Les notions viennent de l’atelier <a href="activite_snt_objets_connectes.html">Objets connectés</a>.</p>',
    notions=['Simuler un programme qui tourne <b>en boucle</b>', 'Convertir la mesure d’un <b>capteur</b>', 'Mémoriser un <b>état</b> : variable booléenne, compte à rebours', 'Programmer une alarme, une minuterie, un thermostat', 'Estimer l’autonomie d’un objet'],
    acquis=['boucles', 'conditions avec `and`, `or`, `not`', 'fonctions', 'accumulateurs'],
    parties=[
        dict(t='Mesurer et décider', blocs=[
            lecon('La boucle d’un système embarqué', '<p>Un microcontrôleur répète sans fin : lire le capteur, décider, agir, attendre. Ici, nous <b>simulons</b> : les mesures sont déjà dans une liste, une par minute. Chaque tour de boucle représente une minute.</p>',
                  'mesures = [12, 25, 9]\nminute = 0\nfor m in mesures:\n    if m < 10:\n        print("minute", minute, ": danger")\n    minute = minute + 1', 'minute 2 : danger'),
            question('q1', 'Suivre le programme', '''<p>Le capteur mesure la distance du zombie le plus proche, en mètres. <b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'distances = «l»\nn = 0\ns = 0\nfor i in range(len(distances)):\n    if distances[i] < «s»:\n        n = n + 1\n        s = s + i\nprint(n, s)',
                     ['Notez les indices des mesures inférieures à «s». Le premier indice est 0.', 'n compte ces mesures, et s additionne leurs <b>indices</b>.', 'Erreur classique : additionner les distances au lieu des indices.'],
                     depart='distances = «l»\nn = 0\ns = 0\nfor i in range(len(distances)):\n    if distances[i] < «s»:\n        n = n + 1\n        s = s + i\nprint(n, s)', mode='tete', min=4, format='Deux nombres, séparés par une espace', donnees=d1,
                     erreurs=[('l = «l»\nk = [v for v in l if v < «s»]\nprint(len(k), sum(k))', 'Vous avez additionné les distances. s additionne les indices.'), ('l = «l»\nk = [i + 1 for i, v in enumerate(l) if v < «s»]\nprint(len(k), sum(k))', 'Les indices commencent à 0.')],
                     apres='Dans un vrai objet, cette boucle ne s’arrête jamais : `while True:`.'),
            question('q2', 'Du signal à la température', '''<p>Un capteur ne donne pas des degrés. Il donne un nombre de <b>0 à 1023</b>, proportionnel à une tension. Pour ce capteur :</p><p>température = mesure × «a» ÷ 1023 − «b»</p><p>Écrivez la fonction `temperature(m)`. Affichez la température la plus <b>basse</b>, puis la plus <b>haute</b>, de la liste de mesures, arrondies à une décimale.</p>''',
                     'mesures = «l»\n\ndef temperature(m):\n    return m * «a» / 1023 - «b»\n\nprint(round(temperature(min(mesures)), 1), round(temperature(max(mesures)), 1))',
                     ['Commencez par la fonction, et testez-la : `temperature(0)` doit donner −«b».', 'La température augmente avec la mesure : la plus basse correspond à `min(mesures)`.', 'Erreur classique : arrondir trop tôt, ou utiliser `//` au lieu de `/`.'],
                     depart='mesures = «l»\n\ndef temperature(m):\n    return ...\n\nprint(temperature(0), temperature(1023))\n# À compléter\n', bug=True, min=6, format='Deux nombres, séparés par une espace. Exemple : -3.2 21.7', donnees=d2,
                     erreurs=[('f = lambda m: m * «a» / 1023\nprint(round(f(min(«l»)), 1), round(f(max(«l»)), 1))', 'Vous avez oublié de soustraire «b».'), ('f = lambda m: round(float(m * «a» // 1023 - «b»), 1)\nprint(f(min(«l»)), f(max(«l»)))', 'La division entière perd de la précision : utilisez `/`.')],
                     apres='Ce nombre de 0 à 1023 vient d’une conversion sur 10 bits : 2¹⁰ = 1024 valeurs possibles.'),
            question('q3', 'L’alarme', '''<p>Un micro mesure le bruit, en décibels, chaque minute. L’alarme sonne quand le bruit <b>dépasse «s» dB</b>. Affichez le <b>numéro de la minute</b> de la première alarme (la première mesure est la minute 0), puis le nombre total de minutes d’alarme.</p>''',
                     'bruits = «l»\npremiere = -1\nnb = 0\nfor i in range(len(bruits)):\n    if bruits[i] > «s»:\n        nb = nb + 1\n        if premiere == -1:\n            premiere = i\nprint(premiere, nb)',
                     ['Parcourez la liste par indices, car la position compte.', 'Partez de `premiere = -1`, ce qui signifie « pas encore ». Ne changez cette variable que si elle vaut encore −1.', 'Erreur classique : remplacer `premiere` à chaque alarme. On obtiendrait la dernière.'],
                     depart='bruits = «l»\npremiere = -1     # -1 : pas encore d’alarme\nnb = 0\n# À compléter\n\nprint(premiere, nb)', min=6, format='Deux nombres, séparés par une espace', donnees=d3,
                     erreurs=[('k = [i for i, v in enumerate(«l») if v > «s»]\nprint(k[-1], len(k))', 'C’est la <b>dernière</b> alarme. Ne modifiez `premiere` qu’une fois.'), ('k = [i for i, v in enumerate(«l») if v > «s»]\nprint(k[0] + 1, len(k))', 'La première mesure est la minute 0.')],
                     apres='`premiere` est une variable d’<b>état</b> : elle garde en mémoire ce qui s’est déjà passé.'),
        ]),
        dict(t='Se souvenir', blocs=[
            lecon('Un état : allumé ou éteint', '<p>Un objet doit souvent se souvenir de sa situation. Une variable booléenne suffit : `True` pour allumé, `False` pour éteint. Elle change à certains moments, et <b>garde sa valeur</b> le reste du temps.</p>',
                  'ouvert = False\nfor bouton in [0, 1, 0, 0, 1, 0]:\n    if bouton == 1:\n        ouvert = not ouvert\n    print(ouvert, end=" ")', 'False True True True False False'),
            question('q4', 'Le projecteur', '''<p>Le détecteur de présence donne 1 ou 0 chaque minute. À chaque détection, le projecteur s’allume pour <b>«d» minutes</b>, celle de la détection comprise. Une nouvelle détection <b>relance</b> le compte à rebours.</p><p>Affichez le nombre de minutes pendant lesquelles le projecteur est allumé.</p>''',
                     'presence = «l»\nreste = 0\nallume = 0\nfor p in presence:\n    if p == 1:\n        reste = «d»\n    if reste > 0:\n        allume = allume + 1\n        reste = reste - 1\nprint(allume)',
                     ['Utilisez une variable `reste` : le nombre de minutes d’éclairage qui restent.', 'À chaque minute : si p vaut 1, `reste = «d»`. Ensuite, si `reste > 0`, comptez une minute et diminuez `reste`.', 'Erreur classique : écrire `reste = reste + «d»`. Les durées s’ajouteraient, au lieu de repartir de «d».'],
                     depart='presence = «l»\nreste = 0       # minutes d’éclairage restantes\nallume = 0\n# À compléter\n\nprint(allume)', min=8, donnees=d4,
                     erreurs=[('print(sum(«l»))', 'C’est le nombre de détections. Le projecteur reste allumé «d» minutes.'), ('r = n = 0\nfor p in «l»:\n    if p: r += «d»\n    if r > 0:\n        n += 1\n        r -= 1\nprint(n)', 'Les durées ne s’ajoutent pas : `reste` repart de «d».'), ('r = n = 0\nfor p in «l»:\n    if p and r == 0: r = «d»\n    if r > 0:\n        n += 1\n        r -= 1\nprint(n)', 'Une nouvelle détection doit relancer le compte à rebours, même si le projecteur est déjà allumé.')],
                     apres='Les lampadaires intelligents et les couloirs d’immeubles fonctionnent ainsi. L’économie d’énergie est considérable.'),
            question('q5', 'Le thermostat', '''<p>Si le chauffage s’allumait et s’éteignait autour d’une seule valeur, il changerait sans arrêt. On utilise donc deux seuils :</p><ul><li>en dessous de <b>«a» °C</b>, on allume ;</li><li>au-dessus de <b>«b» °C</b>, on éteint ;</li><li>entre les deux, on <b>ne change rien</b>.</li></ul><p>Le chauffage est éteint au départ. Affichez le nombre de minutes de chauffage, puis le nombre de <b>changements</b> d’état.</p>''',
                     'temperatures = «l»\nallume = False\nminutes = 0\nchangements = 0\nfor t in temperatures:\n    avant = allume\n    if t < «a»:\n        allume = True\n    if t > «b»:\n        allume = False\n    if allume != avant:\n        changements = changements + 1\n    if allume:\n        minutes = minutes + 1\nprint(minutes, changements)',
                     ['La variable `allume` garde sa valeur d’une minute à l’autre. Ne la remettez pas à `False` dans la boucle.', 'Gardez l’ancien état : `avant = allume`. Appliquez les deux règles, puis comparez.', 'Erreur classique : écrire `else: allume = False`. Entre les deux seuils, il ne faut rien changer.'],
                     depart='temperatures = «l»\nallume = False\nminutes = 0\nchangements = 0\nfor t in temperatures:\n    avant = allume\n    # À compléter\n\nprint(minutes, changements)', min=9, format='Deux nombres, séparés par une espace', donnees=d5,
                     erreurs=[('e = False\nn = c = 0\nfor t in «l»:\n    o = e\n    e = t < «a»\n    c += e != o\n    n += e\nprint(n, c)', 'Entre les deux seuils, le chauffage doit garder son état.')],
                     apres='Ce décalage entre les deux seuils s’appelle l’<b>hystérésis</b>. Votre réfrigérateur fait de même.'),
            question('q6', 'Fausses alertes', '''<p>Le détecteur de mouvement se déclenche parfois pour un chat. On ne sonne donc l’alarme qu’après <b>«k» détections de suite</b>.</p><p>Affichez le numéro de la minute où l’alarme sonne (la première mesure est la minute 0), puis le nombre total de détections jusqu’à cet instant, celui-ci <b>compris</b>.</p>''',
                     'mesures = «l»\nsuite = 0\ntotal = 0\ni = 0\nwhile suite < «k»:\n    if mesures[i] == 1:\n        suite = suite + 1\n        total = total + 1\n    else:\n        suite = 0\n    i = i + 1\nprint(i - 1, total)',
                     ['Deux compteurs : `suite`, qui retombe à 0 quand il n’y a rien, et `total`, qui ne redescend jamais.', 'Une boucle `while suite < «k»:` s’arrête au bon moment. Attention à la valeur de i à la sortie.', 'Erreur classique : oublier de remettre `suite` à 0. On compterait «k» détections au total, et non de suite.'],
                     depart='mesures = «l»\nsuite = 0      # détections consécutives\ntotal = 0\ni = 0\n# À compléter\n', min=8, format='Deux nombres, séparés par une espace', donnees=d6,
                     erreurs=[('l = «l»\nk = [i for i, v in enumerate(l) if v][«k» - 1]\nprint(k, sum(l[:k + 1]))', 'Vous avez compté «k» détections au total. Il les faut <b>de suite</b> : remettez `suite` à 0.'), ('l = «l»\ns = "".join(map(str, l))\nk = s.find("1" * «k») + «k»\nprint(k, sum(l[:k]))', 'Vous êtes une minute trop loin : i a déjà augmenté à la sortie de la boucle.')],
                     apres='C’est un compromis : plus «k» est grand, moins il y a de fausses alertes, mais plus l’alarme sonne tard.'),
        ]),
        dict(t='Tenir l’hiver', blocs=[
            question('q7', 'La boucle complète', '''<p>Cette fois, le chauffage <b>agit</b> sur la température. Au départ, il fait «t» °C dedans, et toujours «e» °C dehors. À chaque minute, dans cet ordre :</p><ol><li>si la température est inférieure à «c», le chauffage fonctionne pendant cette minute : on ajoute <b>«g»</b> degré(s) ;</li><li>le refuge perd de la chaleur : on retire <b>«p» × (température − («e»))</b>.</li></ol><p>Affichez la température après <b>«n» minutes</b>, arrondie à une décimale, puis le nombre de minutes de chauffage.</p>''',
                     't = «t»\nminutes = 0\nfor i in range(«n»):\n    if t < «c»:\n        t = t + «g»\n        minutes = minutes + 1\n    t = t - «p» * (t - «e»)\nprint(round(t, 1), minutes)',
                     ['Une boucle `for` de «n» tours. La température est une variable qui évolue à chaque tour.', 'L’ordre compte : d’abord le chauffage, puis la perte, calculée avec la <b>nouvelle</b> température.', 'Erreur classique : placer la perte dans le `if`. Le refuge perd de la chaleur même sans chauffage.'],
                     depart='t = «t»\nminutes = 0\nfor i in range(«n»):\n    # À compléter\n    ...\nprint(round(t, 1), minutes)', min=8, format='Deux nombres, séparés par une espace. Exemple : 19.3 45', donnees=d7,
                     erreurs=[('t = «t»\nm = 0\nfor i in range(«n»):\n    p = «p» * (t - «e»)\n    if t < «c»:\n        t += «g»\n        m += 1\n    t -= p\nprint(round(t, 1), m)', 'Calculez la perte <b>après</b> le chauffage, avec la nouvelle température.'), ('t = «t»\nm = 0\nfor i in range(«n»):\n    if t < «c»:\n        t += «g»\n        m += 1\n        t -= «p» * (t - «e»)\nprint(round(t, 1), m)', 'Le refuge perd de la chaleur à <b>chaque</b> minute, même sans chauffage.')],
                     apres='L’action modifie la mesure, qui modifie l’action : c’est une <b>boucle de rétroaction</b>. Mieux isoler, c’est diminuer le coefficient «p».'),
            question('q8', 'Combien de jours sur pile ?', '''<p>Un détecteur fonctionne sur une pile de <b>«C» mAh</b>. Chaque heure, il est <b>actif</b> pendant «k» secondes et consomme alors «a» mA. Le reste du temps, il est en <b>veille</b>, et ne consomme que «v» mA.</p><p>Calculez la consommation <b>moyenne</b>, en mA. La durée de vie, en heures, est la capacité divisée par cette moyenne. Affichez le nombre de <b>jours</b> complets avec veille, puis <b>sans</b> veille (toujours actif). Utilisez `int(…)` pour garder la partie entière.</p>''',
                     'moyenne = («k» * «a» + (3600 - «k») * «v») / 3600\navec = «C» / moyenne / 24\nsans = «C» / «a» / 24\nprint(int(avec), int(sans))',
                     ['Une heure compte 3 600 secondes : «k» en activité, le reste en veille.', 'Moyenne = (durée active × consommation active + durée de veille × consommation de veille) ÷ 3600.', 'Erreur classique : faire la moyenne simple de «a» et «v». Les durées sont très différentes.'],
                     depart='# Consommation moyenne sur une heure, en mA\nmoyenne = ...\n\n# À compléter\n', bug=True, min=9, format='Deux nombres, séparés par une espace', donnees=d8,
                     erreurs=[('print(int(«C» / ((«a» + «v») / 2) / 24), int(«C» / «a» / 24))', 'Il faut tenir compte des durées : l’objet est presque toujours en veille.'), ('m = («k» * «a» + (3600 - «k») * «v») / 3600\nprint(int(«C» / m), int(«C» / «a»))', 'Ce sont des heures. Divisez par 24.')],
                     apres='Sans veille, la pile ne dure que quelques jours au mieux. C’est pourquoi un objet connecté dort presque tout le temps.'),
        ]),
        dict(t='L’atelier de l’ingénieure', plus=True, blocs=[
            question('q9', '★ Lisser une mesure', '''<p>Un capteur a parfois un raté. Au lieu de la mesure brute, on utilise la <b>moyenne des 3 dernières mesures</b>, avec `//`.</p><p>Affichez la liste de ces moyennes. La première se calcule à partir des indices 0, 1 et 2.</p>''',
                     'l = «l»\nres = []\nfor i in range(2, len(l)):\n    res.append((l[i - 2] + l[i - 1] + l[i]) // 3)\nprint(res)',
                     ['Il y a deux moyennes de moins que de mesures.', 'Faites aller i de 2 à la fin, et additionnez `l[i - 2]`, `l[i - 1]` et `l[i]`.', 'Erreur classique : commencer à i = 0. `l[-1]` et `l[-2]` désignent la fin de la liste.'],
                     depart='l = «l»\nres = []\n# À compléter\n\nprint(res)', min=5, format='La liste affichée, avec ou sans les crochets', donnees=d9,
                     erreurs=[('l = «l»\nprint([(l[i - 2] + l[i - 1] + l[i]) // 3 for i in range(len(l))])', 'Les deux premières valeurs utilisent la fin de la liste. Commencez à i = 2.')],
                     apres='C’est une <b>moyenne glissante</b>. Le pic est atténué, mais la réaction est un peu retardée.'),
            question('q10', '★ Fabriquer un objet', '''<p>Python permet de créer ses propres objets, avec une <b>classe</b>. Une classe regroupe des données (les <b>attributs</b>, notés `self.…`) et des fonctions (les <b>méthodes</b>).</p><p>Complétez la classe `Batterie`. Son niveau commence à «m», et doit toujours rester entre 0 et <b>«x»</b>. La méthode `charger(q)` ajoute q, qui peut être négatif. Affichez le niveau après toutes les charges de la liste.</p>''',
                     'class Batterie:\n    def __init__(self, niveau, maxi):\n        self.niveau = niveau\n        self.maxi = maxi\n\n    def charger(self, q):\n        self.niveau = self.niveau + q\n        if self.niveau > self.maxi:\n            self.niveau = self.maxi\n        if self.niveau < 0:\n            self.niveau = 0\n\nb = Batterie(«m», «x»)\nl = []\nfor q in «v»:\n    b.charger(q)\n    l.append(b.niveau)\nprint(l)',
                     ['Dans une méthode, le niveau s’écrit `self.niveau`.', 'Ajoutez q, puis corrigez si le niveau dépasse le maximum, ou s’il est négatif.', 'Erreur classique : oublier `self.`. On créerait une variable ordinaire, perdue à la fin de la méthode.'],
                     depart='class Batterie:\n    def __init__(self, niveau, maxi):\n        self.niveau = niveau\n        self.maxi = maxi\n\n    def charger(self, q):\n        # À compléter\n        ...\n\nb = Batterie(«m», «x»)\nl = []\nfor q in «v»:\n    b.charger(q)\n    l.append(b.niveau)\nprint(l)', min=8, format='La liste affichée, avec ou sans les crochets', donnees=d10,
                     erreurs=[('n = «m»\nl = []\nfor q in «v»:\n    n += q\n    l.append(n)\nprint(l)', 'Le niveau doit rester entre 0 et «x».')],
                     apres='Les listes et les textes sont aussi des objets : `liste.append(3)` est un appel de méthode.'),
            question('q11', '★ La serrure à code', '''<p>La porte s’ouvre si l’on tape le code <b>«c»</b> à la suite. La serrure a un <b>état</b> : le nombre de chiffres corrects déjà tapés. À chaque touche :</p><ul><li>si c’est le chiffre attendu, l’état augmente de 1 ;</li><li>sinon, l’état devient 1 si la touche est le premier chiffre du code, et 0 dans le cas contraire ;</li><li>à 3, la porte s’ouvre, et l’état revient à 0.</li></ul><p>Affichez le nombre d’ouvertures, puis le nombre d’erreurs (les fois où la touche n’était pas le chiffre attendu).</p>''',
                     'code = «c»\ntouches = «l»\netat = 0\nouvertures = 0\nerreurs = 0\nfor t in touches:\n    if t == code[etat]:\n        etat = etat + 1\n    else:\n        erreurs = erreurs + 1\n        if t == code[0]:\n            etat = 1\n        else:\n            etat = 0\n    if etat == 3:\n        ouvertures = ouvertures + 1\n        etat = 0\nprint(ouvertures, erreurs)',
                     ['Le chiffre attendu est `code[etat]`.', 'Traitez les trois règles dans l’ordre, pour chaque touche.', 'Erreur classique : oublier de remettre l’état à 0 après l’ouverture. `code[3]` n’existe pas.'],
                     depart='code = «c»\ntouches = «l»\netat = 0\nouvertures = 0\nerreurs = 0\n# À compléter\n\nprint(ouvertures, erreurs)', min=8, format='Deux nombres, séparés par une espace', donnees=d11,
                     apres='C’est un <b>automate</b> : un nombre fini d’états, et des règles pour passer de l’un à l’autre. Un feu tricolore ou un lave-linge se décrivent de la même façon.'),
            question('q12', '★ Un chauffage plus fin', '''<p>Au lieu de tout ou rien, on règle la puissance selon l’écart à la consigne «c» °C. À chaque minute :</p><ol><li>écart = «c» − t ;</li><li>somme = somme + écart ;</li><li>t = t + «k» × écart + «i» × somme − «p» × (t − («e»)), le tout calculé avec l’ancienne valeur de t.</li></ol><p>Au départ, t = «t» et somme = 0. Affichez la température après <b>10</b> minutes, puis après <b>200</b> minutes, arrondies à 2 décimales.</p>''',
                     't = «t»\nsomme = 0\nfor i in range(1, 201):\n    ecart = «c» - t\n    somme = somme + ecart\n    t = t + «k» * ecart + «i» * somme - «p» * (t - «e»)\n    if i == 10:\n        t10 = t\nprint(round(t10, 2), round(t, 2))',
                     ['Une boucle de 200 tours. Gardez la valeur obtenue au dixième.', 'Si i va de 1 à 200, la valeur à garder est celle de t à la <b>fin</b> du tour i = 10.', 'Erreur classique : oublier d’accumuler la somme des écarts. La température resterait sous la consigne.'],
                     depart='t = «t»\nsomme = 0\n# À compléter\n', min=7, format='Deux nombres, séparés par une espace', donnees=d12,
                     erreurs=[('t = «t»\nfor i in range(1, 201):\n    e = «c» - t\n    t = t + «k» * e - «p» * (t - «e»)\n    if i == 10: a = t\nprint(round(a, 2), round(t, 2))', 'Vous avez oublié le terme de la somme. La température n’atteint pas la consigne.')],
                     apres='C’est un correcteur <b>proportionnel intégral</b>. On en trouve dans les drones, les fours et les régulateurs de vitesse. Sans la somme, il resterait toujours un petit écart.'),
        ]),
    ],
    cours=[
        cours('schema', 'Capteurs, programme, actionneurs', '''<ul><li><b>Capteur</b> : il mesure une grandeur (température, lumière, présence, son).</li><li><b>Microcontrôleur</b> : il exécute le programme.</li><li><b>Actionneur</b> : il agit (moteur, lampe, sirène, chauffage).</li></ul><pre>while True:
    mesure = lire_capteur()
    if mesure &lt; seuil:
        agir()
    attendre()</pre><p>Dans ce TP, on remplace les capteurs par des listes de mesures.</p>'''),
        cours('etat', 'La variable d’état', '''<p>Elle garde en mémoire la situation de l’objet, d’un tour de boucle à l’autre. On la crée donc <b>avant</b> la boucle.</p><pre>allume = False
for t in temperatures:
    if t &lt; 17:
        allume = True
    if t &gt; 20:
        allume = False</pre><div class="retain"><b>À retenir.</b> Entre les deux seuils, rien ne change : c’est l’<b>hystérésis</b>.</div>'''),
        cours('compte', 'Le compte à rebours', '''<pre>reste = 0
for p in presence:
    if p == 1:
        reste = 5
    if reste &gt; 0:
        reste = reste - 1   # allumé</pre><p>Une nouvelle détection relance le compte à rebours.</p>'''),
        cours('energie', 'L’autonomie', '''<p>La capacité d’une pile se mesure en <b>mAh</b>. Une pile de 2 000 mAh peut fournir 2 mA pendant 1 000 heures.</p><p>Durée en heures = capacité ÷ consommation moyenne.</p><p>La consommation moyenne dépend surtout du temps passé en <b>veille</b>.</p>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Moyenne glissante</b> : elle lisse une mesure bruitée.</li><li><b>Classe</b> : un modèle d’objet, avec des attributs et des méthodes.</li><li><b>Automate fini</b> : des états, et des règles de passage.</li><li><b>Correction proportionnelle intégrale</b> : l’action dépend de l’écart, et de la somme des écarts passés.</li></ul>'''),
    ],
    quiz=[
        quiz('Un détecteur de présence est…', ['un capteur', 'un actionneur', 'un microcontrôleur', 'un réseau'], 0, 'Il mesure, il n’agit pas.'),
        quiz('Une sirène est…', ['un capteur', 'un actionneur', 'un programme', 'une pile'], 1, 'Elle agit sur son environnement.'),
        quiz('Où faut-il créer la variable `allume` ?', ['Avant la boucle', 'Dans la boucle', 'Après la boucle', 'Dans le `if`'], 0, 'Sinon, elle serait réinitialisée à chaque tour.'),
        quiz('`a = True`, puis `a = not a`. Que vaut a ?', ['True', 'False', '1', 'Une erreur'], 1, '`not` inverse un booléen.'),
        quiz('Pourquoi un thermostat a-t-il deux seuils ?', ['Pour chauffer plus fort', 'Pour éviter des changements incessants', 'Pour mesurer deux pièces', 'Pour économiser un capteur'], 1, 'C’est l’hystérésis.'),
        quiz('Une minuterie de 5 minutes détecte quelqu’un après 2 minutes. Combien de minutes lui reste-t-il alors ?', ['3', '5', '7', '8'], 1, 'Le compte à rebours repart de 5.'),
        quiz('Une pile de 1 000 mAh alimente un objet qui consomme 2 mA. Combien de temps tient-elle ?', ['2 h', '20 h', '500 h', '2 000 h'], 2, '1 000 ÷ 2 = 500.'),
        quiz('Une boucle de rétroaction, c’est quand…', ['le programme s’arrête', 'l’action modifie la mesure suivante', 'le capteur est en panne', 'la pile est vide'], 1, 'Le chauffage modifie la température, que le capteur mesure à nouveau.'),
        quiz('★ Dans une classe, `self.niveau` est…', ['une méthode', 'un attribut', 'une boucle', 'un module'], 1, 'C’est une donnée propre à l’objet.'),
    ])
