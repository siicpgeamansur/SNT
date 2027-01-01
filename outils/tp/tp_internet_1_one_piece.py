from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Des îles reliées par des câbles sous-marins, et des bouteilles à la mer numérotées">' + ciel('#8fd8f5', '#e2f7fb') + '''
<circle cx="880" cy="36" r="22" fill="#ffe27a"/><path d="M0 92q40-10 80 0t80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0 80 0v78H0z" fill="#2b93c8"/>
<g stroke="#10405e" stroke-width="5" fill="none" stroke-dasharray="1 9" stroke-linecap="round"><path d="M150 104q150 86 300 10M470 110q130 80 300 0M150 104q310 120 620 8"/></g>
<g><path d="M70 104q30-36 80-30t78 30z" fill="#ecd08c"/><path d="M386 106q30-44 84-38t80 38z" fill="#ecd08c"/><path d="M700 106q30-36 80-30t78 30z" fill="#ecd08c"/><path d="M146 78q-4-30 6-44" stroke="#7d5430" stroke-width="6" fill="none"/><path d="M152 34q-28-14-38 8 20-8 38-8zM152 34q28-16 42 4-22-8-42-4zM152 34q-10-22-28-18 18 6 28 18zM152 34q16-20 32-12-20 2-32 12z" fill="#3c9a4c"/></g>
<g><path d="M446 70V30h48v40z" fill="#f7f2e6"/><path d="M440 32l30-20 30 20z" fill="#c9302c"/><path d="M462 70V52h16v18z" fill="#6b4a2f"/><path d="M784 78V46h10v32z" fill="#7b7f88"/><circle cx="789" cy="40" r="7" fill="#c9302c"/><g fill="none" stroke="#c9302c" stroke-width="3"><path d="M774 30a20 20 0 0 1 30 0M766 22a30 30 0 0 1 46 0"/></g></g>
<g font-family="ui-monospace,monospace" font-size="13" font-weight="700" fill="#1f3a4d" text-anchor="middle"><g transform="translate(270 128) rotate(-12)"><rect x="-24" y="-11" width="44" height="22" rx="10" fill="#d7f5df"/><path d="M20-5h12v10H20z" fill="#a5713d"/><text x="-2" y="5">1/3</text></g><g transform="translate(360 146) rotate(8)"><rect x="-24" y="-11" width="44" height="22" rx="10" fill="#d7f5df"/><path d="M20-5h12v10H20z" fill="#a5713d"/><text x="-2" y="5">3/3</text></g><g transform="translate(620 136) rotate(-6)"><rect x="-24" y="-11" width="44" height="22" rx="10" fill="#d7f5df"/><path d="M20-5h12v10H20z" fill="#a5713d"/><text x="-2" y="5">2/3</text></g></g></svg>'''

ILES = ['Jaya', 'Wano', 'Zou', 'Skypiea', 'Alabasta', 'Dressrosa', 'Ohara', 'Drum', 'Thriller', 'Cocoyasi']
def ip(r): return '.'.join(str(r.randint(2, 250)) for _ in range(4))

def voisins(r):
    a, b, c = r.choice([10, 172, 192]), r.randint(16, 250), r.randint(2, 99)
    l = [f'{a}.{b}.{c}.{r.randint(2, 250)}' for _ in range(r.randint(3, 5))] + [f'{a}.{b}.{c + 100}.{r.randint(2, 250)}', f'{a}.{b}.{c}{r.randint(0, 9)}.{r.randint(2, 99)}' if c < 20 else f'{a}.{b}.{c + 1}.{r.randint(2, 99)}', f'{a}.{b + 1}.{c}.{r.randint(2, 250)}', ip(r)]
    r.shuffle(l); return dict(moi=f'{a}.{b}.{c}.1', l=l)

def adresses(r):
    bon = [ip(r) for _ in range(r.randint(2, 4))] + [r.choice(['0.0.0.0', '255.255.255.0', '10.0.0.255'])]
    faux = [f'{r.randint(1, 250)}.{r.randint(256, 400)}.3.4', f'{r.randint(1, 250)}.{r.randint(1, 250)}.{r.randint(1, 250)}', f'{r.randint(1, 250)}.7.{r.randint(1, 250)}.8.9', f'12.{r.randint(1, 99)}.1.256']
    l = bon + r.sample(faux, r.randint(2, 4)); r.shuffle(l); return dict(l=l)

MSG = ['LE ONE PIECE EXISTE', 'LA FLOTTE ARRIVE PAR LE NORD', 'RENDEZ-VOUS A MARINEFORD', 'LUFFY A BESOIN DE VIANDE', 'CHOPPER EST UN RENNE', 'ZORO S EST ENCORE PERDU', 'NAMI A VU LA TEMPETE', 'SANJI PREPARE LE REPAS', 'ROBIN A LU LA PIERRE', 'LE SUNNY EST REPARE', 'USOPP DIT LA VERITE', 'BROOK JOUE DU VIOLON']

def desordre(r):
    m, n = r.choice(MSG), r.randint(4, 5)
    p = [f'{i // n}:{m[i:i + n]}' for i in range(0, len(m), n)]
    q = p[:]
    while q == p: r.shuffle(q)
    return dict(l=q)

def perdus(r):
    n = r.randint(14, 20); m = sorted(r.sample(range(1, n - 1), 3)); l = [i for i in range(n) if i not in m]
    l += r.sample(l, 3); r.shuffle(l); return dict(n=n, l=l)

def sommes(r):
    l, k = [], r.sample(range(7), r.randint(2, 3))
    for i in range(7):
        m = r.choice(ILES) + str(r.randint(10, 99)); s = sum(map(ord, m)) % 100
        l.append(f'{m}|{(s + r.randint(1, 60)) % 100 if i in k else s}')
    return dict(l=l)

def trajet(r):
    n = r.sample(ILES, 8); l = [f'{x} {r.randint(5, 90)}' for x in n]
    return dict(l=l, ttl=r.randint(3, 6), dest=r.choice(n[3:]))

def sous(r):
    n = r.randint(18, 29); a = r.getrandbits(32) | (10 << 24) & 0xdfffffff; a = (10 << 24) | (a & 0xffffff); t = 2 ** (32 - n)
    base = a // t * t; l = [base + r.randint(1, t - 2) for _ in range(3)] + [base + t + r.randint(1, 5), base - r.randint(2, 6), base + t * r.randint(2, 5)]
    r.shuffle(l); d = lambda x: '.'.join(str(x >> s & 255) for s in (24, 16, 8, 0))
    return dict(moi=d(base + r.randint(1, t - 2)), n=n, l=[d(x) for x in l])

def entete(r):
    o = [0x45, 0, 0, r.randint(40, 250), 0x1c, r.randint(1, 255), 0x40, 0, r.randint(20, 128), r.choice([6, 17, 1]), 0, 0, 10, r.randint(1, 250), r.randint(1, 250), r.randint(2, 250), 192, 168, r.randint(1, 250), r.randint(2, 250)]
    return dict(h=''.join(f'{x:02x}' for x in o))

MR = 'def meme_reseau(a, b):\n    x = a.split(".")\n    y = b.split(".")\n    return x[0] == y[0] and x[1] == y[1] and x[2] == y[2]\n'
ENT = 'def entier(ip):\n    n = 0\n    for m in ip.split("."):\n        n = n * 256 + int(m)\n    return n\n'

TP = dict(
    numero=1, label='TP Internet 1', titre='Bouteilles à la mer', univers='One Piece', court='TPI1',
    desc='TP de Python en ligne pour la seconde, dans l’univers de One Piece : adresses IP, paquets et contrôle d’erreurs, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>L’équipage s’est dispersé sur plusieurs îles. Pour se parler, il découpe ses messages et envoie les morceaux dans des bouteilles numérotées. Certaines se perdent, d’autres arrivent dans le désordre. C’est exactement le fonctionnement d’Internet : les bouteilles sont des <b>paquets</b>, et chaque île a une <b>adresse IP</b>. Les notions viennent de l’atelier <a href="activite_snt_internet.html">Internet</a>.</p>',
    notions=['Découper un texte autour d’un séparateur : `split`', 'Recoller une liste de textes : `join`', 'Analyser une <b>adresse IP</b>', 'Découper un message en <b>paquets</b>, puis le reconstituer', 'Repérer les paquets perdus ou abîmés'],
    acquis=['listes et textes', 'tranches `texte[a:b]`', 'fonctions', 'conditions avec `and`'],
    parties=[
        dict(t='Les adresses des îles', blocs=[
            lecon('split : découper autour d’un séparateur', '<p>`texte.split(".")` coupe le texte à chaque point et renvoie une <b>liste de textes</b>. Une adresse IP (version 4) est formée de 4 nombres de 0 à 255, séparés par des points.</p><p>Les morceaux restent des textes. Pour calculer, il faut `int`.</p>',
                  'm = "192.168.1.20".split(".")\nprint(m)\nprint(len(m))\nprint(int(m[3]) + 1)', "['192', '168', '1', '20']\n4\n21"),
            question('q1', 'Le piège du point', '''<p><b>Sans ordinateur</b>, qu’affiche la dernière ligne ?</p>''', 'm = "«!ip»".split(".")\nprint(m[1] + m[3])',
                     ['Écrivez la liste m, avec les indices de 0 à 3.', 'Les morceaux sont des nombres ou des textes ? Que fait `+` dans ce cas ?', 'Erreur classique : faire une addition. Avec deux textes, `+` les met bout à bout.'],
                     depart='m = "«!ip»".split(".")\nprint(m[1] + m[3])', mode='tete', min=3, donnees=lambda r: dict(ip=ip(r)),
                     erreurs=[('m = "«!ip»".split(".")\nprint(int(m[1]) + int(m[3]))', 'Vous avez additionné. Or `split` donne des textes : `+` les colle l’un à l’autre.'), ('m = "«!ip»".split(".")\nprint(m[0] + m[2])', 'Vous avez compté à partir de 1. Le premier indice est 0.')],
                     apres='Pour additionner, il faudrait écrire `int(m[1]) + int(m[3])`.'),
            question('q2', 'Les voisins', '''<p>Dans le réseau de Nami, deux machines sont voisines (dans le même réseau local) si les <b>trois premiers nombres</b> de leurs adresses sont identiques. Elles peuvent alors se parler sans passer par un routeur.</p>
