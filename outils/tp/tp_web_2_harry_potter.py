from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Un hibou apporte un journal, au-dessus d’un château au petit matin">' + ciel('#3b4f8f', '#f3b88b') + '''
<circle cx="700" cy="112" r="40" fill="#ffe6a8"/><path d="M0 128q160-46 330-14t330-10 300 6v60H0z" fill="#2d3357"/><path d="M0 146q240-22 480-4t480-2v30H0z" fill="#1d2140"/>
<g fill="#1d2140"><path d="M782 124V72h20v52zM826 124V50h26v74zM876 124V80h20v44zM790 124v-26h100v26z"/><path d="M778 72l14-26 14 26zM822 50l17-34 17 34zM872 80l14-24 14 24z"/></g><g fill="#ffd66b"><path d="M789 84h6v10h-6zM836 66h7v12h-7zM836 90h7v10h-7zM883 92h6v9h-6z"/></g>
<g transform="translate(330 66)"><path d="M0 6q-58-58-128-34 20 8 26 18-20-2-32 4 30 8 48 18-16 4-24 12 60 12 110-4zM0 6q58-58 128-34-20 8-26 18 20-2 32 4-30 8-48 18 16 4 24 12-60 12-110-4z" fill="#a9794a"/><ellipse cx="0" cy="18" rx="25" ry="32" fill="#c9a06a"/><path d="M-22-14l6-16 14 10h4l14-10 6 16z" fill="#a9794a"/><circle cx="-9" cy="-4" r="9" fill="#fff"/><circle cx="9" cy="-4" r="9" fill="#fff"/><circle cx="-8" cy="-3" r="4" fill="#26180c"/><circle cx="8" cy="-3" r="4" fill="#26180c"/><path d="M-4 3h8l-4 8z" fill="#e39a2e"/><path d="M-8 48v10M8 48v10" stroke="#e39a2e" stroke-width="4"/></g>
<g transform="translate(330 134) rotate(-4)"><path d="M-56-16h112v36H-56z" fill="#f7efd9" stroke="#8a7347" stroke-width="2"/><path d="M-46-8h54" stroke="#3a3122" stroke-width="5"/><path d="M-46 2h54M-46 10h40" stroke="#8a7f68" stroke-width="2.5"/><path d="M18-8h30v20H18z" fill="#9aa7c7"/></g>
<g font-family="ui-monospace,monospace" font-size="18" fill="#dfe6ff" opacity=".6"><text x="40" y="52">&lt;h1&gt;</text><text x="560" y="48">&lt;/p&gt;</text><text x="90" y="104">&lt;a&gt;</text></g></svg>'''

NOMS = ['Harry', 'Hermione', 'Ron', 'Luna', 'Neville', 'Ginny', 'Drago', 'Cho']
OBJ = ['Nimbus', 'Hibou', 'Chaudron', 'Baguette', 'Grimoire', 'Cape', 'Vif', 'Carte', 'Plume', 'Miroir']
BAL = 'def balise(nom, contenu):\n    return "<" + nom + ">" + contenu + "</" + nom + ">"\n'

def prix(r):
    a, b = r.sample(OBJ, 2); s = r.choice([20, 50, 100]); l = [(a, r.randint(s + 1, 2 * s)), (b, r.choice([s, r.randint(3, s - 1)]))]; r.shuffle(l)
    return dict(a=l[0][0], pa=l[0][1], b=l[1][0], pb=l[1][1], s=s)

def serveur(r):
    ch = r.sample(['/une', '/sport', '/meteo', '/potins', '/jeux', '/annonces', '/emploi'], 6)
    pages = {'/': 'Accueil', ch[0]: 'A', ch[1]: 'B', ch[2]: 'C'}; dep = {ch[3]: ch[0], ch[4]: r.choice(ch[1:3])}
    l = [r.choice(ch[:3]), ch[3], ch[5], r.choice(['/', ch[4], '/secret'])]; r.shuffle(l)
    return dict(p=pages, d=dep, l=l, a=l[0], b=l[1], c=l[2], e=l[3])

def visites(r):
    s = ['Balais', 'Bonbons', 'Farces', 'Robes', 'Livres', 'Potions']; c = r.sample(range(100, 999), 4); x = c[0]; t = r.sample(s, r.randint(3, 4))
    l = [(x, y) for y in t] + [(x, r.choice(t)) for _ in range(2)] + [(r.choice(c[1:]), r.choice(s)) for _ in range(6)]; r.shuffle(l)
    return dict(l=l, x=x)

MOTS = ['balai', 'potion', 'dragon', 'match', 'examen', 'tempete', 'banquet', 'troll']
def corpus(r, n=6, k=5):
    return {f'p{i}': ' '.join(r.choice(MOTS) for _ in range(r.randint(k, k + 3))) for i in range(1, n + 1)}
def index(r):
    while True:
        d = corpus(r); m = r.choice(MOTS); q = [p for p in d if m in d[p].split()]
        if 2 <= len(q) <= 5 and any(d[p].split().count(m) > 1 for p in q): return dict(d=d, m=m, aff='{\n    ' + ',\n    '.join(f'{k!r}: {v!r}' for k, v in d.items()) + '\n}')
def moteur(r):
    while True:
        d = corpus(r, 6, 6); a, b = r.sample(MOTS, 2); pop = {p: r.randint(0, 6) for p in d}
        sc = {p: 5 * (d[p].split().count(a) + d[p].split().count(b)) + pop[p] for p in d}; o = sorted(sc.values())
        m = {p: sc[p] - pop[p] for p in d}
        if o[-1] > o[-2] and max(m, key=m.get) != max(sc, key=sc.get): return dict(d=d, a=a, b=b, pop=pop, aff='{\n    ' + ',\n    '.join(f'{k!r}: {v!r}' for k, v in d.items()) + '\n}')

def robot(r):
    n = r.sample(['une', 'sport', 'meteo', 'potins', 'jeux', 'annonces', 'emploi', 'archives', 'contact', 'dessins'], 10); g = {x: [] for x in n}; k = r.randint(5, 8)
    for i in range(1, k): g[n[r.randrange(i)]].append(n[i])
    for i in range(k, 10): g[n[i]].append(n[r.randrange(k)])
    for _ in range(4): a, b = r.sample(n[:k], 2); g[a].append(b) if b not in g[a] else None
    l = list(g.items()); r.shuffle(l); return dict(g=dict(l), dep=n[0], aff='{\n    ' + ',\n    '.join(f'{a!r}: {b!r}' for a, b in l) + '\n}')

def rank(r):
    n = ['A', 'B', 'C', 'D']; g = {x: r.sample([y for y in n if y != x], r.randint(1, 3)) for x in n}
    k = r.randint(5, 12); s = {x: 1 for x in n}
    for _ in range(k):
        q = {x: sum(s[p] / len(g[p]) for p in g if x in g[p]) for x in n}; s = {x: 0.15 + 0.85 * q[x] for x in n}
    c = [x for x in n if abs(s[x] - 1) > .02 and s[x] > .2]
    return dict(g=g, n=k, x=r.choice(c)) if c else rank(r)

def arts(r):
    t = r.sample(['Dragon', 'Banquet', 'Match', 'Troll', 'Hibou', 'Potion', 'Examen', 'Tempete'], 6); return dict(l=[{'titre': x, 'vues': v} for x, v in zip(t, r.sample(range(20, 900), 6))])

def commentaire(r):
    a, b = r.sample(NOMS, 2); return dict(t=r.choice([f'<b>{a} & {b}</b>', f'{a} > {b} & <i>moi</i>', f'<script>{a}()</script> & {b}', f'<img src={a}> & {b}', f'{a} & {b} <3 <u>Poudlard</u>']))

TP = dict(
    numero=2, label='TP Web 2', titre='La Gazette du sorcier', univers='Harry Potter', court='TPW2',
    desc='TP de Python en ligne pour la seconde, dans l’univers de Harry Potter : fabriquer une page HTML, répondre comme un serveur et construire un moteur de recherche, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>La Gazette du sorcier passe au Web. Plus question d’écrire chaque page à la main : c’est un <b>programme</b> qui les fabrique, comme pour presque tous les sites que vous consultez. Vous allez produire du HTML, répondre aux demandes des lecteurs, puis construire un petit moteur de recherche. Les notions viennent de l’atelier <a href="activite_snt_Web.html">Web</a>.</p>',
    notions=['Fabriquer du <b>HTML</b> avec des fonctions', 'Assembler une page à partir de listes', 'Comprendre le rôle du <b>serveur</b> : codes 200, 301, 404', 'Utiliser un <b>dictionnaire de listes</b> : l’index d’un moteur', 'Classer des résultats'],
    acquis=['fonctions', 'f-strings', 'dictionnaires', 'parcours de listes'],
    parties=[
        dict(t='L’atelier d’imprimerie', blocs=[
            lecon('Une fonction qui écrit du HTML', '<p>Une balise encadre un contenu. Une fonction peut l’écrire à notre place. Comme elle renvoie un texte, son résultat peut servir de contenu à une autre balise.</p>',
                  BAL + '\nprint(balise("h1", "La Gazette"))\nprint(balise("p", "Page " + balise("b", "1")))', '<h1>La Gazette</h1>\n<p>Page <b>1</b></p>'),
            question('q1', 'Balises gigognes', '''<p><b>Sans ordinateur</b>, qu’affiche ce programme ? Écrivez le HTML exact, avec les chevrons.</p>''',
                     BAL + '\nx = balise("«!i»", "«!a»")\nprint(balise("«!e»", x + " et «!b»"))',
                     ['Calculez d’abord x. C’est le contenu du second appel.', 'Le second appel encadre tout : x, puis « et «!b» ».', 'Erreur classique : oublier une balise fermante, ou les fermer dans le mauvais ordre.'],
                     depart=BAL + '\nx = balise("«!i»", "«!a»")\nprint(balise("«!e»", x + " et «!b»"))', mode='tete', min=4, format='Le HTML sur une ligne',
                     donnees=lambda r: (lambda n: dict(a=n[0], b=n[1], i=r.choice(['b', 'i', 'em']), e=r.choice(['p', 'h1', 'h2', 'li'])))(r.sample(NOMS, 2)),
                     erreurs=[('print("<«!e»><«!i»>«!a» et «!b»</«!i»></«!e»>")', 'x contient seulement «!a». Le reste n’est pas dans la balise intérieure.'), ('print("<«!i»>«!a»</«!i»><«!e»> et «!b»</«!e»>")', 'x fait partie du contenu de la balise extérieure.')],
                     apres='La balise ouverte en dernier est fermée en premier, comme des boîtes gigognes.'),
            question('q2', 'Fabriquer un lien', '''<p>Un lien s’écrit `<a href="adresse">texte</a>`. Écrivez la fonction `lien(adresse, texte)`, et affichez `lien("«!u»", "«!t»")`.</p><p>Le HTML contient des guillemets : entourez vos textes d’apostrophes, `\'<a href="\'`.</p>''',
                     'def lien(adresse, texte):\n    return \'<a href="\' + adresse + \'">\' + texte + "</a>"\n\nprint(lien("«!u»", "«!t»"))',
                     ['Découpez le résultat en cinq morceaux : ce qui est fixe, et ce qui change.', 'Les morceaux fixes sont `\'<a href="\'`, `\'">\'` et `\'</a>\'`.', 'Erreur classique : échanger l’adresse et le texte. L’adresse est dans la balise, le texte est visible à l’écran.'],
                     depart='def lien(adresse, texte):\n    return ...\n\nprint(lien("«!u»", "«!t»"))', min=5, format='Le HTML sur une ligne (copier-coller conseillé)',
                     donnees=lambda r: dict(u=r.choice(['/une', '/sport', '/meteo', '/potins', '/jeux', '/annonces']) + '/' + str(r.randint(2, 99)), t=r.choice(['Lire la suite', 'Voir les photos', 'Le match', 'Tous les articles', 'La recette', 'En savoir plus'])),
                     erreurs=[('print("<a href=" + "«!t»" + ">" + "«!u»" + "</a>")', 'L’adresse et le texte sont échangés.'), ('print("<a href=" + "«!u»" + ">" + "«!t»")', 'Il manque la balise fermante, `</a>`.')],
                     apres='Avec une f-string : `f\'<a href="{adresse}">{texte}</a>\'`.'),
            question('q3', 'Le sommaire', '''<p>Un sommaire est une liste à puces : `<ul>` au début, un `<li>…</li>` par élément, et `</ul>` à la fin. Écrivez la fonction `liste(elements)`, qui renvoie ce HTML sur une seule ligne, sans espace entre les balises. Affichez `liste(«l»)`.</p>''',
                     'def liste(elements):\n    html = "<ul>"\n    for x in elements:\n        html = html + "<li>" + x + "</li>"\n    return html + "</ul>"\n\nprint(liste(«l»))',
                     ['C’est un accumulateur de texte : il commence par `"<ul>"`.', 'Dans la boucle, ajoutez `"<li>" + x + "</li>"`. Ajoutez `"</ul>"` après la boucle.', 'Erreur classique : placer `<ul>` dans la boucle. On créerait une liste par élément.'],
                     depart='def liste(elements):\n    html = "<ul>"\n    # À compléter\n    return html\n\nprint(liste(«l»))', min=6, format='Le HTML sur une ligne (copier-coller conseillé)', donnees=lambda r: dict(l=r.sample(OBJ, 3)),
                     erreurs=[('print("".join("<ul><li>" + x + "</li></ul>" for x in «l»))', 'Vous avez créé une liste par élément : sortez `<ul>` et `</ul>` de la boucle.'), ('print("<ul>" + "".join("<li>" + x + "</li>" for x in «l»))', 'Il manque `</ul>` à la fin.')],
                     apres='Ajoutez un élément à la liste Python, et la page se met à jour toute seule. C’est tout l’intérêt d’un site généré par un programme.'),
            question('q4', 'Les objets rares', '''<p>Dans les petites annonces, un objet qui coûte <b>plus de «s»</b> gallions doit apparaître en doré. Le CSS s’en charge, à condition que la balise porte la classe « rare » : `<li class="rare">Nimbus</li>`. Les autres objets gardent un simple `<li>`.</p>
