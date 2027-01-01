from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Une carte marine avec des îles reliées par des routes, et une boussole">' + ciel('#f0dcae', '#e2c68a') + '''
<g stroke="#c9a763" stroke-width="1" opacity=".7"><path d="M0 42h960M0 85h960M0 128h960M160 0v170M320 0v170M480 0v170M640 0v170M800 0v170"/></g>
<g fill="none" stroke="#a5482f" stroke-width="4" stroke-dasharray="10 7" stroke-linecap="round"><path d="M130 110L300 56L470 104L640 48L760 112"/></g><g fill="none" stroke="#7c6a46" stroke-width="3" stroke-dasharray="3 8" stroke-linecap="round"><path d="M130 110L320 138L470 104M300 56L640 48M470 104L610 138L760 112"/></g>
<g stroke="#6d5a2f" stroke-width="2.5"><path d="M100 112q6-22 30-20t36 18-20 18-46-16z" fill="#8cb46a"/><path d="M272 56q8-20 30-18t30 18-22 16-38-16z" fill="#b9a25a"/><path d="M438 106q8-24 34-20t34 20-26 16-42-16z" fill="#8cb46a"/><path d="M610 48q10-20 32-18t30 18-24 18-38-18z" fill="#c98f5a"/><path d="M728 112q8-26 36-22t36 22-28 18-44-18z" fill="#8cb46a"/><path d="M298 138q6-12 22-12t22 12-20 10-24-10zM588 138q6-12 22-12t22 12-20 10-24-10z" fill="#b9a25a"/></g>
<path d="M752 100l22 22M774 100l-22 22" stroke="#c12f24" stroke-width="7" stroke-linecap="round"/>
<g transform="translate(884 66)"><circle r="44" fill="#fbf3dc" stroke="#7c4a26" stroke-width="6"/><circle r="33" fill="#dff1f5" stroke="#b98d4c" stroke-width="2"/><g transform="rotate(38)"><path d="M0-27l7 27H-7z" fill="#c9302c"/><path d="M0 27l7-27H-7z" fill="#3d4754"/></g><circle r="4" fill="#7c4a26"/></g>
<g transform="translate(206 84) rotate(-16)"><path d="M-20 6h40l-7 11h-26z" fill="#7a4523"/><path d="M0 6v-28" stroke="#4d2b14" stroke-width="3"/><path d="M2-20q16 10 14 24H2z" fill="#fff"/></g></svg>'''

SITES = ['luffy', 'zoro', 'nami', 'sanji', 'robin', 'marine', 'baratie', 'brook', 'ace', 'vivi']
ILES = ['Jaya', 'Wano', 'Zou', 'Skypiea', 'Alabasta', 'Dressrosa', 'Ohara', 'Drum', 'Enies', 'Foosha']
def ip(r): return '.'.join(str(r.randint(2, 250)) for _ in range(4))

def annuaire(r):
    n = r.sample(SITES, 5); d = {f'{x}.pirate': ip(r) for x in n}; a, b = r.sample(list(d), 2)
    return dict(d=d, a=a, b=b, nv=f'10.0.0.{r.randint(2, 99)}')

def dns(r):
    n = r.sample(SITES, 8); d = {f'{x}.pirate': ip(r) for x in n[:5]}
    l = [r.choice(n) + '.pirate' for _ in range(7)] + [n[6] + '.pirate', n[0] + '.pirate', n[1] + '.pirate']; r.shuffle(l)
    return dict(d=d, l=l)

def inverse(r):
    d = {f'{x}.pirate': ip(r) for x in r.sample(SITES, 7)}; return dict(d=d, ip=r.choice(list(d.values())))

def table(r):
    i = r.sample(ILES, 4); nets = [f'{r.choice([10, 172, 192])}.{r.randint(16, 99)}.{k + r.randint(0, 9)}' for k in (10, 30, 50)]
    l = [nets[0] + f'.{r.randint(2, 250)}', r.choice(nets[1:]) + f'.{r.randint(2, 250)}', ip(r)]; r.shuffle(l)
    return dict(t=dict(zip(nets, i)), defaut=i[3], a=l[0], b=l[1], c=l[2])

def route(r):
    n = r.sample(ILES, 9); ch = n[:r.randint(5, 7)]; d = dict(zip(ch, ch[1:]))
    for x in n[len(ch):]: d[x] = r.choice(ch[1:])
    k = list(d.items()); r.shuffle(k); return dict(d=dict(k), dep=ch[0], arr=ch[-1])

def boucle(r):
    n = r.sample(ILES, 7); d = dict(zip(n, n[1:])); d[n[-1]] = n[r.randint(1, 4)]
    k = list(d.items()); r.shuffle(k); return dict(d=dict(k), dep=n[0], ttl=r.randint(10, 40))

def dhcp(r):
    m = [f'{r.randint(160, 255):02X}:{r.randint(16, 255):02X}' for _ in range(r.randint(5, 7))]; l = m + [r.choice(m) for _ in range(r.randint(4, 6))]; r.shuffle(l)
    return dict(l=l + [r.choice(l)], b=r.randint(10, 150))

def journal(r):
    s = r.sample(SITES, 5); n = r.randint(4, 6); l = [s[0]] * n + [x for x in s[1:] for _ in range(r.randint(1, n - 1))]; r.shuffle(l)
    return dict(l=[x + '.pirate' for x in l], c=r.randint(25, 60))

def graphe(r):
    while True:
        n = r.sample(ILES, 8); g = {x: [] for x in n}
        for i in range(1, 8): j = r.randint(max(0, i - 3), i - 1); g[n[i]].append(n[j]); g[n[j]].append(n[i])
        for _ in range(2):
            a, b = r.sample(n, 2)
            if b not in g[a]: g[a].append(b); g[b].append(a)
        for x in n: g[x].sort()
        dist = {n[0]: 0}; f = [n[0]]
        for x in f:
            for v in g[x]:
                if v not in dist: dist[v] = dist[x] + 1; f.append(v)
        loin = [x for x in n if dist[x] >= 3]
        if loin: return dict(g=g, dep=n[0], arr=r.choice(loin), aff='{\n    ' + ',\n    '.join(f'{k!r}: {v!r}' for k, v in g.items()) + '\n}')

def arbre(r):
    a, b, c, d, e = r.sample(SITES, 5); w = [ip(r) for _ in range(5)]
    t = {'pirate': {a: {'www': w[0], 'mail': w[1]}, b: {'www': w[2]}}, 'ile': {c: {'carte': {'nord': w[3], 'sud': w[4]}}}}
    return dict(t=t, n=r.choice([f'www.{a}.pirate', f'mail.{a}.pirate', f'www.{b}.pirate', f'nord.carte.{c}.ile', f'sud.carte.{c}.ile']), aff='{\n    ' + ',\n    '.join(f'{k!r}: {v!r}' for k, v in t.items()) + '\n}')

def vecteur(r):
    n = r.sample(ILES, 7); m = {x: r.randint(3, 40) for x in n[:6]}; c = r.randint(2, 9); v = {x: r.randint(1, 35) for x in n[1:]}
    return dict(m=m, v=v, c=c)

def emb(r):
    c = ['Ethernet', 'IP', 'TCP', 'HTTP']; k = r.randint(4, 8); m = r.choice(['Cap au nord', 'Terre en vue', 'Levez l ancre', 'Hissez les voiles', 'Tous a table', 'Ennemi en vue', 'Gare au recif', 'Tempete a l est'])
    x = m; t = 0
    for i in range(k): s = r.randint(8, 40); t += s; x = {'taille': s, 'contenu': x}
    return dict(p=x)

TP = dict(
    numero=2, label='TP Internet 2', titre='Sur la route de Grand Line', univers='One Piece', court='TPI2',
    desc='TP de Python en ligne pour la seconde, dans l’univers de One Piece : dictionnaires, annuaire DNS et routage, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Sur Grand Line, une boussole ordinaire ne sert à rien : chaque île indique seulement la direction de la <b>suivante</b>. Les routeurs d’Internet font de même, aucun ne connaît le trajet complet. Et pour trouver une île à partir de son nom, il faut un annuaire : le <b>DNS</b>. En Python, un annuaire s’appelle un <b>dictionnaire</b>. Les notions viennent de l’atelier <a href="activite_snt_internet.html">Internet</a>.</p>',
    notions=['Ranger des valeurs sous des <b>clés</b> : le dictionnaire', 'Tester si une clé existe : `cle in d`', 'Parcourir un dictionnaire', 'Comprendre le <b>DNS</b> et les <b>tables de routage</b>', 'Compter avec un dictionnaire'],
    acquis=['`split` et `join`', 'fonctions', 'boucles `for` et `while`', 'TTL et adresses IP'],
    parties=[
        dict(t='L’annuaire', blocs=[
            lecon('Le dictionnaire', '<p>Une liste range des valeurs sous des numéros. Un <b>dictionnaire</b> les range sous des <b>clés</b>, souvent des textes. Il s’écrit entre accolades, avec des paires `cle: valeur`.</p>',
                  'd = {"Luffy": 3000, "Zoro": 1111}\nprint(d["Zoro"])\nd["Zoro"] = 1200      # modifie\nd["Nami"] = 366       # ajoute\nprint(len(d), "Sanji" in d)', '1111\n3 False'),
            question('q1', 'Lire l’annuaire', '''<p>Le DNS est l’annuaire d’Internet : il associe un nom de domaine à une adresse IP. <b>Sans ordinateur</b>, qu’affiche la dernière ligne ?</p>''',
                     'dns = «d»\ndns["«!a»"] = "«!nv»"\ndns["franky.pirate"] = dns["«!b»"]\nprint(len(dns), dns["«!a»"])',
                     ['La deuxième ligne concerne une clé qui existe déjà. La troisième en crée une nouvelle.', 'Combien de clés y a-t-il au départ ? Combien à la fin ?', 'Erreur classique : croire que chaque affectation ajoute une ligne. Une clé déjà présente est simplement modifiée.'],
                     depart='dns = «d»\ndns["«!a»"] = "«!nv»"\ndns["franky.pirate"] = dns["«!b»"]\nprint(len(dns), dns["«!a»"])', mode='tete', min=4, format='Un nombre et une adresse, séparés par une espace', donnees=annuaire,
                     erreurs=[('print(7, "«!nv»")', 'L’adresse est juste. Mais une seule des deux affectations crée une nouvelle clé.'), ('d = «d»\nprint(6, d["«!a»"])', 'Le nombre est juste, mais cette adresse a été remplacée à la deuxième ligne.'), ('print(5, "«!nv»")', 'L’adresse est juste. Mais la clé franky.pirate est nouvelle.')],
                     apres='Une clé est unique : on ne peut pas avoir deux adresses sous le même nom.'),
            question('q2', 'Nom introuvable', '''<p>Écrivez la fonction `resoudre(nom)`, qui renvoie l’adresse si le nom est dans l’annuaire, et `"introuvable"` sinon. <b>Combien</b> de demandes de la liste n’ont pas de réponse ?</p>''',
                     'dns = «d»\n\ndef resoudre(nom):\n    if nom in dns:\n        return dns[nom]\n    else:\n        return "introuvable"\n\nnb = 0\nfor nom in «l»:\n    if resoudre(nom) == "introuvable":\n        nb = nb + 1\nprint(nb)',
                     ['Avant de lire `dns[nom]`, vérifiez que la clé existe.', '`if nom in dns:` teste la présence de la clé.', 'Erreur classique : lire directement `dns[nom]`. Si le nom est absent, Python signale une `KeyError`.'],
                     depart='dns = «d»\ndemandes = «l»\n\ndef resoudre(nom):\n    # À compléter\n    ...\n\n', min=6, donnees=dns,
                     erreurs=[('print(sum(n in «d» for n in «l»))', 'Ce sont les demandes qui ont une réponse.'), ('print(len(set(n for n in «l» if n not in «d»)))', 'Un nom demandé deux fois compte pour deux demandes.')],
                     apres='Quand un navigateur affiche « site introuvable », c’est souvent le DNS qui a répondu que le nom n’existe pas.'),
            question('q3', 'Qui est à cette adresse ?', '''<p>`for cle in d:` parcourt les clés d’un dictionnaire. La Marine a repéré l’adresse <b>«ip»</b>. À quel nom correspond-elle ?</p>''',
                     'dns = «d»\nfor nom in dns:\n    if dns[nom] == "«!ip»":\n        print(nom)',
                     ['On connaît la valeur et on cherche la clé : il faut parcourir tout l’annuaire.', 'Dans la boucle, `nom` est la clé, et `dns[nom]` l’adresse. Comparez l’adresse.', 'Erreur classique : écrire `dns["«ip»"]`. Cette adresse est une valeur, et non une clé.'],
                     depart='dns = «d»\n# À compléter\n', min=4, donnees=inverse,
                     apres='Dans un sens, la réponse est immédiate. Dans l’autre, il faut tout parcourir. Un vrai annuaire inversé existe, et s’appelle le DNS inverse.'),
        ]),
        dict(t='Les panneaux indicateurs', blocs=[
            question('q4', 'La table de routage', '''<p>La table d’un routeur associe un <b>réseau</b> (les trois premiers nombres) à l’île <b>suivante</b>. Si le réseau n’y figure pas, le paquet part vers la route <b>par défaut</b> : «!defaut».</p>