<p>Écrivez la fonction `meme_reseau(a, b)`, qui renvoie `True` ou `False`. Affichez la <b>liste des indices</b> des adresses voisines de «moi» (la première adresse a l’indice 0).</p>''',
                     MR + '\nadresses = «l»\nvoisins = []\nfor i in range(len(adresses)):\n    if meme_reseau("«!moi»", adresses[i]):\n        voisins.append(i)\nprint(voisins)',
                     ['Découpez les deux adresses avec `split(".")`, puis comparez les morceaux.', 'Trois comparaisons reliées par `and` : indices 0, 1 et 2.', 'Erreur classique : comparer le début du texte. « 10.1.2 » est aussi le début de « 10.1.25.7 », qui est dans un autre réseau.'],
                     depart='moi = "«!moi»"\nadresses = «l»\n\ndef meme_reseau(a, b):\n    x = a.split(".")\n    y = b.split(".")\n    return ...\n\nvoisins = []\n# À compléter\n\nprint(voisins)', min=7, format='La liste affichée, avec ou sans les crochets', donnees=voisins,
                     erreurs=[('m = "«!moi»".split(".")\nprint([i for i, x in enumerate(«l») if x.split(".")[:2] == m[:2]])', 'Vous n’avez comparé que les deux premiers nombres.'), ('m = "«!moi»".split(".")\nprint([i for i, x in enumerate(«l») if x.split(".")[:3] != m[:3]])', 'Ce sont les machines qui sont dans un autre réseau.')],
                     apres='Ce réseau a pour masque 255.255.255.0. Il peut contenir 254 machines. Pour sortir, un paquet passe par la passerelle, c’est-à-dire le routeur.'),
            question('q3', 'Vraie ou fausse adresse ?', '''<p>Une adresse est <b>valide</b> si elle contient exactement 4 nombres, et si chacun est compris entre 0 et 255. Écrivez la fonction `valide(ip)`, puis affichez la <b>liste des indices</b> des adresses valides.</p>''',
                     'def valide(ip):\n    m = ip.split(".")\n    if len(m) != 4:\n        return False\n    for x in m:\n        if int(x) > 255:\n            return False\n    return True\n\nadresses = «l»\nbonnes = []\nfor i in range(len(adresses)):\n    if valide(adresses[i]):\n        bonnes.append(i)\nprint(bonnes)',
                     ['Éliminez d’abord les adresses qui n’ont pas 4 morceaux, avec `return False`.', 'Parcourez ensuite les morceaux : dès que l’un dépasse 255, `return False`. Si tout va bien, `return True` <b>après</b> la boucle.', 'Erreur classique : mettre `return True` dans la boucle. Seul le premier nombre serait vérifié.'],
                     depart='adresses = «l»\n\ndef valide(ip):\n    m = ip.split(".")\n    # À compléter\n    ...\n\nbonnes = []\n# À compléter\n\nprint(bonnes)', min=7, format='La liste affichée, avec ou sans les crochets', donnees=adresses,
                     erreurs=[('print([i for i, a in enumerate(«l») if len(a.split(".")) == 4])', 'Vous n’avez vérifié que le nombre de morceaux. Chaque nombre doit aussi être au plus 255.'), ('print([i for i, a in enumerate(«l») if len(a.split(".")) == 4 and max(map(int, a.split("."))) < 255])', '255 est autorisé : le test est `> 255`.')],
                     apres='Pourquoi 255 ? Parce que chaque nombre est écrit sur un octet. Une adresse IPv4 occupe donc 4 octets.'),
        ]),
        dict(t='Les paquets', blocs=[
            lecon('join : recoller', '<p>`"".join(liste)` colle tous les textes d’une liste. Le texte placé devant sert de séparateur. C’est le contraire de `split`.</p>',
                  'l = ["LE", "ONE", "PIECE"]\nprint("".join(l))\nprint(" ".join(l))\nprint("-".join(l))', 'LEONEPIECE\nLE ONE PIECE\nLE-ONE-PIECE'),
            question('q4', 'Mettre en bouteille', '''<p>Une bouteille contient au plus «n» caractères. Écrivez la fonction `paquets(message, n)` qui renvoie la liste des morceaux, dans l’ordre. Affichez le <b>nombre de paquets</b>, puis le <b>dernier paquet</b>.</p>''',
                     'message = "«!m»"\n\ndef paquets(message, n):\n    liste = []\n    for i in range(0, len(message), n):\n        liste.append(message[i:i+n])\n    return liste\n\nl = paquets(message, «n»)\nprint(len(l), l[-1])',
                     ['Avancez de n en n avec `range(0, len(message), n)`, et rangez chaque tranche dans une liste.', 'Le morceau qui commence à i est `message[i:i+n]`. S’il reste moins de n caractères, Python s’arrête à la fin, sans erreur.', 'Erreur classique : calculer le nombre de paquets avec `//`. Le dernier paquet, incomplet, serait oublié.'],
                     depart='message = "«!m»"\n\ndef paquets(message, n):\n    liste = []\n    # À compléter\n\n    return liste\n\nl = paquets(message, «n»)\nprint(..., ...)', min=6, format='Un nombre puis un texte, séparés par une espace',
                     donnees=lambda r: (lambda m: dict(m=m, n=r.choice([n for n in range(4, 9) if len(m) % n > 1 and m[-(len(m) % n)] != ' ' and m[-(len(m) % n):].count(' ') == 0] or [7])))(r.choice([m.replace(' ', '_') for m in MSG])),
                     erreurs=[('m = "«!m»"\nn = «n»\nk = len(m) // n\nprint(k, m[(k - 1) * n:k * n])', 'Il manque le dernier paquet, qui est incomplet.')],
                     apres='Sur Internet, un paquet transporte en général au plus 1 500 octets. Une photo de 3 Mo en demande environ 2 000.'),
            question('q5', 'Dans le désordre', '''<p>Les paquets ont pris des routes différentes. Chacun est de la forme `"numéro:contenu"`, et les numéros commencent à 0. Reconstituez le message.</p>''',
                     'recus = «l»\nmorceaux = [""] * len(recus)\nfor p in recus:\n    m = p.split(":")\n    morceaux[int(m[0])] = m[1]\nprint("".join(morceaux))',
                     ['Préparez une liste de cases vides, `[""] * len(recus)`, et rangez chaque contenu dans la bonne case.', 'Pour un paquet p : `m = p.split(":")`. Le numéro est `int(m[0])`, le contenu `m[1]`.', 'Erreur classique : utiliser `append`. Les morceaux resteraient dans l’ordre d’arrivée.'],
                     depart='recus = «l»\nmorceaux = [""] * len(recus)     # une case vide par paquet\n# À compléter\n\nprint("".join(morceaux))', min=7, donnees=desordre,
                     erreurs=[('print("".join(p.split(":")[1] for p in «l»))', 'Les contenus sont dans l’ordre d’arrivée. Utilisez leur numéro pour les ranger.'), ('print("".join(sorted(«l»)))', 'L’ordre est bon, mais il reste les numéros. Ne gardez que le contenu.')],
                     apres='C’est l’un des rôles du protocole <b>TCP</b> : numéroter les paquets et les remettre dans l’ordre à l’arrivée.'),
            question('q6', 'Bouteilles perdues', '''<p>L’équipage attend «n» paquets, numérotés de 0 à «n» − 1. Voici les numéros reçus. Certains sont arrivés en double.</p><p>Affichez la liste des numéros <b>manquants</b>, dans l’ordre croissant. `x in liste` vaut `True` si x est dans la liste.</p>''',
                     'recus = «l»\nmanquants = []\nfor i in range(«n»):\n    if i not in recus:\n        manquants.append(i)\nprint(manquants)',
                     ['Passez en revue les numéros <b>attendus</b>, et non ceux qui ont été reçus.', '`for i in range(«n»):`, puis testez `i not in recus`.', 'Erreur classique : parcourir `recus`. On n’y trouvera jamais un paquet absent.'],
                     depart='recus = «l»\nmanquants = []\n# À compléter\n\nprint(manquants)', min=5, format='La liste affichée, avec ou sans les crochets', donnees=perdus,
                     erreurs=[('print([i for i in range(1, «n» + 1) if i not in «l»])', 'Les numéros vont de 0 à «n» − 1 : `range(«n»)`.'), ('print([i for i in range(«n») if i in «l»])', 'Ce sont les paquets reçus. On veut les absents.')],
                     apres='Avec TCP, l’expéditeur renvoie les paquets qui manquent. Avec UDP, utilisé pour les jeux et la vidéo en direct, on s’en passe : mieux vaut une image abîmée qu’un retard.'),
        ]),
        dict(t='Traversée', blocs=[
            question('q7', 'Messages mouillés', '''<p>Chaque paquet se termine par une <b>somme de contrôle</b> : `"texte|somme"`. Elle vaut la somme des numéros `ord(c)` de tous les caractères du texte, <b>modulo 100</b>.</p><p>Affichez la liste des <b>indices</b> des paquets abîmés, ceux dont la somme est fausse.</p>''',
                     'paquets = «l»\n\ndef somme(texte):\n    s = 0\n    for c in texte:\n        s = s + ord(c)\n    return s % 100\n\nabimes = []\nfor i in range(len(paquets)):\n    m = paquets[i].split("|")\n    if somme(m[0]) != int(m[1]):\n        abimes.append(i)\nprint(abimes)',
                     ['Écrivez d’abord la fonction `somme(texte)` : un accumulateur, puis `% 100`.', 'Séparez le texte et la somme avec `split("|")`, puis comparez `somme(m[0])` et `int(m[1])`.', 'Erreur classique : oublier `int`. Un nombre n’est jamais égal à un texte : tous les paquets sembleraient abîmés.'],
                     depart='paquets = «l»\n\ndef somme(texte):\n    # À compléter\n    ...\n\nabimes = []\n# À compléter\n\nprint(abimes)', min=8, format='La liste affichée, avec ou sans les crochets', donnees=sommes,
                     erreurs=[('print(list(range(len(«l»))))', 'Tous les paquets semblent abîmés : avez-vous converti la somme reçue avec `int` ?'), ('l = «l»\nprint([i for i in range(len(l)) if sum(map(ord, l[i].split("|")[0])) % 100 == int(l[i].split("|")[1])])', 'Ce sont les paquets corrects.')],
                     apres='C’est une version plus complète du bit de parité. Les vrais paquets IP et TCP contiennent une somme de ce type.'),
            question('q8', 'Le voyage d’un paquet', '''<p>Un paquet traverse des routeurs, dans l’ordre. Chaque ligne donne le nom du routeur et le délai pour l’atteindre, en millisecondes : `"Jaya 12"`.</p>