<p>Écrivez la fonction `annonce(nom, prix)`. Affichez, avec un seul `print`, `annonce("«!a»", «pa»)` et `annonce("«!b»", «pb»)`.</p>''',
                     'def annonce(nom, prix):\n    if prix > «s»:\n        return \'<li class="rare">\' + nom + "</li>"\n    else:\n        return "<li>" + nom + "</li>"\n\nprint(annonce("«!a»", «pa»), annonce("«!b»", «pb»))',
                     ['Seule la balise ouvrante change : un `if` suffit.', 'Attention aux guillemets : `\'<li class="rare">\'` est entouré d’apostrophes.', 'Erreur classique : confondre « plus de «s» » et « au moins «s» ».'],
                     depart='def annonce(nom, prix):\n    # À compléter\n    ...\n\nprint(annonce("«!a»", «pa»), annonce("«!b»", «pb»))', min=5, format='Les deux balises, séparées par une espace', donnees=prix,
                     erreurs=[('f = lambda n, p: "<li class=rare>" + n + "</li>"\nprint(f("«!a»", «pa»), f("«!b»", «pb»))', 'Un seul des deux objets coûte plus de «s» gallions.'), ('f = lambda n, p: "<li>" + n + "</li>" if p > «s» else "<li class=rare>" + n + "</li>"\nprint(f("«!a»", «pa»), f("«!b»", «pb»))', 'La condition est à l’envers : la classe « rare » est pour les objets chers.')],
                     apres='Le HTML dit que l’objet est rare. Le CSS décide que « rare » s’affiche en doré. On peut changer l’un sans toucher à l’autre.'),
        ]),
        dict(t='Le serveur', blocs=[
            question('q5', 'Répondre aux lecteurs', '''<p>Un serveur reçoit un chemin et renvoie un code :</p><ul><li>`200` si le chemin est une clé de `pages` ;</li><li>`301` s’il est une clé de `demenagees` (la page a changé d’adresse) ;</li><li>`404` sinon.</li></ul><p>Écrivez la fonction `code(chemin)`. Affichez, avec un seul `print`, le code pour «a», «b», «c» et «e».</p>''',
                     'pages = «p»\ndemenagees = «d»\n\ndef code(chemin):\n    if chemin in pages:\n        return 200\n    elif chemin in demenagees:\n        return 301\n    else:\n        return 404\n\nprint(code("«!a»"), code("«!b»"), code("«!c»"), code("«!e»"))',
                     ['Pour savoir si une clé existe dans un dictionnaire : `chemin in pages`.', 'Trois cas, donc `if`, `elif`, `else`.', 'Erreur classique : chercher la <b>nouvelle</b> adresse dans `demenagees`. L’ancienne adresse est la clé, la nouvelle est la valeur.'],
                     depart='pages = «p»\ndemenagees = «d»\n\ndef code(chemin):\n    # À compléter\n    ...\n\nprint(code("«!a»"), code("«!b»"), code("«!c»"), code("«!e»"))', min=5, format='Quatre codes, séparés par des espaces', donnees=serveur,
                     erreurs=[('print(*[200 if x in «p» else 404 for x in «l»])', 'Vous avez oublié les pages déménagées, qui répondent 301.'), ('print(*[200 if x in «p» or x in «d» else 404 for x in «l»])', 'Une page déménagée répond 301 : le navigateur doit faire une deuxième demande.')],
                     apres='Avec un code 301, le navigateur envoie aussitôt une seconde demande à la nouvelle adresse. L’utilisateur ne s’en aperçoit pas.'),
            question('q6', 'Le mouchard', '''<p>Une régie publicitaire est présente sur plusieurs boutiques du Chemin de Traverse. Elle a déposé un <b>cookie</b> numéroté dans chaque navigateur. Voici son journal : des couples `(numéro du cookie, boutique)`.</p><p>Affichez la liste des boutiques visitées par le navigateur <b>«x»</b>, dans l’ordre de la première visite et <b>sans doublon</b>. `for c, b in journal:` donne directement les deux valeurs de chaque couple.</p>''',
                     'journal = «l»\nprofil = []\nfor c, b in journal:\n    if c == «x» and b not in profil:\n        profil.append(b)\nprint(profil)',
                     ['Il y a deux conditions : le bon cookie, et une boutique qui n’est pas encore dans la liste.', 'Reliez-les par `and` : `c == «x» and b not in profil`.', 'Erreur classique : oublier d’éviter les doublons. La même boutique apparaîtrait plusieurs fois.'],
                     depart='journal = «l»\nprofil = []\nfor c, b in journal:\n    # À compléter\n    ...\nprint(profil)', min=5, format='La liste affichée, avec ou sans les crochets', donnees=visites,
                     erreurs=[('print([b for c, b in «l» if c == «x»])', 'Il reste des doublons : n’ajoutez une boutique que si elle est absente de la liste.'), ('l = []\nfor c, b in «l»:\n    if b not in l: l.append(b)\nprint(l)', 'Ce sont les boutiques de tous les navigateurs. Ne gardez que le cookie «x».')],
                     apres='La régie ignore votre nom, mais elle connaît vos goûts. C’est le principe du <b>cookie tiers</b>, que l’on peut refuser.'),
        ]),
        dict(t='Le moteur de recherche', blocs=[
            lecon('Un dictionnaire de listes', '<p>Un moteur ne relit pas tout le Web à chaque recherche. Il a préparé un <b>index</b> : pour chaque mot, la liste des pages qui le contiennent. En Python : un dictionnaire dont les valeurs sont des listes.</p>',
                  'index = {"dragon": ["p1"]}\nindex["dragon"].append("p4")\nindex["balai"] = []\nindex["balai"].append("p2")\nprint(index)', "{'dragon': ['p1', 'p4'], 'balai': ['p2']}"),
            question('q7', 'Construire l’index', '''<p>Voici les pages de la Gazette. Construisez l’index : pour chaque mot, la liste des pages où il apparaît, <b>sans répéter</b> une page. Affichez `index["«!m»"]`.</p>''',
                     'pages = «d»\nindex = {}\nfor p in pages:\n    for mot in pages[p].split():\n        if mot not in index:\n            index[mot] = []\n        if p not in index[mot]:\n            index[mot].append(p)\nprint(index["«!m»"])',
                     ['Deux boucles imbriquées : les pages, puis les mots de chaque page, obtenus avec `pages[p].split()`.', 'Si le mot n’est pas dans l’index, créez une liste vide. Ensuite, ajoutez la page si elle n’y est pas déjà.', 'Erreur classique : écrire `index[mot] = [p]` à chaque fois. Seule la dernière page serait gardée.'],
                     depart='pages = «!aff»\nindex = {}\nfor p in pages:\n    for mot in pages[p].split():\n        # À compléter\n        ...\nprint(index["«!m»"])', min=8, format='La liste affichée, avec ou sans les crochets', donnees=index,
                     erreurs=[('print([p for p, t in «d».items() for m in t.split() if m == "«!m»"])', 'Une page apparaît plusieurs fois : vérifiez qu’elle n’est pas déjà dans la liste.'), ('print([p for p, t in «d».items() if "«!m»" in t.split()][-1:])', 'Il ne reste que la dernière page : utilisez `append` au lieu de remplacer la liste.')],
                     apres='L’index d’un vrai moteur contient des centaines de milliards de pages. Grâce à lui, la réponse arrive en moins d’une seconde.'),
            question('q8', 'Classer les résultats', '''<p>Un lecteur cherche « «!a» «!b» ». Le score d’une page est :</p><p>5 × (nombre d’apparitions de « «!a» » + nombre d’apparitions de « «!b» ») + popularité</p>
