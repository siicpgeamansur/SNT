from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Une ville au crépuscule : des balises reliées par radio autour d’une tour, et des zombies">' + ciel('#3b2f55', '#e08a6a') + '''
<g fill="#2a2240"><path d="M0 92h60v78H0zM70 70h54v100H70zM134 100h70v70h-70zM700 84h60v86h-60zM772 62h54v108h-54zM838 96h56v74h-56zM904 76h56v94h-56z"/></g><g fill="#ffcf6b"><path d="M84 84h10v10H84zM104 104h10v10h-10zM786 78h10v10h-10zM806 100h10v10h-10zM720 104h10v10h-10zM920 92h10v10h-10z"/></g>
<path d="M0 140q240-10 480-2t480-2v34H0z" fill="#2b3327"/>
<g fill="none" stroke="#8fe3ff" stroke-width="3" stroke-dasharray="4 8" stroke-linecap="round"><path d="M480 34L276 84M480 34L390 104M480 34l102 66M582 100l94-22M276 84l-86 34"/></g>
<g><path d="M460 140l16-100h8l16 100M466 110h28M470 84h20M474 60h12" fill="none" stroke="#dfe7ee" stroke-width="5" stroke-linejoin="round"/><circle cx="480" cy="34" r="9" fill="#ff5a4d"/><path d="M458 46q-12-14 0-28M502 46q12-14 0-28M446 54q-20-24 0-44M514 54q20-24 0-44" fill="none" stroke="#ffb3aa" stroke-width="3.5" stroke-linecap="round"/></g>
<g><g fill="#e8eef2" stroke="#56707f" stroke-width="3"><path d="M260 74h32v22h-32zM374 94h32v22h-32zM566 90h32v22h-32zM660 68h32v22h-32zM174 108h32v22h-32z"/></g><g fill="#37c481"><circle cx="284" cy="85" r="4"/><circle cx="398" cy="105" r="4"/><circle cx="590" cy="101" r="4"/><circle cx="684" cy="79" r="4"/></g><circle cx="198" cy="119" r="4" fill="#ff5a4d"/><path d="M276 96v42M390 116v22M582 112v26M676 90v48M190 130v10" stroke="#56707f" stroke-width="4"/></g>
<g><path d="M60 156v-26q12-10 24 0v26z" fill="#55704c"/><circle cx="72" cy="114" r="12" fill="#9fc07f"/><path d="M82 134l24-4" stroke="#9fc07f" stroke-width="6" stroke-linecap="round"/><circle cx="68" cy="112" r="2.5" fill="#fff"/><circle cx="77" cy="112" r="2.5" fill="#fff"/><path d="M110 158v-26q12-10 24 0v26z" fill="#7a4b52"/><circle cx="122" cy="116" r="12" fill="#86ad6a"/><path d="M132 136l24-6" stroke="#86ad6a" stroke-width="6" stroke-linecap="round"/><circle cx="118" cy="114" r="2.5" fill="#fff"/><circle cx="127" cy="114" r="2.5" fill="#fff"/></g></svg>'''

def aff(g): return '[\n    ' + ',\n    '.join(map(repr, g)) + '\n]'
def affd(d): return '{\n    ' + ',\n    '.join(f'{k!r}: {v!r}' for k, v in d.items()) + '\n}'
def d1(r):
    l = [str(r.randint(2, 30)) for _ in range(4)] + r.sample(['abc', '', '?', '1a', 'vide', '--'], r.randint(1, 2)); r.shuffle(l); return dict(l=l)
def d2(r):
    l = [f'C{r.randint(1, 5)};{r.choice(["temp", "temp", "bruit"])};{r.randint(50, 300) / 10}' for _ in range(9)]
    for i in r.sample(range(9), 3): l[i] = r.choice([l[i].rsplit(';', 1)[0], l[i].rsplit(';', 1)[0] + ';ERR', l[i].rsplit(';', 1)[0] + ';', l[i][:2]])
    k = [x for x in l if ';temp;' in x and x.rsplit(';', 1)[1] not in ('', 'ERR')]
    return dict(l=l, aff=aff(l)) if len(k) > 1 else d2(r)
def d3(r):
    while True:
        h = 0; l = []; n = [f'C{i}' for i in range(1, 7)]; w = [r.choice([1, 1, 3]) for _ in n]
        for _ in range(16): h += r.randint(1, 4); l.append((h, r.choices(n, w)[0]))
        t = h + r.randint(1, 3); d = r.randint(12, 18); q = {}
        for a, b in l: q[b] = a
        k = sorted(c for c in q if t - q[c] > d); f = {}
        for a, b in l: f.setdefault(b, a)
        if len(q) > 4 and 1 <= len(k) <= 3 and k != sorted(c for c in f if t - f[c] > d): return dict(l=l, t=t, d=d)
PROT = [dict(nom='Bluetooth', portee=30, debit=1000, conso=15), dict(nom='Wi-Fi', portee=50, debit=50000, conso=200), dict(nom='LoRa', portee=5000, debit=5, conso=30), dict(nom='4G', portee=8000, debit=20000, conso=400), dict(nom='Zigbee', portee=80, debit=250, conso=20), dict(nom='NB-IoT', portee=10000, debit=100, conso=120)]
def d4(r):
    while True:
        l = [dict(p, conso=p['conso'] + r.randint(-5, 9)) for p in PROT]; r.shuffle(l); a, b = r.choice([20, 40, 60, 500, 2000, 6000]), r.choice([1, 20, 80, 200, 900, 5000]); k = sorted((p for p in l if p['portee'] >= a and p['debit'] >= b), key=lambda p: p['conso'])
        if len(k) > 1: return dict(l=l, aff=aff(l), a=a, b=b)
def portee(p, d):
    v = [(0, 0)]
    for a in v:
        for n, b in p.items():
            if b not in v and (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 <= d * d: v.append(b)
    return [n for n in p if p[n] not in v]
def d5(r):
    while True:
        p = {f'C{i}': (r.randint(-90, 90), r.randint(-90, 90)) for i in range(1, 10)}; d = r.randint(40, 55); k = portee(p, d); q = [n for n in p if p[n][0] ** 2 + p[n][1] ** 2 > d * d]
        if 1 <= len(k) <= 3 and len(q) > len(k) + 2 and len(set(p.values())) == 9: return dict(p=p, aff=affd(p), d=d)
def d6(r):
    l = []
    for i in range(24): l.append(r.randint(5, 14) if r.random() < .3 else r.randint(20, 90))
    i, n = r.randint(3, 15), r.randint(4, 7)
    for j in range(i, i + n): l[j] = r.randint(3, 14)
    s = 15; m = c = 0
    for v in l: c = c + 1 if v < s else 0; m = max(m, c)
    k = ''.join('1' if v < s else '0' for v in l)
    return dict(l=l, s=s) if k.count('1' * m) == 1 and sum(map(int, k)) > m else d6(r)
def d7(r):
    c = ['admin', '123456', 'password', 'azerty', '0000']
    l = [dict(nom=n, mdp=r.choice(c) if r.random() < .35 else r.choice(['loup7', 'braises', 'kx93', 'refuge', 'lune-pluie-cheval', 'Trx82!mBv0', 'orage.tambour.miel', 'zN4w_hhq21'])) for n in r.sample(['camera', 'serrure', 'alarme', 'radio', 'lampe', 'sirene', 'thermostat', 'balise'], 7)]
    k = [p for p in l if p['mdp'] in c or len(p['mdp']) < 8]
    return dict(l=l, aff=aff(l), c=c, n=r.choice([26, 36, 62]), L=r.randint(8, 10)) if 2 <= len(k) <= 5 and any(p['mdp'] not in c for p in k) and 'password' in [p['mdp'] for p in l] else d7(r)
def siege(z, v, p, e):
    z = sorted(z); t = 0; k = 0
    while z and z[0] > 0:
        t += 1
        if z[0] <= p and e > 0: z.pop(0); e -= 1; k += 1
        z = [x - v for x in z]
    return t, k, len(z)
def d8(r):
    while True:
        z = [r.randint(20, 160) for _ in range(r.randint(8, 11))]; v, p, e = r.randint(3, 9), r.randint(30, 70), r.randint(4, 7); t, k, n = siege(z, v, p, e)
        if n and k == e and t > 6: return dict(z=z, v=v, p=p, e=e)
def d9(r):
    t = r.choice(['OUVRIR', 'FERMER', 'ALARME', 'RENFORT', 'RETRAITE']) + str(r.randint(10, 99)); s = r.randint(100, 999); sig = lambda x: sum((i + 1) * ord(c) for i, c in enumerate(x)) * s % 9973
    l = []
    for _ in range(6):
        x = r.choice(['OUVRIR', 'FERMER', 'ALARME', 'RENFORT', 'RETRAITE']) + str(r.randint(10, 99)); l.append((x, sig(x) if r.random() < .55 else r.randint(100, 9900)))
    k = [x for x, y in l if sig(x) == y]
    return dict(l=l, aff=aff(l), s=s) if 1 < len(k) < 5 else d9(r)
def d10(r):
    t = r.choice(['Zombies au nord', 'Repli a minuit', 'Besoin de piles', 'Porte sud ouverte', 'Le pont est libre', 'Silence radio', 'Renfort demande', 'Attaque a l aube', 'Tout va bien ici']); k = r.sample(range(1, 200), 3); return dict(c=[ord(x) ^ k[i % 3] for i, x in enumerate(t)], k=k)
def d11(r): return dict(p=r.choice([1009, 2003, 3001, 4001, 5003]), g=r.randint(5, 40), a=r.randint(50, 900), b=r.randint(50, 900))
def d12(r):
    while True:
        n = [f'O{i}' for i in range(12)]; l = []
        for i in range(1, 12): l.append((n[i], n[r.randrange(max(0, i - 4), i)]))
        for _ in range(3):
            a, b = r.sample(n, 2)
            if (a, b) not in l and (b, a) not in l: l.append((a, b))
        g = {x: [] for x in n}
        for a, b in l: g[a].append(b); g[b].append(a)
        def inf(s):
            v = ['O0']
            for a in v: v += [b for b in g[a] if b not in v and b != s]
            return len(v)
        q = sorted((inf(x), x) for x in n[1:])
        if q[0][0] < q[1][0] and q[0][0] > 1 and len(g[q[0][1]]) < max(len(g[x]) for x in n[1:]): return dict(g=g, aff=affd(g))

TP = dict(
    numero=2, label='TP Objets connectés 2', titre='Le réseau des survivants', univers='Attaque de zombies', court='TPO2',
    desc='TP de Python en ligne pour la seconde, dans un univers de zombies : messages de capteurs, réseau sans fil, vie privée et sécurité des objets connectés, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Plusieurs refuges ont survécu. Ils ont semé des <b>balises</b> dans la ville : elles mesurent, et envoient leurs messages par radio. Mais certains messages arrivent abîmés, des balises se taisent, et des pillards tentent d’entrer dans le système. À vous de relier les objets, et de les <b>protéger</b>. Les notions viennent de l’atelier <a href="activite_snt_objets_connectes.html">Objets connectés</a>.</p>',
    notions=['Gérer les erreurs : <b>`try` … `except`</b>', 'Traiter les messages de plusieurs capteurs', 'Choisir un réseau selon la portée, le débit et la consommation', 'Découvrir ce que révèle un compteur', 'Évaluer la sécurité d’objets connectés'],
    acquis=['`split`', 'dictionnaires', 'graphe et propagation', 'états et boucle `while`'],
    parties=[
        dict(t='Écouter les balises', blocs=[
            lecon('Essayer, sans tout arrêter', '<p>`float("ERR")` provoque une erreur, et le programme s’arrête. Un objet connecté ne peut pas se le permettre ! Avec `try`, Python <b>essaie</b> le bloc. En cas d’erreur, il passe à `except`, puis continue.</p>',
                  'for t in ["12.5", "ERR", "8"]:\n    try:\n        print(float(t) * 2)\n    except:\n        print("message illisible")', '25.0\nmessage illisible\n16.0'),
            question('q1', 'Essayer ou renoncer', '''<p><b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 's = 0\nn = 0\nfor t in «l»:\n    try:\n        s = s + int(t)\n    except:\n        n = n + 1\nprint(s, n)',
                     ['Quels textes `int` peut-il convertir ?', 'Chaque texte qui n’est pas un nombre fait augmenter n de 1, et ne change pas s.', 'Erreur classique : croire que le programme s’arrête à la première erreur. `except` lui permet de continuer.'],
                     depart='s = 0\nn = 0\nfor t in «l»:\n    try:\n        s = s + int(t)\n    except:\n        n = n + 1\nprint(s, n)', mode='tete', min=4, format='Deux nombres, séparés par une espace', donnees=d1,
                     erreurs=[('s = n = 0\nfor t in «l»:\n    try: s += int(t)\n    except:\n        n += 1\n        break\nprint(s, n)', 'La boucle continue après une erreur : il faut traiter tous les textes.'), ('s = n = 0\nfor t in «l»:\n    try:\n        s += int(t)\n        n += 1\n    except: pass\nprint(s, n)', 'La somme est juste. Mais n compte les textes <b>illisibles</b>.')],
                     apres='On écrit souvent `except ValueError:` pour ne traiter qu’un type d’erreur précis, et ne pas cacher les autres.'),
            question('q2', 'Trier les messages', '''<p>Un message correct a la forme `balise;grandeur;valeur`. Mais certains sont incomplets, ou leur valeur est illisible.</p><p>Affichez la <b>moyenne</b> des valeurs de type `temp`, arrondie à une décimale, puis le nombre de messages <b>illisibles</b>, toutes grandeurs confondues.</p>''',
                     'messages = «l»\ntotal = 0\nnb = 0\nerreurs = 0\nfor m in messages:\n    try:\n        v = m.split(";")\n        valeur = float(v[2])\n        if v[1] == "temp":\n            total = total + valeur\n            nb = nb + 1\n    except:\n        erreurs = erreurs + 1\nprint(round(total / nb, 1), erreurs)',
                     ['Placez la découpe et la conversion dans le bloc `try`.', 'Si une partie manque, `v[2]` provoque une erreur. Si la valeur est illisible, c’est `float` qui la provoque. `except` attrape les deux.', 'Erreur classique : tester `temp` avant de convertir. Un message « bruit » illisible ne serait pas compté.'],
                     depart='messages = «!aff»\ntotal = 0\nnb = 0\nerreurs = 0\nfor m in messages:\n    try:\n        v = m.split(";")\n        # À compléter\n\n    except:\n        erreurs = erreurs + 1\nprint(round(total / nb, 1), erreurs)', bug=True, min=8, format='Deux nombres, séparés par une espace. Exemple : 17.4 3', donnees=d2,
                     erreurs=[('t = []\ne = 0\nfor m in «l»:\n    try: t.append(float(m.split(";")[2]))\n    except: e += 1\nprint(round(sum(t) / len(t), 1), e)', 'Vous avez mélangé les températures et les bruits.'), ('t = []\ne = 0\nfor m in «l»:\n    try:\n        v = m.split(";")\n        if v[1] == "temp": t.append(float(v[2]))\n    except: e += 1\nprint(round(sum(t) / len(t), 1), e)', 'Il manque des messages illisibles : convertissez la valeur avant de tester la grandeur.')],
                     apres='Un serveur reçoit chaque seconde des milliers de messages d’objets. Un seul message abîmé ne doit pas l’arrêter.'),
            question('q3', 'Les balises muettes', '''<p>Le journal contient des couples (heure en minutes, balise), dans l’ordre du temps. Il est maintenant la minute <b>«t»</b>. Une balise est <b>muette</b> si son <b>dernier</b> message date de <b>plus de «d» minutes</b>.</p><p>Affichez la liste des balises muettes, par ordre alphabétique, avec `sorted(liste)`.</p>''',
                     'journal = «l»\ndernier = {}\nfor h, b in journal:\n    dernier[b] = h\nmuettes = []\nfor b in dernier:\n    if «t» - dernier[b] > «d»:\n        muettes.append(b)\nprint(sorted(muettes))',
                     ['Un dictionnaire associe à chaque balise l’heure de son dernier message.', 'Comme le journal est dans l’ordre, il suffit d’écrire `dernier[b] = h` à chaque fois : la dernière valeur reste.', 'Erreur classique : tester chaque message séparément. Un vieux message ne signifie pas que la balise est muette.'],
                     depart='journal = «l»\ndernier = {}\n# À compléter\n', min=7, format='La liste affichée, avec ou sans les crochets', donnees=d3,
                     erreurs=[('print(sorted(set(b for h, b in «l» if «t» - h > «d»)))', 'Ces balises ont un vieux message, mais certaines ont parlé depuis.')],
                     apres='Pile vide, panne ou zombie ? Le serveur ne sait pas, mais il peut prévenir quelqu’un.'),
        ]),
        dict(t='Relier les refuges', blocs=[
            question('q4', 'Le bon réseau', '''<p>Une balise doit émettre à <b>«a» mètres</b>, avec un débit d’au moins <b>«b» kbit/s</b>. Parmi les réseaux qui conviennent, on veut celui qui <b>consomme le moins</b>.</p><p>Affichez son nom, puis sa consommation. Les valeurs sont des ordres de grandeur, adaptés pour l’exercice.</p>''',
                     'reseaux = «l»\nmini = 10 ** 9\nnom = ""\nfor r in reseaux:\n    if r["portee"] >= «a» and r["debit"] >= «b» and r["conso"] < mini:\n        mini = r["conso"]\n        nom = r["nom"]\nprint(nom, mini)',
                     ['Un filtre et une recherche de minimum, dans la même boucle.', 'Trois conditions reliées par `and` : la portée suffit, le débit suffit, et la consommation est plus petite que le minimum provisoire.', 'Erreur classique : chercher d’abord le plus économe, puis vérifier s’il convient.'],
                     depart='reseaux = «!aff»\nmini = 10 ** 9\nnom = ""\n# À compléter\n\nprint(nom, mini)', min=6, format='Un nom et un nombre, séparés par une espace', donnees=d4,
                     erreurs=[('p = min(«l», key=lambda p: p["conso"])\nprint(p["nom"], p["conso"])', 'C’est le plus économe de tous, mais sa portée ou son débit ne suffisent pas.'), ('p = max((p for p in «l» if p["portee"] >= «a» and p["debit"] >= «b»), key=lambda p: p["debit"])\nprint(p["nom"], p["conso"])', 'C’est le plus rapide. On cherche celui qui consomme le moins.')],
                     apres='Aucun réseau n’est le meilleur partout : portée, débit et consommation s’opposent toujours.'),
            question('q5', 'De relais en relais', '''<p>La tour se trouve en `(0, 0)`. Une balise peut communiquer avec la tour, ou avec une autre balise, si la distance est d’au plus <b>«d» m</b>. Chaque balise <b>relaie</b> les messages des autres.</p><p>Affichez la liste des balises <b>isolées</b>, qu’aucune suite de relais ne relie à la tour, dans l’ordre du dictionnaire.</p>''',
                     'import math\nbalises = «p»\n\ndef distance(a, b):\n    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)\n\natteints = [(0, 0)]\nrelies = []\nfor p in atteints:\n    for nom in balises:\n        if nom not in relies and distance(p, balises[nom]) <= «d»:\n            relies.append(nom)\n            atteints.append(balises[nom])\n\nisolees = []\nfor nom in balises:\n    if nom not in relies:\n        isolees.append(nom)\nprint(isolees)',
                     ['C’est la propagation d’une rumeur, à partir de la tour. Deux points sont « amis » s’ils sont assez proches.', 'Gardez la liste des positions atteintes. Depuis chacune, ajoutez les balises à portée qui ne sont pas encore reliées.', 'Erreur classique : ne garder que les balises proches de la tour. Les autres peuvent passer par un relais.'],
                     depart='import math\nbalises = «!aff»\n\ndef distance(a, b):\n    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)\n\natteints = [(0, 0)]\nrelies = []\nfor p in atteints:       # la liste s’allonge pendant le parcours\n    # À compléter\n    ...\n\n# À compléter : chercher les balises isolées\n', min=10, format='La liste affichée, avec ou sans les crochets', donnees=d5,
                     erreurs=[('print([n for n, (x, y) in «p».items() if x * x + y * y > «d» ** 2])', 'Certaines de ces balises peuvent passer par un relais.')],
                     apres='C’est un <b>réseau maillé</b>. Des ampoules et des prises connectées relaient ainsi les messages dans une maison.'),
        ]),
        dict(t='Protéger le refuge', blocs=[
            question('q6', 'Le compteur bavard', '''<p>Un pillard a volé les relevés du compteur électrique d’un refuge : la consommation, <b>heure par heure</b>, de 0 h à 23 h. Une consommation <b>inférieure à «s»</b> laisse penser que personne n’est là, ou que tout le monde dort.</p><p>Affichez l’heure de <b>début</b> de la plus longue période sans activité, puis sa durée en heures.</p>''',
                     'conso = «l»\nsuite = 0\nmaxi = 0\ndebut = 0\nfor h in range(24):\n    if conso[h] < «s»:\n        suite = suite + 1\n        if suite > maxi:\n            maxi = suite\n            debut = h - suite + 1\n    else:\n        suite = 0\nprint(debut, maxi)',
                     ['Comptez les heures calmes consécutives. Le compteur retombe à 0 dès qu’il y a de l’activité.', 'À l’heure h, si la période en cours dure `suite` heures, elle a commencé à l’heure `h - suite + 1`.', 'Erreur classique : compter toutes les heures calmes de la journée, sans vérifier qu’elles se suivent.'],
                     depart='conso = «l»\nsuite = 0      # durée de la période calme en cours\nmaxi = 0\ndebut = 0\n# À compléter\n\nprint(debut, maxi)', min=8, format='Deux nombres, séparés par une espace', donnees=d6,
                     erreurs=[('k = [h for h, v in enumerate(«l») if v < «s»]\nprint(k[0], len(k))', 'Vous avez compté toutes les heures calmes. Il faut qu’elles se suivent.'), ('s = "".join("1" if v < «s» else "0" for v in «l»)\nm = max(map(len, s.split("0")))\nprint(s.find("1" * m) + m - 1, m)', 'La durée est juste, mais c’est l’heure de <b>fin</b>.')],
                     apres='Un simple compteur révèle les horaires, les absences et le sommeil. Ces données sont personnelles : la loi encadre leur utilisation.'),
            question('q7', 'L’audit de sécurité', '''<p>Un mot de passe est <b>faible</b> s’il fait partie des mots de passe les plus courants, ou s’il compte <b>moins de 8</b> caractères. Affichez la liste des objets à protéger.</p><p>Puis, sur la même ligne, affichez le nombre d’heures, arrondi à l’entier, qu’il faudrait pour essayer tous les mots de passe de <b>«L»</b> caractères choisis parmi <b>«n»</b> : il y en a `«n» ** «L»`, et le pillard en essaie 10 milliards par seconde.</p>''',
                     'objets = «l»\ncourants = «c»\nfaibles = []\nfor o in objets:\n    if o["mdp"] in courants or len(o["mdp"]) < 8:\n        faibles.append(o["nom"])\nsecondes = «n» ** «L» / 10 ** 10\nprint(faibles, round(secondes / 3600))',
                     ['Pour la première partie : un filtre avec `or`.', '10 milliards s’écrit `10 ** 10`. Divisez le nombre de mots de passe par cette valeur, puis par 3 600.', 'Erreur classique : croire que 8 caractères suffisent. `password` en compte 8, mais c’est l’un des premiers essayés.'],
                     depart='objets = «!aff»\ncourants = «c»\nfaibles = []\n# À compléter\n', min=8, format='Une liste puis un nombre', donnees=d7,
                     erreurs=[('s = «n» ** «L» / 10 ** 10\nprint([o["nom"] for o in «l» if len(o["mdp"]) < 8], round(s / 3600))', 'Certains mots de passe assez longs sont très courants.'), ('s = «n» ** «L» / 10 ** 10\nprint([o["nom"] for o in «l» if o["mdp"] in «c»], round(s / 3600))', 'Vous avez oublié les mots de passe trop courts.'), ('s = «n» ** «L» / 10 ** 10\nprint([o["nom"] for o in «l» if o["mdp"] in «c» or len(o["mdp"]) < 8], round(s))', 'La liste est juste, mais la durée est en secondes.')],
                     apres='Chaque caractère de plus multiplie la durée par «n». Une phrase de passe longue est à la fois sûre et facile à retenir. Et il faut toujours changer le mot de passe d’usine.'),
            question('q8', 'La nuit du siège', '''<p>Dernière nuit. La liste donne la distance de chaque zombie, en mètres. À chaque tour, dans cet ordre :</p><ol><li>si le zombie le <b>plus proche</b> est à <b>«p» m ou moins</b>, et s’il reste des munitions, la tourelle l’élimine, ce qui coûte une munition ;</li><li>tous les autres avancent de <b>«v» m</b>.</li></ol><p>Il y a <b>«e»</b> munitions. La simulation s’arrête dès qu’un zombie est à <b>0 m ou moins</b>, ou quand il n’y en a plus. Affichez le nombre de <b>tours</b>, puis le nombre de zombies <b>restants</b>.</p>''',
                     'zombies = sorted(«z»)\nmunitions = «e»\ntours = 0\nwhile len(zombies) > 0 and zombies[0] > 0:\n    tours = tours + 1\n    if zombies[0] <= «p» and munitions > 0:\n        zombies = zombies[1:]\n        munitions = munitions - 1\n    suite = []\n    for z in zombies:\n        suite.append(z - «v»)\n    zombies = suite\nprint(tours, len(zombies))',
                     ['Triez la liste au départ : le plus proche est alors toujours `zombies[0]`. Tous avancent à la même vitesse, donc l’ordre ne change pas.', 'La boucle continue tant que `len(zombies) > 0 and zombies[0] > 0`. Pour éliminer le premier : `zombies = zombies[1:]`.', 'Erreur classique : tester `zombies[0]` avant de vérifier que la liste n’est pas vide.'],
                     depart='zombies = sorted(«z»)\nmunitions = «e»\ntours = 0\n# À compléter\n\nprint(tours, len(zombies))', min=12, format='Deux nombres, séparés par une espace', donnees=d8,
                     erreurs=[('z = sorted(«z»)\nt = 0\nwhile z and z[0] > 0:\n    t += 1\n    if z[0] <= «p»: z = z[1:]\n    z = [x - «v» for x in z]\nprint(t, len(z))', 'Les munitions sont limitées : il n’y en a que «e».')],
                     apres='Capteur de distance, décision, actionneur : tout y est. Une question reste ouverte : jusqu’où peut-on laisser une machine décider seule ?'),
        ]),
        dict(t='La salle du chiffre', plus=True, blocs=[
            question('q9', '★ Vrai ou faux ordre ?', '''<p>Un pillard envoie de faux ordres. Les refuges ajoutent donc à chaque ordre une <b>signature</b>, calculée avec une clé secrète, ici <b>«s»</b> :</p><p>signature = (1 × code du 1ᵉʳ caractère + 2 × code du 2ᵉ + 3 × code du 3ᵉ + …) × clé, le tout modulo 9973.</p><p>Affichez la liste des ordres <b>authentiques</b>. `ord(c)` donne le code d’un caractère.</p>''',
                     'ordres = «l»\ncle = «s»\n\ndef signature(texte):\n    s = 0\n    for i in range(len(texte)):\n        s = s + (i + 1) * ord(texte[i])\n    return s * cle % 9973\n\nvrais = []\nfor t, s in ordres:\n    if signature(t) == s:\n        vrais.append(t)\nprint(vrais)',
                     ['Écrivez la fonction `signature(texte)`, puis comparez son résultat à la signature reçue.', 'Le caractère d’indice i est multiplié par `i + 1`.', 'Erreur classique : appliquer le modulo avant de multiplier par la clé, ou oublier le + 1.'],
                     depart='ordres = «!aff»\ncle = «s»\n\ndef signature(texte):\n    s = 0\n    # À compléter\n\n    return s * cle % 9973\n\n# À compléter\n', min=8, format='La liste affichée, avec ou sans les crochets', donnees=d9,
                     apres='Sans la clé, le pillard ne peut pas signer. Les vraies signatures utilisent des calculs bien plus solides, comme HMAC.'),
            question('q10', '★ Radio chiffrée', '''<p>Ce message a été chiffré avec l’opération <b>OU exclusif</b>, notée `^`, et une clé de trois nombres utilisée <b>en boucle</b> : le caractère d’indice i est chiffré avec `cle[i % 3]`.</p><p>Cette opération se défait en la refaisant. Déchiffrez le message. `chr(n)` donne le caractère de code n.</p>''',
                     'code = «c»\ncle = «k»\ntexte = ""\nfor i in range(len(code)):\n    texte = texte + chr(code[i] ^ cle[i % 3])\nprint(texte)',
                     ['Parcourez le code par indices, car l’indice sert aussi à choisir le nombre de la clé.', '`code[i] ^ cle[i % 3]` redonne le code du caractère.', 'Erreur classique : utiliser toujours `cle[0]`. Seul un caractère sur trois serait lisible.'],
                     depart='code = «c»\ncle = «k»\ntexte = ""\n# À compléter\n\nprint(texte)', min=6, format='Une phrase', donnees=d10,
                     apres='Si la clé est aléatoire, aussi longue que le message et jamais réutilisée, ce chiffrement est <b>incassable</b>. Avec trois nombres, un ordinateur la retrouve vite.'),
            question('q11', '★ Une clé sans jamais l’envoyer', '''<p>Deux refuges veulent partager une clé secrète, alors que tout le monde écoute la radio. Ils choisissent publiquement p = <b>«p»</b> et g = <b>«g»</b>. Le premier garde secret a = «a», le second b = «b».</p><ul><li>Le premier envoie A = gᵃ modulo p.</li><li>Le second envoie B = gᵇ modulo p.</li><li>Chacun élève ce qu’il reçoit à la puissance de son propre secret, modulo p.</li></ul><p>`pow(x, n, p)` calcule xⁿ modulo p. Affichez A, B, puis la clé commune.</p>''',
                     'p = «p»\ng = «g»\na = «a»\nb = «b»\nA = pow(g, a, p)\nB = pow(g, b, p)\nprint(A, B, pow(B, a, p))',
                     ['Calculez A et B avec `pow`.', 'Le premier refuge calcule `pow(B, a, p)`, et le second `pow(A, b, p)`. Vérifiez que c’est le même nombre.', 'Erreur classique : multiplier A par B. Un espion pourrait le faire aussi.'],
                     depart='p = «p»\ng = «g»\na = «a»      # secret du premier refuge\nb = «b»      # secret du second\n\n# À compléter\n', min=6, format='Trois nombres, séparés par des espaces', donnees=d11,
                     erreurs=[('A = pow(«g», «a», «p»)\nB = pow(«g», «b», «p»)\nprint(A, B, A * B % «p»)', 'Un espion connaît A et B : il pourrait faire ce calcul. Utilisez les secrets a et b.')],
                     apres='C’est l’échange de <b>Diffie-Hellman</b>, publié en 1976. Votre navigateur en utilise une version moderne à chaque connexion sécurisée.'),
            question('q12', '★ Arrêter l’épidémie', '''<p>Un logiciel malveillant infecte l’objet <b>O0</b>, puis se transmet à tous les objets reliés, de proche en proche. Un <b>seul</b> objet, autre que O0, peut recevoir une mise à jour : il ne sera alors ni infecté, ni contagieux.</p><p>Lequel faut-il choisir pour avoir le moins d’objets infectés ? Affichez son nom, puis le nombre d’objets infectés dans ce cas, O0 compris.</p>''',
                     'g = «g»\n\ndef infectes(protege):\n    vus = ["O0"]\n    for a in vus:\n        for b in g[a]:\n            if b not in vus and b != protege:\n                vus.append(b)\n    return len(vus)\n\nmini = 10 ** 9\nfor o in g:\n    if o != "O0" and infectes(o) < mini:\n        mini = infectes(o)\n        meilleur = o\nprint(meilleur, mini)',
                     ['Écrivez une fonction `infectes(protege)`, qui simule la propagation sans passer par l’objet protégé.', 'Essayez ensuite chaque objet, et gardez le minimum.', 'Erreur classique : protéger l’objet qui a le plus de liens. Ce n’est pas le meilleur choix ici.'],
                     depart='g = «!aff»\n\ndef infectes(protege):\n    vus = ["O0"]\n    # À compléter\n\n    return len(vus)\n\n# À compléter\n', min=9, format='Un nom et un nombre, séparés par une espace', donnees=d12,
                     erreurs=[('g = «g»\ndef f(s):\n    v = ["O0"]\n    for a in v:\n        for b in g[a]:\n            if b not in v and b != s: v.append(b)\n    return len(v)\nm = max((x for x in g if x != "O0"), key=lambda x: len(g[x]))\nprint(m, f(m))', 'C’est l’objet qui a le plus de liens, mais ce n’est pas le meilleur choix.')],
                     apres='En 2016, le logiciel Mirai a pris le contrôle de centaines de milliers de caméras et de routeurs, grâce à leurs mots de passe d’usine.'),
        ]),
    ],
    cours=[
        cours('try', 'Gérer une erreur', '''<pre>try:
    valeur = float(texte)
except:
    print("illisible")</pre><p>Si une instruction du bloc `try` provoque une erreur, Python passe aussitôt au bloc `except`. La suite du programme continue normalement.</p><div class="retain"><b>À retenir.</b> Ne mettez dans `try` que ce qui peut échouer : sinon, vous risquez de cacher vos propres fautes.</div>'''),
        cours('trajet', 'Le trajet d’une donnée', '''<p>Objet → passerelle ou box → Internet → serveur → application.</p><p>Chaque réseau est un compromis entre <b>portée</b>, <b>débit</b> et <b>consommation</b>. Dans un réseau <b>maillé</b>, les objets relaient les messages des autres.</p>'''),
        cours('suite', 'Une période qui dure', '''<pre>suite = 0
maxi = 0
for v in valeurs:
    if v &lt; seuil:
        suite = suite + 1
        if suite &gt; maxi:
            maxi = suite
    else:
        suite = 0</pre><p>Le compteur `suite` retombe à 0 dès que la condition n’est plus remplie.</p>'''),
        cours('securite', 'Sécurité et vie privée', '''<ul><li>Changer le mot de passe d’usine.</li><li>Choisir une phrase de passe longue et unique.</li><li>Installer les mises à jour.</li><li>Désactiver ce qui ne sert pas : micro, caméra, accès à distance.</li></ul><p>Des données banales, comme une consommation électrique, peuvent révéler des habitudes de vie. Le <b>RGPD</b> encadre leur collecte en Europe.</p>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Signature</b> : elle prouve l’origine d’un message, et qu’il n’a pas été modifié.</li><li><b>OU exclusif</b> : `a ^ k ^ k` redonne a.</li><li><b>Diffie-Hellman</b> : créer une clé commune sur un canal public.</li><li><b>Botnet</b> : un réseau d’objets piratés, commandés à distance.</li></ul>'''),
    ],
    quiz=[
        quiz('Quand le bloc `except` est-il exécuté ?', ['Toujours', 'Si le bloc `try` provoque une erreur', 'Si le bloc `try` réussit', 'Jamais'], 1, 'Sinon, il est ignoré.'),
        quiz('Que provoque `float("ERR")` ?', ['La valeur 0', 'Une erreur', 'Un texte vide', 'La valeur −1'], 1, 'Ce texte n’est pas un nombre.'),
        quiz('Une balise doit durer des années sur pile, et envoyer un petit message à plusieurs kilomètres. Quel réseau choisir ?', ['Le Wi-Fi', 'Le Bluetooth', 'Un réseau longue portée à bas débit, comme LoRa', 'Un câble'], 2, 'Longue portée, faible consommation, et un très faible débit suffit.'),
        quiz('Dans un réseau maillé, les objets…', ['sont tous reliés directement à la box', 'relaient les messages des autres', 'ne communiquent pas', 'utilisent un câble'], 1, 'On peut ainsi couvrir une plus grande zone.'),
        quiz('`dernier[b] = h` est exécuté plusieurs fois pour la même balise. Que contient le dictionnaire ?', ['La première heure', 'La dernière heure', 'Toutes les heures', 'La somme'], 1, 'Chaque affectation remplace la valeur précédente.'),
        quiz('Que peut révéler un compteur électrique connecté ?', ['Rien', 'Les heures de présence et de sommeil', 'Les mots de passe', 'Le contenu des messages'], 1, 'La consommation suit les activités de la maison.'),
        quiz('Que faut-il faire en premier avec un nouvel objet connecté ?', ['Changer le mot de passe d’usine', 'Désactiver les mises à jour', 'Publier son adresse', 'Rien'], 0, 'Les mots de passe d’usine sont connus des pirates.'),
        quiz('Un mot de passe est fait de 3 chiffres. Combien y a-t-il de possibilités ?', ['30', '300', '1 000', '59 049'], 2, '10 × 10 × 10.'),
        quiz('★ Que vaut `(25 ^ 7) ^ 7` ?', ['0', '7', '25', '32'], 2, 'Le OU exclusif s’annule lui-même.'),
    ])