<p>Le paquet part avec un <b>TTL</b> (durée de vie) de «ttl». À l’arrivée sur chaque routeur, on ajoute le délai au temps total et on retire 1 au TTL. Ensuite, le paquet s’arrête s’il est arrivé à « «!dest» », ou si son TTL vaut 0.</p>
<p>Affichez le <b>nom du routeur</b> où il s’arrête, puis le <b>temps total</b>.</p>''',
                     'route = «l»\nttl = «ttl»\ntemps = 0\ni = 0\nfini = False\nwhile not fini:\n    m = route[i].split()\n    nom = m[0]\n    temps = temps + int(m[1])\n    ttl = ttl - 1\n    if nom == "«!dest»" or ttl == 0:\n        fini = True\n    i = i + 1\nprint(nom, temps)',
                     ['`"Jaya 12".split()`, sans rien entre les parenthèses, coupe autour des espaces.', 'À chaque routeur : lire le nom et le délai, ajouter le délai, retirer 1 au TTL, puis tester les deux conditions d’arrêt reliées par `or`. Pour sortir d’une boucle `for`, il existe `break`.', 'Erreur classique : tester l’arrêt avant d’ajouter le délai. Le dernier trajet serait oublié.'],
                     depart='route = «l»\nttl = «ttl»\ntemps = 0\nfor ligne in route:\n    m = ligne.split()\n    # À compléter ; break permet de sortir de la boucle\n\nprint(..., temps)', bug=True, min=9, format='Un nom et un nombre, séparés par une espace', donnees=trajet,
                     erreurs=[('t = 0\nfor x in «l»:\n    n, d = x.split()\n    t += int(d)\n    if n == "«!dest»": break\nprint(n, t)', 'Le paquet n’a pas assez de TTL pour aller aussi loin : il s’arrête quand le TTL atteint 0.'), ('t = 0\nk = «ttl»\nfor x in «l»:\n    n, d = x.split()\n    k -= 1\n    if n == "«!dest»" or k == 0: break\n    t += int(d)\nprint(n, t)', 'Le routeur est le bon, mais il manque le dernier délai.'), ('print(«l»[-1].split()[0], sum(int(x.split()[1]) for x in «l»))', 'Le paquet n’a pas été arrêté : il a parcouru toute la route.')],
                     apres='Sans TTL, un paquet égaré tournerait pour toujours. La commande `traceroute` s’en sert : elle envoie des paquets avec un TTL de 1, puis 2, puis 3… pour découvrir les routeurs un par un.'),
        ]),
        dict(t='Le nouveau monde', plus=True, blocs=[
            question('q9', '★ Une adresse est un nombre', '''<p>Pour un routeur, une adresse IP est un seul nombre de 32 bits. On part de 0, et pour chaque morceau : on multiplie par 256, puis on ajoute le morceau.</p><p>Écrivez la fonction `entier(ip)` et affichez `entier("«!ip»")`.</p>''',
                     ENT + '\nprint(entier("«!ip»"))',
                     ['C’est la méthode « doubler puis ajouter » du TP Nombres 1, avec 256 au lieu de 2.', 'Parcourez `ip.split(".")`, avec `n = n * 256 + int(m)`.', 'Erreur classique : multiplier après avoir ajouté.'],
                     depart='def entier(ip):\n    n = 0\n    # À compléter\n\n    return n\n\nprint(entier("0.0.1.2"))     # doit afficher 258\nprint(entier("«!ip»"))', min=5, donnees=lambda r: dict(ip=ip(r)),
                     erreurs=[('n = 0\nfor m in "«!ip»".split("."):\n    n = (n + int(m)) * 256\nprint(n)', 'Le résultat est 256 fois trop grand : multipliez d’abord, ajoutez ensuite.'), ('n = 0\nfor m in "«!ip»".split("."):\n    n = n * 255 + int(m)\nprint(n)', 'Un octet a 256 valeurs : multipliez par 256.')],
                     apres='Il y a 2<sup>32</sup> adresses IPv4, soit 4,3 milliards : moins d’une par être humain. IPv6 utilise 128 bits.'),
            question('q10', '★ Le masque', '''<p>Un réseau « /«n» » signifie que les «n» premiers bits de l’adresse désignent le réseau. Deux machines sont voisines si ces «n» bits sont identiques. Diviser l’adresse entière par 2<sup>32 − «n»</sup>, avec `//`, ne garde que ces bits.</p><p>Affichez le nombre d’adresses de la liste qui sont dans le même réseau que «moi», puis le nombre de machines que ce réseau peut contenir : 2<sup>32 − «n»</sup> − 2, car deux adresses sont réservées.</p>''',
                     ENT + '\nt = 2 ** (32 - «n»)\nnb = 0\nfor a in «l»:\n    if entier(a) // t == entier("«!moi»") // t:\n        nb = nb + 1\nprint(nb, t - 2)',
                     ['Utilisez la fonction `entier` de la question précédente.', 'Comparez `entier(a) // t` et `entier(moi) // t`, avec `t = 2 ** (32 - «n»)`.', 'Erreur classique : diviser par 2<sup>«n»</sup>. On garderait les mauvais bits.'],
                     depart=ENT + '\nmoi = "«!moi»"\nadresses = «l»\n# À compléter\n', min=7, format='Deux nombres, séparés par une espace', donnees=sous,
                     erreurs=[('print(sum(a.split(".")[:3] == "«!moi»".split(".")[:3] for a in «l»), 2 ** (32 - «n») - 2)', 'Vous avez comparé les trois premiers nombres. Ici, ce sont les «n» premiers <b>bits</b> qui comptent.')],
                     apres='La règle des « trois premiers nombres identiques » correspond à un réseau /24. En pratique, toutes les tailles sont possibles.'),
            question('q11', '★ Combien de câbles ?', '''<p>Relier n machines deux à deux, sans commutateur, demande n(n − 1)/2 câbles. L’équipage dispose de «c» câbles.</p><p>Quel est le plus grand nombre de machines que l’on peut relier ainsi, et <b>combien de câbles</b> restera-t-il ?</p>''',
                     'n = 1\nwhile (n + 1) * n // 2 <= «c»:\n    n = n + 1\nprint(n, «c» - n * (n - 1) // 2)',
                     ['Augmentez n tant que la machine <b>suivante</b> peut encore être reliée.', 'Pour n + 1 machines, il faut `(n + 1) * n // 2` câbles. Comparez ce nombre à «c».', 'Erreur classique : s’arrêter une machine trop tard. Le nombre de câbles restants serait négatif.'],
                     min=6, format='Deux nombres, séparés par une espace', donnees=lambda r: (lambda n: dict(c=n * (n - 1) // 2 + r.randint(1, n - 2)))(r.randint(20, 90)),
                     erreurs=[('n = 1\nwhile n * (n - 1) // 2 <= «c»:\n    n = n + 1\nprint(n, «c» - n * (n - 1) // 2)', 'Le nombre de câbles restants est négatif : il y a une machine de trop.')],
                     apres='Avec un commutateur, n machines ne demandent que n câbles. C’est la différence entre une complexité quadratique et une complexité linéaire.'),
            question('q12', '★ Lire un vrai paquet', '''<p>Voici le début d’un paquet IP, écrit en hexadécimal (2 caractères par octet) :</p><p>`«!h»`</p><p>Les octets sont numérotés à partir de 0. L’octet <b>8</b> est le TTL. Les octets <b>12 à 15</b> sont l’adresse de l’expéditeur. Affichez le TTL en décimal, puis l’adresse, avec ses points.</p>''',
                     'h = "«!h»"\noctets = []\nfor i in range(0, len(h), 2):\n    octets.append(int(h[i:i+2], 16))\nip = []\nfor x in octets[12:16]:\n    ip.append(str(x))\nprint(octets[8], ".".join(ip))',
                     ['Transformez d’abord le texte en une liste de nombres, octet par octet.', 'Les tranches marchent aussi avec les listes : `octets[12:16]`. Pour `join`, il faut des textes : convertissez avec `str`.', 'Erreur classique : oublier que chaque octet prend 2 caractères. L’octet 8 commence au caractère 16.'],
                     depart='h = "«!h»"\noctets = []\n# À compléter\n', min=9, format='Un nombre et une adresse, séparés par une espace', donnees=entete,
                     erreurs=[('h = "«!h»"\no = [int(h[i:i+2], 16) for i in range(0, 40, 2)]\nprint(o[8], ".".join(map(str, o[16:20])))', 'C’est l’adresse du destinataire (octets 16 à 19). On veut celle de l’expéditeur.'), ('h = "«!h»"\nprint(h[16:18], ".".join(h[i:i+2] for i in range(24, 32, 2)))', 'Le découpage est bon. Il reste à passer de l’hexadécimal au décimal.')],
                     apres='Les outils d’analyse de réseau, comme Wireshark, font exactement ce travail.'),
        ]),
    ],
    cours=[
        cours('ip', 'L’adresse IP', '''<p>Chaque machine reliée à un réseau a une adresse IP. En version 4, elle est formée de 4 octets : `192.168.1.20`.</p><ul><li>Dans un réseau local simple (masque 255.255.255.0), les machines ont les trois premiers nombres en commun.</li><li>Pour joindre un autre réseau, le paquet passe par un <b>routeur</b>.</li></ul><div class="retain"><b>À retenir.</b> Chaque nombre est un octet : il va de 0 à 255.</div>'''),
        cours('paquets', 'Les paquets', '''<ol><li>Le message est découpé en paquets numérotés.</li><li>Chaque paquet porte l’adresse de l’expéditeur et celle du destinataire.</li><li>Les routeurs les transmettent, parfois par des chemins différents.</li><li>À l’arrivée, TCP les remet dans l’ordre et redemande ceux qui manquent.</li></ol><p>Le <b>TTL</b> diminue de 1 à chaque routeur. À 0, le paquet est détruit.</p>'''),
        cours('split', 'split et join', '''<table><thead><tr><th>Écriture</th><th>Résultat</th></tr></thead><tbody><tr><td>`"a:b:c".split(":")`</td><td>['a', 'b', 'c']</td></tr><tr><td>`"Jaya 12".split()`</td><td>['Jaya', '12']</td></tr><tr><td>`"-".join(["a", "b"])`</td><td>"a-b"</td></tr></tbody></table><div class="retain"><b>À retenir.</b> `split` donne toujours des <b>textes</b>. Pour calculer : `int(m[1])`. `join` n’accepte que des textes.</div>'''),
        cours('break', 'Tester une appartenance, sortir d’une boucle', '''<ul><li>`x in liste` et `x not in liste` valent `True` ou `False`.</li><li>`break` arrête immédiatement la boucle en cours.</li><li>`return` arrête toute la fonction : c’est pratique pour vérifier qu’une adresse est valide.</li></ul>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li>Une adresse IPv4 est un nombre de 32 bits.</li><li>« /24 » : les 24 premiers bits désignent le réseau. Il reste 8 bits pour les machines.</li><li>L’en-tête d’un paquet IP contient, entre autres, le TTL, une somme de contrôle et les deux adresses.</li></ul>'''),
    ],
    quiz=[
        quiz('Que donne `"10.0.0.7".split(".")` ?', ["[10, 0, 0, 7]", "['10', '0', '0', '7']", "'10007'", "['10.0.0.7']"], 1, 'On obtient une liste de textes.'),
        quiz('Laquelle de ces adresses IPv4 est valide ?', ['192.168.1', '192.168.1.300', '192.168.1.30', '192,168,1,30'], 2, '4 nombres de 0 à 255, séparés par des points.'),
        quiz('Pourquoi découpe-t-on les messages en paquets ?', ['Pour les chiffrer', 'Pour partager les lignes et ne renvoyer que ce qui manque', 'Pour les compresser', 'Pour changer d’adresse'], 1, 'Un paquet perdu est renvoyé seul, et plusieurs communications se partagent la même ligne.'),
        quiz('Qui remet les paquets dans l’ordre ?', ['Le câble', 'Le protocole TCP, à l’arrivée', 'Le DNS', 'Chaque routeur'], 1, 'Les routeurs transmettent chaque paquet séparément.'),
        quiz('Que fait `"/".join(["a", "b", "c"])` ?', ['"abc"', '"a/b/c"', '["a/b/c"]', 'Une erreur'], 1, 'Le séparateur se place entre les éléments.'),
        quiz('Un paquet part avec un TTL de 5. Que se passe-t-il au cinquième routeur, s’il n’est pas arrivé ?', ['Il fait demi-tour', 'Il est détruit', 'Il attend', 'Son TTL repart à 5'], 1, 'Le TTL atteint 0.'),
        quiz('À quoi sert une somme de contrôle ?', ['À chiffrer le message', 'À détecter un message abîmé', 'À trouver le chemin', 'À compter les paquets'], 1, 'Le destinataire refait le calcul et compare.'),
        quiz('Une vidéo en direct utilise souvent UDP. Pourquoi ?', ['UDP est plus sûr', 'Renvoyer un paquet perdu arriverait trop tard', 'UDP ne perd rien', 'TCP n’accepte pas les images'], 1, 'Pour le direct, la rapidité compte plus que la perfection.'),
        quiz('★ Dans un réseau /24, combien de bits désignent la machine ?', ['8', '24', '32', '4'], 0, '32 − 24 = 8 bits.'),
    ])