<p>La popularité, donnée dans le dictionnaire `pop`, est le nombre de liens qui mènent à la page. Affichez la <b>meilleure page</b>, puis son <b>score</b>.</p>''',
                     'pages = «d»\npop = «pop»\n\ndef score(p):\n    mots = pages[p].split()\n    return 5 * (mots.count("«!a»") + mots.count("«!b»")) + pop[p]\n\nmeilleure = "p1"\nfor p in pages:\n    if score(p) > score(meilleure):\n        meilleure = p\nprint(meilleure, score(meilleure))',
                     ['Écrivez une fonction `score(p)`, et testez-la sur une page avant de continuer.', '`mots.count("«!a»")` compte dans une liste. Cherchez ensuite le maximum, avec un champion provisoire.', 'Erreur classique : oublier les parenthèses. Le 5 doit multiplier la somme des deux nombres.'],
                     depart='pages = «!aff»\npop = «pop»\n\ndef score(p):\n    mots = pages[p].split()\n    # À compléter\n    ...\n\n# À compléter : chercher la meilleure page\n', min=9, format='Le nom de la page et son score, séparés par une espace', donnees=moteur,
                     erreurs=[('d = «d»\ns = {p: 5 * (d[p].split().count("«!a»") + d[p].split().count("«!b»")) for p in d}\nk = max(s, key=s.get)\nprint(k, s[k])', 'La popularité n’a pas été ajoutée.'), ('d = «d»\nq = «pop»\ns = {p: 5 * d[p].split().count("«!a»") + d[p].split().count("«!b»") + q[p] for p in d}\nk = max(s, key=s.get)\nprint(k, s[k])', 'Il manque des parenthèses : 5 multiplie la somme des deux nombres.')],
                     apres='Changez le 5 en 1 : le classement change. Choisir la formule, c’est choisir ce que les gens verront en premier.'),
            lecon('Votre Gazette en vrai', '<p>Ce programme fabrique une page complète. Complétez-la avec vos titres, exécutez-la dans Basthon, puis copiez le résultat dans le <b>code HTML</b> de l’atelier <a href="activite_snt_Web.html">Web</a> (activité « HTML et CSS ») : votre page apparaît. Ici, pas de réponse à saisir.</p>',
                  BAL + '\ntitres = ["Un dragon à Gringotts", "Match reporté"]\npage = balise("h1", "La Gazette du sorcier")\nfor t in titres:\n    page = page + balise("h2", t) + balise("p", "Lire la suite")\nprint(page)'),
        ]),
        dict(t='Magie avancée', plus=True, blocs=[
            question('q9', '★ Le commentaire piégé', '''<p>Un lecteur malveillant écrit du HTML dans un commentaire. Affiché tel quel, son code s’exécuterait chez tous les lecteurs. Il faut donc <b>échapper</b> trois caractères : `&` devient `&amp;`, `<` devient `&lt;` et `>` devient `&gt;`.</p><p>Écrivez la fonction `echapper(texte)`, puis affichez le résultat pour : `«!t»`</p>''',
                     'def echapper(texte):\n    texte = texte.replace("&", "&amp;")\n    texte = texte.replace("<", "&lt;")\n    texte = texte.replace(">", "&gt;")\n    return texte\n\nprint(echapper("«!t»"))',
                     ['Trois `replace`, l’un après l’autre. Mais l’ordre a de l’importance.', 'Commencez par `&`. Sinon, que deviendrait le `&` de `&lt;` ?', 'Erreur classique : remplacer `&` en dernier. On obtiendrait `&amp;lt;`.'],
                     depart='def echapper(texte):\n    # À compléter\n    ...\n\nprint(echapper("«!t»"))', min=6, format='Le texte affiché (copier-coller conseillé)', donnees=commentaire,
                     erreurs=[('print("«!t»".replace("<", "&lt;").replace(">", "&gt;").replace("&", "&amp;"))', 'Vous avez remplacé `&` en dernier : les `&` que vous veniez d’ajouter ont été modifiés aussi.')],
                     apres='Oublier cette étape crée une faille <b>XSS</b>, l’une des plus fréquentes du Web.'),
            question('q10', '★ Le robot explorateur', '''<p>Ce dictionnaire donne les liens présents dans chaque page. Le robot part de la page « «!dep» » et suit tous les liens. Affichez le nombre de pages <b>découvertes</b> (départ compris), puis le nombre de pages <b>invisibles</b> pour lui.</p>''',
                     'liens = «g»\nvues = ["«!dep»"]\nfile = ["«!dep»"]\nwhile file != []:\n    p = file.pop(0)\n    for q in liens[p]:\n        if q not in vues:\n            vues.append(q)\n            file.append(q)\nprint(len(vues), len(liens) - len(vues))',
                     ['C’est le parcours en largeur du TP Internet 2 : une file de pages à visiter, et la liste des pages déjà vues.', 'Retirez une page avec `file.pop(0)`. Ajoutez à la file chacun de ses liens, s’il n’a pas encore été vu.', 'Erreur classique : oublier de noter les pages vues. Le robot tournerait en rond.'],
                     depart='liens = «!aff»\nvues = ["«!dep»"]\nfile = ["«!dep»"]\n# À compléter\n\nprint(len(vues), len(liens) - len(vues))', min=7, format='Deux nombres, séparés par une espace', donnees=robot,
                     erreurs=[('g = «g»\nprint(1 + len(g["«!dep»"]), len(g) - 1 - len(g["«!dep»"]))', 'Vous vous êtes arrêté aux liens de la première page. Il faut aussi suivre ceux des pages découvertes.')],
                     apres='Ces pages invisibles existent bien : elles font partie du Web profond.'),
            question('q11', '★ La popularité qui circule', '''<p>L’idée qui a fait le succès de Google : un lien venant d’une page populaire vaut davantage. Chaque page part avec un score de 1. À chaque tour, elle partage son score <b>à parts égales</b> entre les pages vers lesquelles elle pointe. Le nouveau score d’une page est `0.15 + 0.85 * reçu`.</p><p>Calculez <b>«n» tours</b>, puis affichez le score de «!x», arrondi avec `round(s, 3)`.</p>''',
                     'liens = «g»\nscore = {"A": 1, "B": 1, "C": 1, "D": 1}\nfor tour in range(«n»):\n    recu = {"A": 0, "B": 0, "C": 0, "D": 0}\n    for p in liens:\n        for q in liens[p]:\n            recu[q] = recu[q] + score[p] / len(liens[p])\n    for p in score:\n        score[p] = 0.15 + 0.85 * recu[p]\nprint(round(score["«!x»"], 3))',
                     ['À chaque tour : un dictionnaire `recu` remis à zéro, puis une distribution, puis le calcul des nouveaux scores.', 'La page p donne `score[p] / len(liens[p])` à chacune des pages de `liens[p]`.', 'Erreur classique : modifier `score` pendant la distribution. Il faut attendre la fin du partage.'],
                     depart='liens = «g»\nscore = {"A": 1, "B": 1, "C": 1, "D": 1}\nfor tour in range(«n»):\n    recu = {"A": 0, "B": 0, "C": 0, "D": 0}\n    # 1. chaque page partage son score\n\n    # 2. nouveaux scores\n\nprint(round(score["«!x»"], 3))', min=9, donnees=rank,
                     erreurs=[('g = «g»\ns = {k: 1 for k in "ABCD"}\nfor t in range(«n»):\n    r = {k: 0 for k in "ABCD"}\n    for p in g:\n        for q in g[p]: r[q] += s[p]\n    s = {k: 0.15 + 0.85 * r[k] for k in r}\nprint(round(s["«!x»"], 3))', 'Chaque page doit <b>partager</b> son score : divisez par le nombre de ses liens.'), ('g = «g»\ns = {k: 1 for k in "ABCD"}\nfor t in range(«n» - 1):\n    r = {k: 0 for k in "ABCD"}\n    for p in g:\n        for q in g[p]: r[q] += s[p] / len(g[p])\n    s = {k: 0.15 + 0.85 * r[k] for k in r}\nprint(round(s["«!x»"], 3))', 'Il manque un tour.')],
                     apres='C’est l’algorithme <b>PageRank</b>, publié en 1998. Après quelques tours, les scores ne bougent presque plus.'),
            question('q12', '★ À la une', '''<p>`sorted(liste, key=f, reverse=True)` renvoie une copie triée par ordre décroissant de f. La fonction f indique sur quoi trier.</p><p>Chaque article est un dictionnaire. Affichez les titres des <b>trois articles les plus vus</b>, du premier au troisième, séparés par des espaces.</p>''',
                     'articles = «l»\n\ndef vues(a):\n    return a["vues"]\n\ntri = sorted(articles, key=vues, reverse=True)\nprint(tri[0]["titre"], tri[1]["titre"], tri[2]["titre"])',
                     ['La fonction de tri reçoit un article, et renvoie son nombre de vues.', '`key=vues`, sans parenthèses : on transmet la fonction elle-même. Ou bien `key=lambda a: a["vues"]`.', 'Erreur classique : oublier `reverse=True`. On obtiendrait les articles les moins lus.'],
                     depart='articles = «l»\n\ndef vues(a):\n    return ...\n\n# À compléter\n', min=5, format='Trois titres, séparés par des espaces', donnees=arts,
                     erreurs=[('t = sorted(«l», key=lambda a: a["vues"])\nprint(*[a["titre"] for a in t[:3]])', 'Ce sont les moins vus : ajoutez `reverse=True`.')],
                     apres='Trier n éléments demande environ n × log₂(n) comparaisons : 20 millions pour un million d’articles.'),
        ]),
    ],
    cours=[
        cours('generer', 'Fabriquer du HTML', '''<pre>def balise(nom, contenu):
    return f"&lt;{nom}&gt;{contenu}&lt;/{nom}&gt;"</pre><p>Un accumulateur de texte assemble la page : on part de `""`, et on ajoute les morceaux dans une boucle.</p><ul><li>Si le texte contient `"`, entourez-le d’apostrophes.</li><li>`\\n` insère un retour à la ligne.</li></ul><div class="retain"><b>À retenir.</b> Une page <b>statique</b> est un fichier tout prêt. Une page <b>dynamique</b> est fabriquée par un programme, au moment de la demande.</div>'''),
        cours('serveur', 'Client et serveur', '''<ol><li>Le navigateur (le <b>client</b>) envoie une requête HTTP avec un chemin.</li><li>Le <b>serveur</b> cherche ou fabrique la page.</li><li>Il répond par un code et, si tout va bien, par du HTML.</li></ol><table><thead><tr><th>Code</th><th>Signification</th></tr></thead><tbody><tr><td>200</td><td>tout va bien</td></tr><tr><td>301</td><td>la page a changé d’adresse ★</td></tr><tr><td>404</td><td>page introuvable</td></tr><tr><td>500</td><td>erreur du serveur ★</td></tr></tbody></table>'''),
        cours('cookie', 'Les cookies', '''<p>Un <b>cookie</b> est un petit texte que le site demande au navigateur de garder, puis de renvoyer à chaque visite. Il permet de rester connecté ou de conserver un panier.</p><p>Un <b>cookie tiers</b> est déposé par une entreprise présente sur plusieurs sites. Elle peut alors suivre un même navigateur de site en site.</p>'''),
        cours('moteur', 'Le moteur de recherche', '''<ol><li><b>Explorer</b> : un robot suit les liens.</li><li><b>Indexer</b> : pour chaque mot, la liste des pages.</li><li><b>Classer</b> : un score combine les mots trouvés, la popularité et bien d’autres critères.</li></ol><pre>if mot not in index:
    index[mot] = []