<p>Écrivez la fonction `suivant(ip)`. Affichez, avec un seul `print`, le résultat pour «a», «b» et «c».</p>''',
                     'table = «t»\n\ndef suivant(ip):\n    m = ip.split(".")\n    reseau = m[0] + "." + m[1] + "." + m[2]\n    if reseau in table:\n        return table[reseau]\n    return "«!defaut»"\n\nprint(suivant("«!a»"), suivant("«!b»"), suivant("«!c»"))',
                     ['Il faut d’abord extraire le réseau de l’adresse, avec `split`.', 'Recollez les trois premiers morceaux : `m[0] + "." + m[1] + "." + m[2]`, ou `".".join(m[:3])`. Cherchez ensuite cette clé dans la table.', 'Erreur classique : chercher l’adresse entière dans la table. Seuls les réseaux y figurent.'],
                     depart='table = «t»\n\ndef suivant(ip):\n    # À compléter\n    ...\n\nprint(suivant("«!a»"), suivant("«!b»"), suivant("«!c»"))', min=7, format='Trois noms, séparés par des espaces', donnees=table,
                     erreurs=[('print("«!defaut»", "«!defaut»", "«!defaut»")', 'Tout part vers la route par défaut : vous cherchez sans doute l’adresse entière au lieu du réseau.')],
                     apres='Un routeur ne connaît pas la route complète, seulement le prochain pas. C’est ce qui permet à Internet de grandir sans plan central.'),
            question('q5', 'D’île en île', '''<p>Ce dictionnaire donne, pour chaque île, la suivante sur la route de «!arr». Partez de «!dep» et suivez les panneaux jusqu’à l’arrivée.</p><p>Affichez le <b>nombre de sauts</b> (de trajets entre deux îles), puis l’<b>avant-dernière île</b>.</p>''',
                     'suivant = «d»\nile = "«!dep»"\nsauts = 0\nwhile ile != "«!arr»":\n    avant = ile\n    ile = suivant[ile]\n    sauts = sauts + 1\nprint(sauts, avant)',
                     ['On avance tant qu’on n’est pas arrivé : un `while`.', 'À chaque tour : `ile = suivant[ile]`, et un saut de plus. Gardez l’île précédente dans une autre variable, <b>avant</b> de la remplacer.', 'Erreur classique : parcourir le dictionnaire avec `for`. On visiterait toutes les îles, dans le désordre.'],
                     depart='suivant = «d»\nile = "«!dep»"\nsauts = 0\n# À compléter\n\nprint(sauts, ...)', min=6, format='Un nombre et un nom, séparés par une espace', donnees=route,
                     erreurs=[('d = «d»\ni = "«!dep»"\nn = 1\nwhile i != "«!arr»":\n    a = i\n    i = d[i]\n    n += 1\nprint(n, a)', 'Vous avez compté les îles. On veut le nombre de trajets : le compteur part de 0.'), ('d = «d»\ni = "«!dep»"\nn = 0\nwhile i != "«!arr»":\n    i = d[i]\n    n += 1\nprint(n, i)', 'Le nombre est juste, mais vous affichez l’île d’arrivée. On veut celle d’avant.')],
                     apres='`ile = suivant[ile]` : la valeur trouvée sert de clé pour l’étape suivante.'),
            question('q6', 'Perdus en mer', '''<p>Une table est mal réglée : les panneaux font tourner en rond. Heureusement, le paquet part de «!dep» avec un <b>TTL de «ttl»</b>, qui diminue de 1 à chaque saut. Le paquet est détruit quand le TTL atteint 0.</p><p>Sur <b>quelle île</b> est-il détruit ?</p>''',
                     'suivant = «d»\nile = "«!dep»"\nttl = «ttl»\nwhile ttl > 0:\n    ile = suivant[ile]\n    ttl = ttl - 1\nprint(ile)',
                     ['Il n’y a pas d’arrivée : la boucle s’arrête grâce au TTL.', 'Tant que `ttl > 0` : on passe à l’île suivante, et on retire 1.', 'Erreur classique : oublier de diminuer le TTL. La boucle serait infinie, comme le voyage du paquet.'],
                     depart='suivant = «d»\nile = "«!dep»"\nttl = «ttl»\n# À compléter\n\nprint(ile)', min=4, donnees=boucle,
                     erreurs=[('d = «d»\ni = "«!dep»"\nfor k in range(«ttl» - 1):\n    i = d[i]\nprint(i)', 'Il manque un saut : le paquet avance tant que le TTL est supérieur à 0.'), ('d = «d»\ni = "«!dep»"\nfor k in range(«ttl» + 1):\n    i = d[i]\nprint(i)', 'Il y a un saut de trop.')],
                     apres='Les boucles de routage existent vraiment, après une panne ou une erreur de réglage. Le TTL évite qu’elles saturent le réseau.'),
        ]),
        dict(t='La vigie', blocs=[
            lecon('Compter avec un dictionnaire', '<p>Pour compter plusieurs choses à la fois, on utilise un dictionnaire de compteurs. Si la clé existe, on ajoute 1. Sinon, on la crée.</p>',
                  'nb = {}\nfor c in "BANANE":\n    if c in nb:\n        nb[c] = nb[c] + 1\n    else:\n        nb[c] = 1\nprint(nb)', "{'B': 1, 'A': 2, 'N': 2, 'E': 1}"),
            question('q7', 'Une adresse pour chacun', '''<p>Un serveur DHCP distribue les adresses. Chaque navire se présente avec son identifiant (son adresse MAC, ici raccourcie).</p><ul><li>S’il est <b>nouveau</b>, il reçoit la prochaine adresse libre : 192.168.1.«b», puis la suivante, et ainsi de suite.</li><li>S’il est <b>déjà connu</b>, il garde son adresse.</li></ul>