index[mot].append(page)</pre>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Échapper</b> un texte avant de l’afficher évite les failles XSS.</li><li><b>PageRank</b> : la popularité circule le long des liens.</li><li>`sorted(liste, key=f, reverse=True)` trie selon un critère.</li></ul>'''),
    ],
    quiz=[
        quiz('Une page « dynamique » est…', ['une page qui contient une vidéo', 'une page fabriquée par un programme', 'une page très rapide', 'une page sans CSS'], 1, 'Le serveur la construit au moment de la demande.'),
        quiz('Quel code renvoie un serveur si la page n’existe pas ?', ['200', '301', '404', '100'], 2, '404 : Not Found.'),
        quiz('`balise("p", "a") + balise("p", "b")` donne…', ['`<p>ab</p>`', '`<p>a</p><p>b</p>`', '`<p>a<p>b</p></p>`', 'une erreur'], 1, 'Deux paragraphes, l’un après l’autre.'),
        quiz('Pour écrire un texte Python qui contient `"`, on peut…', ['l’entourer d’apostrophes', 'doubler les parenthèses', 'le mettre dans une liste', 'c’est impossible'], 0, 'Par exemple `\'<li class="rare">\'`.'),
        quiz('Que contient l’index d’un moteur de recherche ?', ['Les mots de passe', 'Pour chaque mot, les pages qui le contiennent', 'La liste des internautes', 'Les adresses IP'], 1, 'Il permet de répondre sans relire toutes les pages.'),
        quiz('Qui garde le cookie ?', ['Le serveur', 'Le navigateur', 'Le routeur', 'Le DNS'], 1, 'Le navigateur le renvoie ensuite au site à chaque demande.'),
        quiz('`index = {"a": ["p1"]}`, puis `index["a"] = ["p2"]`. Que contient `index["a"]` ?', ["['p1', 'p2']", "['p2']", "['p1']", 'Une erreur'], 1, 'La liste a été remplacée. Pour ajouter : `index["a"].append("p2")`.'),
        quiz('Le classement d’un moteur de recherche est…', ['toujours neutre', 'le résultat de choix faits par ses concepteurs', 'fait par ordre alphabétique', 'tiré au hasard'], 1, 'La formule du score privilégie certains critères.'),
        quiz('★ Pourquoi échapper `<` dans un commentaire ?', ['Pour gagner de la place', 'Pour que le navigateur l’affiche au lieu de l’interpréter', 'Pour le traduire', 'Pour le chiffrer'], 1, 'Sinon, un visiteur pourrait insérer son propre code dans la page.'),
    ])