<p>Affichez le <b>nombre d’adresses</b> distribuées, puis le <b>dernier nombre</b> de l’adresse donnée au dernier navire de la liste.</p>''',
                     'demandes = «l»\nbaux = {}\nlibre = «b»\nfor mac in demandes:\n    if mac not in baux:\n        baux[mac] = libre\n        libre = libre + 1\nprint(len(baux), baux[demandes[-1]])',
                     ['Il faut un dictionnaire (identifiant et adresse), et une variable pour la prochaine adresse libre.', 'Dans la boucle, n’agissez que si `mac not in baux` : rangez `libre`, puis augmentez-la de 1.', 'Erreur classique : donner une nouvelle adresse à chaque demande, même aux navires connus.'],
                     depart='demandes = «l»\nbaux = {}          # identifiant -> dernier nombre de l’adresse\nlibre = «b»\n# À compléter\n\nprint(len(baux), baux[demandes[-1]])', min=7, format='Deux nombres, séparés par une espace', donnees=dhcp,
                     erreurs=[('l = «l»\nprint(len(set(l)), «b» + len(l) - 1)', 'Un navire déjà connu doit garder son adresse : ne distribuez rien s’il est dans le dictionnaire.'), ('l = «l»\nprint(len(l), «b» + len(l) - 1)', 'Vous avez distribué une adresse à chaque demande, même aux navires déjà connus.')],
                     apres='C’est ce qui se passe quand votre téléphone rejoint un réseau Wi-Fi.'),
            question('q8', 'La mémoire du navigateur', '''<p>Voici les sites demandés, dans l’ordre. La <b>première</b> fois, il faut interroger le DNS, ce qui prend «c» ms. Le navigateur retient la réponse dans un <b>cache</b> : les fois suivantes prennent 1 ms.</p>
<p>Affichez le <b>temps total</b>, puis le <b>site le plus demandé</b>.</p>''',
                     'demandes = «l»\nnb = {}\ntemps = 0\nfor site in demandes:\n    if site in nb:\n        nb[site] = nb[site] + 1\n        temps = temps + 1\n    else:\n        nb[site] = 1\n        temps = temps + «c»\n\nmeilleur = demandes[0]\nfor site in nb:\n    if nb[site] > nb[meilleur]:\n        meilleur = site\nprint(temps, meilleur)',
                     ['Un seul dictionnaire suffit : le nombre de demandes par site. Une clé absente signifie « jamais demandé ».', 'Première boucle : compter et additionner les temps. Seconde boucle : chercher le maximum, avec un champion provisoire, comme au TP 5.', 'Erreur classique : chercher le maximum dans la première boucle. Les comptages ne sont pas encore terminés.'],
                     depart='demandes = «l»\nnb = {}\ntemps = 0\n# 1. compter et mesurer le temps\n\n# 2. chercher le site le plus demandé\n', min=10, format='Un nombre et un nom de site, séparés par une espace', donnees=journal,
                     erreurs=[('l = «l»\nprint(len(l) * «c», max(set(l), key=l.count))', 'Le site est juste, mais le cache n’est pas utilisé : une demande répétée ne prend que 1 ms.'), ('l = «l»\nprint(len(set(l)) * «c», max(set(l), key=l.count))', 'Le site est juste, mais il manque 1 ms pour chaque demande répétée.')],
                     apres='Les caches sont partout : navigateur, box, fournisseur d’accès. Ils rendent le Web plus rapide et évitent de surcharger les serveurs.'),
        ]),
        dict(t='Le cap des tempêtes', plus=True, blocs=[
            lecon('Un graphe et une file', '<p>Un réseau se représente par un dictionnaire de <b>listes</b> : chaque île est associée à ses voisines. Pour trouver le trajet le plus court en nombre de sauts, on explore par <b>vagues</b> : les voisines, puis les voisines des voisines…</p><p>Une liste sert de <b>file</b> d’attente : on ajoute à la fin avec `append`, on retire au début avec `pop(0)`.</p>',
                  'g = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}\nfile = ["A"]\nx = file.pop(0)\nfor v in g[x]:\n    file.append(v)\nprint(x, file)', "A ['B', 'C']"),
            question('q9', '★ Le plus court chemin', '''<p>Affichez le nombre minimal de sauts pour aller de «!dep» à «!arr», puis la <b>somme</b> des distances de toutes les îles depuis «!dep».</p><p>Gardez la distance de chaque île atteinte dans un dictionnaire : `distance = {"«!dep»": 0}`. Une île absente du dictionnaire n’a pas encore été atteinte.</p>''',
                     'g = «g»\ndistance = {"«!dep»": 0}\nfile = ["«!dep»"]\nwhile file != []:\n    x = file.pop(0)\n    for v in g[x]:\n        if v not in distance:\n            distance[v] = distance[x] + 1\n            file.append(v)\nprint(distance["«!arr»"], sum(distance.values()))',
                     ['Tant que la file n’est pas vide : retirez la première île, et regardez ses voisines.', 'Si la voisine v n’a pas encore de distance, elle vaut `distance[x] + 1`, et v rejoint la file.', 'Erreur classique : oublier de tester si l’île a déjà été atteinte. Le programme tournerait en rond.'],
                     depart='g = «!aff»\ndistance = {"«!dep»": 0}\nfile = ["«!dep»"]\nwhile file != []:\n    x = file.pop(0)\n    # À compléter\n\nprint(distance["«!arr»"], sum(distance.values()))', bug=True, min=9, format='Deux nombres, séparés par une espace', donnees=graphe,
                     apres='C’est le <b>parcours en largeur</b>. Il sert aussi à compter les degrés de séparation dans un réseau social.'),
            question('q10', '★ La hiérarchie des noms', '''<p>Aucun serveur ne connaît tous les noms. Le DNS est un <b>arbre</b>, qui se lit de <b>droite à gauche</b> : pour `www.nami.pirate`, on cherche d’abord `pirate`, puis `nami`, puis `www`.</p><p>L’arbre est un dictionnaire de dictionnaires. Écrivez `resoudre(arbre, nom)` et trouvez l’adresse de <b>«n»</b>.</p>''',
                     'arbre = «t»\n\ndef resoudre(arbre, nom):\n    m = nom.split(".")\n    for i in range(len(m) - 1, -1, -1):\n        arbre = arbre[m[i]]\n    return arbre\n\nprint(resoudre(arbre, "«!n»"))',
                     ['Découpez le nom, puis parcourez les morceaux en partant du dernier.', 'À chaque étape, on descend d’un niveau : `arbre = arbre[morceau]`. Pour parcourir à l’envers : `reversed(m)`.', 'Erreur classique : lire le nom de gauche à droite. La clé `www` n’existe pas au premier niveau.'],
                     depart='arbre = «!aff»\n\ndef resoudre(arbre, nom):\n    m = nom.split(".")\n    # À compléter\n    ...\n\nprint(resoudre(arbre, "«!n»"))', min=7, donnees=arbre,
                     apres='Les vrais serveurs s’organisent ainsi : les serveurs racine, puis ceux de chaque extension (.fr, .org), puis ceux de chaque domaine.'),
            question('q11', '★ Les routeurs se parlent', '''<p>Votre table `m` donne le coût pour atteindre chaque île. Une île voisine, à laquelle on accède pour un coût de <b>«c»</b>, vous envoie sa propre table `v`. Passer par elle coûte donc «c» + v[destination].</p><p>Mettez votre table à jour : si c’est moins cher, ou si la destination est nouvelle, adoptez cette route. Affichez le <b>nombre de changements</b>, puis la <b>somme</b> des coûts de votre table.</p>''',
                     'm = «m»\nv = «v»\nnb = 0\nfor d in v:\n    cout = «c» + v[d]\n    if d not in m or cout < m[d]:\n        m[d] = cout\n        nb = nb + 1\nprint(nb, sum(m.values()))',
                     ['Parcourez la table de la voisine, et calculez le coût en passant par elle.', 'La condition : `d not in m or cout < m[d]`. L’ordre compte, car `m[d]` n’existe pas si la destination est nouvelle.', 'Erreur classique : comparer `v[d]` au lieu de `«c» + v[d]`. Il faut d’abord rejoindre la voisine.'],
                     depart='m = «m»\nv = «v»\nnb = 0\n# À compléter\n\nprint(nb, sum(m.values()))', min=7, format='Deux nombres, séparés par une espace', donnees=vecteur,
                     erreurs=[('m = «m»\nv = «v»\nn = 0\nfor d in v:\n    if d not in m or v[d] < m[d]:\n        m[d] = v[d]\n        n += 1\nprint(n, sum(m.values()))', 'Vous avez oublié le coût pour rejoindre l’île voisine.'), ('m = «m»\nv = «v»\nn = 0\nfor d in v:\n    if d in m and «c» + v[d] < m[d]:\n        m[d] = «c» + v[d]\n        n += 1\nprint(n, sum(m.values()))', 'Il manque la destination nouvelle, absente de votre table.')],
                     apres='En répétant ces échanges, tous les routeurs finissent par connaître les meilleures routes. C’est le principe du protocole RIP.'),
            question('q12', '★ Un colis dans un colis', '''<p>Un message voyage dans plusieurs <b>enveloppes</b> emboîtées : HTTP dans TCP, TCP dans IP, IP dans Ethernet… Ici, chaque enveloppe est un dictionnaire avec deux clés : `"taille"` (en octets) et `"contenu"`, qui est soit une autre enveloppe, soit le message final, un texte.</p><p>Écrivez une fonction <b>récursive</b> `total(p)` qui renvoie la somme des tailles des enveloppes. `type(p) == str` est vrai si p est un texte.</p>''',
                     'p = «p»\n\ndef total(p):\n    if type(p) == str:\n        return 0\n    return p["taille"] + total(p["contenu"])\n\nprint(total(p))',
                     ['Le cas de base : p est le message final. Combien d’octets d’enveloppe reste-t-il ?', 'Sinon : la taille de cette enveloppe, plus le total de son contenu.', 'Erreur classique : oublier le cas de base. Python essaierait de lire `"taille"` dans un texte.'],
                     depart='p = «p»\n\ndef total(p):\n    # À compléter : cas de base, puis appel récursif\n    ...\n\nprint(total(p))', min=6, donnees=emb,
                     erreurs=[('print(«p»["taille"])', 'C’est seulement l’enveloppe extérieure.')],
                     apres='Cet emboîtement s’appelle l’<b>encapsulation</b>. Chaque couche du réseau ajoute ses informations sans regarder celles des autres.'),
        ]),
    ],
    cours=[
        cours('dico', 'Le dictionnaire', '''<table><thead><tr><th>Écriture</th><th>Effet</th></tr></thead><tbody><tr><td>`d = {}`</td><td>dictionnaire vide</td></tr><tr><td>`d["Nami"]`</td><td>lit la valeur ; `KeyError` si la clé n’existe pas</td></tr><tr><td>`d["Nami"] = 366`</td><td>ajoute ou remplace</td></tr><tr><td>`"Nami" in d`</td><td>la clé existe-t-elle ?</td></tr><tr><td>`for cle in d:`</td><td>parcourt les clés</td></tr><tr><td>`len(d)`</td><td>nombre de clés</td></tr></tbody></table><div class="retain"><b>À retenir.</b> Liste : quand l’ordre compte. Dictionnaire : quand on cherche par un nom.</div>'''),
        cours('dns', 'Le DNS', '''<p>Les machines utilisent des adresses IP, les humains préfèrent des noms. Le <b>DNS</b> fait la traduction.</p><ol><li>Vous tapez un nom de domaine.</li><li>Le navigateur demande l’adresse au DNS, sauf s’il l’a déjà en mémoire (cache).</li><li>Il contacte le serveur grâce à son adresse IP.</li></ol>'''),
        cours('routage', 'Le routage', '''<p>Une <b>table de routage</b> associe un réseau au prochain routeur. Aucun routeur ne connaît le chemin complet.</p><ul><li>Réseau connu : on suit la table.</li><li>Réseau inconnu : route par défaut (la passerelle).</li><li>Si un câble est coupé, les tables sont mises à jour et les paquets passent ailleurs.</li></ul>'''),
        cours('compter', 'Compter avec un dictionnaire', '''<pre>nb = {}
for x in liste:
    if x in nb:
        nb[x] = nb[x] + 1
    else:
        nb[x] = 1</pre><p>Une boucle sur la liste suffit, même avec des milliers de valeurs différentes.</p>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Graphe</b> : un dictionnaire de listes de voisins.</li><li><b>Parcours en largeur</b> : avec une file, il donne le chemin le plus court en nombre de sauts.</li><li><b>Dictionnaires emboîtés</b> : `arbre["fr"]["lycee"]`.</li><li><b>Encapsulation</b> : chaque couche du réseau emballe la précédente.</li></ul>'''),
    ],
    quiz=[
        quiz('Avec `d = {"a": 3, "b": 5}`, que vaut `d["b"]` ?', ['"b"', '5', '1', 'Une erreur'], 1, 'On lit la valeur rangée sous la clé "b".'),
        quiz('Que fait `d["c"] = 9` si la clé "c" n’existe pas ?', ['Une erreur', 'Elle est créée', 'Rien', 'La dernière clé est remplacée'], 1, 'Écrire crée la clé. C’est lire une clé absente qui provoque une erreur.'),
        quiz('À quoi sert le DNS ?', ['À chiffrer les échanges', 'À trouver l’adresse IP d’un nom de domaine', 'À distribuer les adresses IP', 'À choisir la route'], 1, 'C’est l’annuaire d’Internet.'),
        quiz('Que contient une table de routage ?', ['Le chemin complet vers chaque machine', 'Le prochain routeur pour chaque réseau', 'La liste des sites web', 'Les mots de passe'], 1, 'Chaque routeur ne connaît que l’étape suivante.'),
        quiz('Que parcourt `for x in d:` si d est un dictionnaire ?', ['Les valeurs', 'Les clés', 'Les indices', 'Les paires'], 1, 'La valeur est alors `d[x]`.'),
        quiz('`"Zoro" in d` est vrai si…', ['Zoro est une clé', 'Zoro est une valeur', 'd contient un texte', 'd n’est pas vide'], 0, 'Le test porte sur les clés.'),
        quiz('Pourquoi un navigateur garde-t-il les réponses du DNS ?', ['Pour surveiller l’utilisateur', 'Pour éviter de redemander à chaque fois', 'Parce que c’est obligatoire', 'Pour chiffrer'], 1, 'C’est un cache : il fait gagner du temps.'),
        quiz('Un câble sous-marin est coupé. Que deviennent les paquets ?', ['Internet s’arrête', 'Ils passent par d’autres routes, si elles existent', 'Ils attendent la réparation', 'Ils changent d’adresse'], 1, 'Les routeurs mettent leurs tables à jour.'),
        quiz('★ Dans une file, on ajoute à la fin et on retire…', ['à la fin', 'au début', 'au milieu', 'au hasard'], 1, 'Premier arrivé, premier servi.'),
    ])
