from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Une bibliothèque la nuit, des grimoires et une toile d’araignée qui relie des livres">' + ciel('#2a1c3d', '#5a3a5c') + '''
<path d="M0 150h960v20H0z" fill="#3b2415"/><g fill="#4b2e1b"><path d="M0 18h250v10H0zM0 84h250v10H0zM710 18h250v10H710zM710 84h250v10H710z"/></g>
<g><path d="M14 36h18v48H14z" fill="#8e2f35"/><path d="M34 42h14v42H34z" fill="#2f6b57"/><path d="M50 32h20v52H50z" fill="#b08a3c"/><path d="M74 44h16v40H74z" fill="#36578f"/><path d="M94 38h22v46H94z" fill="#6b3b7a"/><path d="M120 46h14v38h-14z" fill="#8e2f35"/><path d="M138 34h18v50h-18z" fill="#2f6b57"/><path d="M168 40l16-4 10 46-16 3z" fill="#b08a3c"/><path d="M206 36h20v48h-20z" fill="#36578f"/><path d="M20 102h20v48H20zM66 106h16v44H66zM150 100h20v50h-20z" fill="#6b3b7a"/><path d="M44 108h18v42H44zM110 104h18v46h-18z" fill="#b08a3c"/><path d="M86 100h20v50H86zM196 104h18v46h-18z" fill="#8e2f35"/></g>
<g><path d="M724 38h18v46h-18zM806 34h20v50h-20z" fill="#36578f"/><path d="M746 34h20v50h-20zM880 40h18v44h-18z" fill="#8e2f35"/><path d="M770 44h16v40h-16zM902 34h20v50h-20z" fill="#b08a3c"/><path d="M830 42h18v42h-18z" fill="#2f6b57"/><path d="M728 102h20v48h-20zM850 100h20v50h-20z" fill="#2f6b57"/><path d="M752 108h16v42h-16zM800 104h20v46h-20zM910 102h18v48h-18z" fill="#6b3b7a"/><path d="M774 100h20v50h-20zM880 106h18v44h-18z" fill="#36578f"/></g>
<g stroke="#e9dff5" stroke-width="1.6" fill="none" opacity=".75"><path d="M480 78L330 30M480 78L300 92M480 78L360 146M480 78L480 12M480 78L630 30M480 78L660 92M480 78L600 146"/><path d="M405 54L390 85L420 112L480 124L540 112L570 85L555 54L480 42zM440 66L434 82L448 96L480 102L512 96L526 82L520 66L480 60z"/></g>
<g><g transform="translate(330 30)"><path d="M-18-12h36v24h-36z" fill="#f3e6c4"/><path d="M0-12v24" stroke="#9a7a45" stroke-width="2"/></g><g transform="translate(300 92)"><path d="M-18-12h36v24h-36z" fill="#f3e6c4"/><path d="M0-12v24" stroke="#9a7a45" stroke-width="2"/></g><g transform="translate(630 30)"><path d="M-18-12h36v24h-36z" fill="#f3e6c4"/><path d="M0-12v24" stroke="#9a7a45" stroke-width="2"/></g><g transform="translate(660 92)"><path d="M-18-12h36v24h-36z" fill="#f3e6c4"/><path d="M0-12v24" stroke="#9a7a45" stroke-width="2"/></g></g>
<g><path d="M442 104q-8-44 16-58l6 10h32l6-10q24 14 16 58-38 22-76 0z" fill="#c9a06a"/><circle cx="464" cy="74" r="13" fill="#fff"/><circle cx="496" cy="74" r="13" fill="#fff"/><circle cx="465" cy="75" r="6" fill="#2a1c12"/><circle cx="495" cy="75" r="6" fill="#2a1c12"/><path d="M474 82h12l-6 11z" fill="#e39a2e"/></g></svg>'''

NOMS = ['Harry', 'Hermione', 'Ron', 'Luna', 'Neville', 'Ginny', 'Drago', 'Cho']
DOM = ['poudlard', 'gringotts', 'pre-au-lard', 'gazette', 'quidditch', 'ollivander', 'honeydukes', 'ministere']

def url(r):
    d = r.choice(DOM); return dict(u=f'https://www.{d}.sorcier/{r.choice(["cours", "plan", "clubs", "repas"])}/{r.choice(["potions", "nord", "echecs", "lundi"])}')

def deux(r):
    d = r.sample(DOM, 2); l = [f'http://{d[0]}.sorcier/accueil/{r.randint(2, 99)}', f'https://{r.choice(["boutique", "eleves", "archives"])}.{d[1]}.sorcier/page/{r.choice(["un", "deux"])}']; r.shuffle(l)
    return dict(a=l[0], b=l[1])

def params(r):
    k = [('nom', r.choice(NOMS)), ('annee', r.randint(1, 7)), ('maison', r.choice(['Gryffondor', 'Serdaigle', 'Poufsouffle', 'Serpentard'])), ('page', r.randint(2, 40)), ('tri', r.choice(['date', 'titre', 'auteur']))]
    r.shuffle(k); k = k[:4]; c = r.choice(k[1:3])[0]
    return dict(u='https://biblio.sorcier/recherche?' + '&'.join(f'{a}={b}' for a, b in k), c=c)

TITRES = ['Le Quidditch à travers les âges', 'Potions de première année', 'Les créatures de la forêt', 'Le plan du château', 'Histoire de la magie', 'Le règlement de Rusard', 'Les plantes qui mordent', 'Guide des sortilèges', 'Le menu du banquet', 'Les horaires du train']
def page(r):
    t, s = r.sample(TITRES, 2); return dict(p=f'<html><head><title>{t}</title></head><body><h1>{s}</h1><p>Bonne lecture.</p></body></html>')

def images(r):
    b = ['<abbr>PNJ</abbr>', '<article>', '</article>', '<address>Poudlard</address>']
    for i in range(r.randint(4, 8)): b.append(f'<a href="p{i}.html">page {i}</a>')
    n = r.randint(4, 7); sa = r.randint(1, 3)
    for i in range(n): b.append(f'<img src="i{i}.png">' if i < sa else f'<img src="i{i}.png" alt="photo">')
    r.shuffle(b); return dict(p=''.join(b))

def moderne(r):
    a, b = r.sample(NOMS, 2); x = r.choice(['la carte', 'un balai', 'le miroir', 'une potion', 'un hibou'])
    return dict(p=f'<p><b>{a}</b> a {r.choice(["perdu", "vu", "pris"])} {x} de <b>{b}</b></p>')

def liens(r):
    l = [f'/page{r.randint(1, 99)}' for _ in range(r.randint(2, 4))] + [f'https://{d}.sorcier' for d in r.sample(DOM, r.randint(2, 4))]
    r.shuffle(l); m = ['Voir ', ' puis ', ' ou encore ', ', enfin ', ' et ', ' sans oublier ', ' avec ', ' ; ', ' ! ']
    return dict(p='<p>' + ''.join(m[i] + f'<a href="{u}">lien {i + 1}</a>' for i, u in enumerate(l)) + '</p>')

def faux(r):
    v = ['https://gringotts.sorcier/coffre', 'https://www.gringotts.sorcier/compte', 'https://client.gringotts.sorcier/clef', 'https://aide.gringotts.sorcier/contact']
    f = ['https://gringotts.sorcier.verif.moldu/compte', 'https://www.gringotts-sorcier.moldu/coffre', 'https://securite.moldu/gringotts.sorcier/clef', 'https://gringotts.sorcier.coffre.moldu/', 'https://www.gringots.sorcier/compte', 'https://www.faux-gringotts.sorcier/clef']
    l = r.sample(v, 3) + r.sample(f, r.randint(3, 4)); r.shuffle(l); return dict(l=l)

def piles(r):
    ok = [['html', 'body', 'p', '/p', '/body', '/html'], ['ul', 'li', '/li', 'li', 'b', '/b', '/li', '/ul'], ['p', 'a', 'b', '/b', '/a', '/p'], ['div', 'h1', '/h1', 'p', '/p', '/div'], ['table', 'tr', 'td', '/td', '/tr', '/table']]
    ko = [['p', 'b', '/p', '/b'], ['ul', 'li', '/li', 'li', '/ul'], ['div', 'p', '/p'], ['h1', '/h1', '/p'], ['a', 'b', 'i', '/b', '/i', '/a'], ['/p', 'p']]
    l = r.sample(ok, r.randint(2, 4)) + r.sample(ko, r.randint(2, 4)); r.shuffle(l); return dict(l=l, aff='[\n    ' + ',\n    '.join(map(repr, l)) + '\n]')

def texte(r):
    l = [f'{r.choice(NOMS)} est né{r.choice(["", "e"])} en {r.randint(1970, 1995)}', f'rendez-vous à {r.randint(8, 23)}h{r.randint(10, 59)}', f'salle {r.randint(2, 99)}', f'écrire à {r.choice(NOMS).lower()}@{r.choice(DOM)}.sorcier', f'écrire à {r.choice(NOMS).lower()}@{r.choice(DOM)}.sorcier', f'il reste {r.randint(100, 999)} gallions', f'train de {r.randint(8, 23)}h{r.randint(10, 59)}', f'année {r.randint(1900, 1999)}', f'arrivée à {r.randint(8, 23)}h{r.randint(10, 59)}']
    r.shuffle(l); return dict(t='. '.join(l[:r.randint(7, 9)]) + '.')

def nus(r):
    a, b = r.sample(TITRES, 2); return dict(p=f'<h1>{a}</h1><p class="intro">Par <b>{r.choice(NOMS)}</b></p><p>Voir <a href="/x{r.randint(1, 9)}">{b}</a></p>')

def http(r):
    c, m = r.choice([(200, 'OK'), (404, 'Not Found'), (301, 'Moved Permanently'), (500, 'Internal Server Error')]); k = [f'Content-Length: {r.randint(200, 9000)}', 'Content-Type: text/html', f'Server: {r.choice(["Dobby", "Hedwige", "Kreattur"])}', 'Date: mardi']
    r.shuffle(k); return dict(l=[f'HTTP/1.1 {c} {m}'] + k)

ENTRE = 'def entre(texte, debut, fin):\n    i = texte.find(debut) + len(debut)\n    j = texte.find(fin, i)\n    return texte[i:j]\n'
DOMAINE = 'def domaine(url):\n    return url.split("/")[2]\n'

TP = dict(
    numero=1, label='TP Web 1', titre='La bibliothèque enchantée', univers='Harry Potter', court='TPW1',
    desc='TP de Python en ligne pour la seconde, dans l’univers de Harry Potter : analyser une URL et le code HTML d’une page, repérer un lien frauduleux, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>À la bibliothèque de Poudlard, les livres se répondent : touchez un mot souligné, et un autre livre s’ouvre. Hermione reconnaît aussitôt des <b>liens hypertextes</b>. Une page web n’est qu’un texte, rempli de balises. Et un texte, vous savez le lire avec Python. Les notions viennent de l’atelier <a href="activite_snt_Web.html">Web</a>.</p>',
    notions=['Chercher dans un texte : `find`, `count`, `in`', 'Extraire ce qui se trouve <b>entre</b> deux repères', 'Remplacer : `replace`', 'Décomposer une <b>URL</b>', 'Lire le <b>HTML</b> et repérer un faux site'],
    acquis=['tranches `texte[a:b]`', '`split` et `join`', 'fonctions', 'boucle `while`'],
    parties=[
        dict(t='L’adresse du livre', blocs=[
            lecon('find : trouver une position', '<p>`texte.find("mot")` donne l’indice où commence le mot, ou <b>−1</b> s’il est absent. `texte.find("mot", i)` commence la recherche à l’indice i.</p><p>Une URL se compose ainsi : `protocole://domaine/chemin`.</p>',
                  't = "https://biblio.sorcier/livres"\nprint(t.find("://"))\nprint(t.find("/", 8))\nprint(t.find("hibou"))', '5\n22\n-1'),
            question('q1', 'Un morceau d’adresse', '''<p><b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'url = "«!u»"\ni = url.find("/", 8)\nprint(url[8:i])',
                     ['Combien de caractères contient `https://` ? La tranche commence juste après.', 'i est la position du premier `/` rencontré à partir de l’indice 8. Le caractère d’indice i n’est pas dans la tranche.', 'Erreur classique : aller jusqu’au dernier `/`. `find` s’arrête au premier.'],
                     depart='url = "«!u»"\ni = url.find("/", 8)\nprint(url[8:i])', mode='tete', min=3, donnees=url,
                     erreurs=[('u = "«!u»"\nprint(u[8:])', 'Vous avez gardé le chemin. La tranche s’arrête au premier `/`.'), ('u = "«!u»"\nprint(u[8:u.rfind("/")])', '`find` s’arrête au premier `/` trouvé, et non au dernier.'), ('u = "«!u»"\nprint(u[8:u.find("/", 8) + 1])', 'Le `/` d’indice i n’est pas compris dans la tranche.')],
                     apres='C’est le <b>nom de domaine</b> : il indique à quel serveur on s’adresse.'),
            question('q2', 'La fonction domaine', '''<p>Écrivez la fonction `domaine(url)`, qui renvoie le nom de domaine, que l’adresse commence par `http://` <b>ou</b> par `https://`.</p><p>Affichez, avec un seul `print`, le domaine de ces deux adresses :<br>`«!a»`<br>`«!b»`</p>''',
                     DOMAINE + '\nprint(domaine("«!a»"), domaine("«!b»"))',
                     ['Le domaine se trouve toujours entre `//` et le `/` suivant.', 'Le plus simple : `url.split("/")`. Affichez cette liste : à quel indice se trouve le domaine ?', 'Erreur classique : couper toujours à l’indice 8. Avec `http://`, le domaine commence à l’indice 7.'],
                     depart='def domaine(url):\n    # À compléter\n    ...\n\nprint(domaine("«!a»"), domaine("«!b»"))', min=6, format='Deux domaines, séparés par une espace', donnees=deux,
                     erreurs=[('f = lambda u: u[8:u.find("/", 8)]\nprint(f("«!a»"), f("«!b»"))', 'Il manque la première lettre de l’un des deux : `http://` ne compte que 7 caractères.')],
                     apres='Il y a souvent plusieurs solutions. Ici, `split` évite de compter les caractères.'),
            question('q3', 'Les paramètres', '''<p>Après le `?`, une URL peut transmettre des <b>paramètres</b>, sous la forme `nom=valeur`, séparés par des `&`. Quelle est la valeur de <b>«c»</b> dans cette adresse ?</p><p>`«!u»`</p><p>Écrivez une fonction `parametre(url, nom)` qui marche pour n’importe quel nom.</p>''',
                     'url = "«!u»"\n\ndef parametre(url, nom):\n    partie = url.split("?")[1]\n    for p in partie.split("&"):\n        m = p.split("=")\n        if m[0] == nom:\n            return m[1]\n    return ""\n\nprint(parametre(url, "«!c»"))',
                     ['Trois découpages successifs : autour de `?`, puis de `&`, puis de `=`.', 'Parcourez les morceaux `nom=valeur`. Si le nom est le bon, renvoyez la valeur.', 'Erreur classique : renvoyer le morceau entier. On ne veut que ce qui suit le `=`.'],
                     depart='url = "«!u»"\n\ndef parametre(url, nom):\n    partie = url.split("?")[1]\n    # À compléter\n    ...\n\nprint(parametre(url, "«!c»"))', min=7, donnees=params,
                     erreurs=[('print([p for p in "«!u»".split("?")[1].split("&") if p.startswith("«!c»=")][0])', 'Ne gardez que la valeur, après le signe `=`.')],
                     apres='Regardez la barre d’adresse après une recherche : vos mots s’y trouvent souvent. Un site peut aussi y cacher de quoi vous suivre.'),
        ]),
        dict(t='Lire entre les balises', blocs=[
            lecon('Une page est un texte', '<p>Le HTML encadre le contenu par des <b>balises</b> : `<title>` ouvre, `</title>` ferme. Pour extraire le contenu, on cherche la balise ouvrante, on saute par-dessus, puis on cherche la balise fermante.</p><p>Si un texte contient des guillemets `"`, on peut l’entourer d’apostrophes `\'`.</p>',
                  't = "<b>Nox</b>"\ni = t.find("<b>") + len("<b>")\nj = t.find("</b>")\nprint(t[i:j])', 'Nox'),
            question('q4', 'Le titre du grimoire', '''<p>Écrivez la fonction `entre(texte, debut, fin)`, qui renvoie ce qui se trouve entre deux repères. Affichez le contenu de la balise `<title>` de cette page.</p>''',
                     'page = «p»\n\n' + ENTRE + '\nprint(entre(page, "<title>", "</title>"))',
                     ['Il faut deux positions : la fin du repère de début, et le début du repère de fin.', '`i = texte.find(debut) + len(debut)`, puis `j = texte.find(fin, i)`, et enfin la tranche.', 'Erreur classique : oublier d’ajouter `len(debut)`. La balise ouvrante resterait dans le résultat.'],
                     depart='page = «p»\n\ndef entre(texte, debut, fin):\n    # À compléter\n    ...\n\nprint(entre(page, "<title>", "</title>"))', min=6, donnees=page,
                     erreurs=[('p = «p»\nprint(p[p.find("<title>"):p.find("</title>")])', 'La balise ouvrante est restée : ajoutez sa longueur à la position de départ.'), ('p = «p»\nprint(p[p.find("<h1>") + 4:p.find("</h1>")])', 'C’est le contenu de `h1`, le titre affiché dans la page. `title` est le nom de l’onglet.')],
                     apres='`title` donne le nom de l’onglet, et celui qu’affichent les moteurs de recherche. `h1` est le grand titre visible dans la page.'),
            question('q5', 'L’inspection de Rusard', '''<p>`texte.count("mot")` compte les apparitions d’un texte. Dans cette page, combien y a-t-il de <b>liens</b> (balise `a`), puis d’<b>images sans texte alternatif</b> ? Une image correcte contient `alt=`.</p>''',
                     'page = «p»\nliens = page.count("<a ")\nimages = page.count("<img")\nalt = page.count("alt=")\nprint(liens, images - alt)',
                     ['Le nombre d’images sans `alt` se calcule par une soustraction.', 'Pour les liens : d’autres balises commencent par la lettre a. Comment les distinguer ?', 'Erreur classique : compter `"<a"`. Les balises `<article>`, `<abbr>` et `<address>` seraient comptées. Ajoutez une espace : `"<a "`.'],
                     depart='page = «p»\n\n# À compléter\nprint(..., ...)', min=5, format='Deux nombres, séparés par une espace', donnees=images,
                     erreurs=[('p = «p»\nprint(p.count("<a"), p.count("<img") - p.count("alt="))', 'Le nombre de liens est trop grand : `<article>` et `<abbr>` commencent aussi par `<a`.'), ('p = «p»\nprint(p.count("<a "), p.count("<img"))', 'Vous avez compté toutes les images. Retirez celles qui ont un `alt`.'), ('p = «p»\nprint(p.count("<a "), p.count("alt="))', 'Ce sont les images correctes. On veut les autres.')],
                     apres='Le texte `alt` est lu à voix haute aux personnes aveugles. Il s’affiche aussi quand l’image ne charge pas.'),
            question('q6', 'Sortilège de remplacement', '''<p>`texte.replace("ancien", "nouveau")` renvoie un nouveau texte, où <b>toutes</b> les apparitions ont été remplacées. Une balise `b` signifie seulement « en gras ». Pour dire « important », on préfère `strong`.</p><p>Remplacez les balises `b` par des balises `strong` dans cette ligne, puis affichez-la.</p>''',
                     'ligne = «p»\nligne = ligne.replace("<b>", "<strong>")\nligne = ligne.replace("</b>", "</strong>")\nprint(ligne)',
                     ['Il y a deux remplacements à faire : la balise ouvrante et la balise fermante.', '`replace` ne modifie pas le texte : il en renvoie un nouveau. Il faut le ranger : `ligne = ligne.replace(...)`.', 'Erreur classique : remplacer la lettre `"b"` toute seule. Les autres b de la phrase seraient aussi touchés.'],
                     depart='ligne = «p»\n# À compléter\n\nprint(ligne)', min=4, format='La ligne affichée (copier-coller conseillé)', donnees=moderne,
                     erreurs=[('print(«p»)', 'Rien n’a changé : avez-vous rangé le résultat, avec `ligne = ligne.replace(...)` ?'), ('print(«p».replace("<b>", "<strong>"))', 'Les balises fermantes n’ont pas été remplacées.'), ('print(«p».replace("b", "strong"))', 'Vous avez remplacé toutes les lettres b. Remplacez les balises entières, avec leurs chevrons.')],
                     apres='Comme toutes les méthodes sur les textes, `replace` renvoie un nouveau texte, sans modifier l’ancien.'),
        ]),
        dict(t='Défense contre les forces du mal', blocs=[
            question('q7', 'Suivre tous les liens', '''<p>Un moteur de recherche découvre les pages en suivant les liens. Construisez la liste de toutes les adresses placées dans `href="..."`, dans l’ordre. Affichez ensuite le nombre de liens <b>internes</b> (qui commencent par `/`) et le nombre de liens <b>externes</b> (qui commencent par `http`).</p>''',
                     'page = «p»\nliens = []\ni = page.find(\'href="\')\nwhile i != -1:\n    debut = i + len(\'href="\')\n    fin = page.find(\'"\', debut)\n    liens.append(page[debut:fin])\n    i = page.find(\'href="\', fin)\n\nexternes = 0\nfor u in liens:\n    if u[0:4] == "http":\n        externes = externes + 1\nprint(len(liens) - externes, externes)',
                     ['On ne sait pas combien il y a de liens : tant que `find` trouve quelque chose, on continue. Il renvoie −1 quand il n’y a plus rien.', 'À chaque tour : trouver le début et la fin de l’adresse, l’ajouter à la liste, puis relancer la recherche <b>à partir de la fin</b> : `page.find(\'href="\', fin)`.', 'Erreur classique : relancer la recherche depuis le début. On retrouverait toujours le même lien, et la boucle serait infinie.'],
                     depart='page = «p»\nliens = []\ni = page.find(\'href="\')\nwhile i != -1:\n    debut = i + len(\'href="\')\n    fin = ...\n    # À compléter : ajouter l’adresse, puis chercher le lien suivant\n    i = ...\n\nprint(liens)\n# À compléter : compter\n', bug=True, min=10, format='Deux nombres, séparés par une espace', donnees=liens,
                     erreurs=[('p = «p»\nprint(p.count(\'href="http\'), p.count(\'href="/\'))', 'Les deux nombres sont échangés : les liens internes d’abord.')],
                     apres='Ce programme est le cœur d’un <b>robot d’indexation</b>. Une page vers laquelle aucun lien ne pointe lui reste invisible.'),
            question('q8', 'Les faux gobelins', '''<p>Des élèves ont reçu des messages signés Gringotts, la banque des sorciers. Le vrai site est <b>gringotts.sorcier</b>, avec parfois un préfixe : `www.gringotts.sorcier`. Ce qui compte, ce sont les <b>deux derniers morceaux</b> du domaine.</p>
<p>Ainsi, `gringotts.sorcier.verif.moldu` appartient à `verif.moldu` : c’est un piège.</p><p>Affichez la <b>liste des indices</b> des adresses frauduleuses.</p>''',
                     'adresses = «l»\n\n' + DOMAINE + '\ndef principal(url):\n    m = domaine(url).split(".")\n    return m[-2] + "." + m[-1]\n\nfraudes = []\nfor i in range(len(adresses)):\n    if principal(adresses[i]) != "gringotts.sorcier":\n        fraudes.append(i)\nprint(fraudes)',
                     ['Écrivez une fonction `principal(url)`, qui utilise `domaine(url)` puis garde les deux derniers morceaux.', 'Avec `m = domaine(url).split(".")`, les deux derniers morceaux sont `m[-2]` et `m[-1]`.', 'Erreur classique : tester si `"gringotts.sorcier"` est <b>dans</b> l’adresse. Les fraudeurs comptent justement là-dessus.'],
                     depart='adresses = «l»\n\ndef domaine(url):\n    return url.split("/")[2]\n\ndef principal(url):\n    # À compléter\n    ...\n\nfraudes = []\n# À compléter\n\nprint(fraudes)', min=9, format='La liste affichée, avec ou sans les crochets', donnees=faux,
                     erreurs=[('print([i for i, u in enumerate(«l») if "gringotts.sorcier" not in u])', 'Certains pièges contiennent « gringotts.sorcier » au mauvais endroit. Regardez seulement la fin du domaine.'), ('print([i for i, u in enumerate(«l») if not u.split("/")[2].endswith("gringotts.sorcier")])', 'Presque ! « faux-gringotts.sorcier » se termine aussi par ce texte, mais c’est un autre domaine.'), ('print([i for i, u in enumerate(«l») if u.split("/")[2] not in ("gringotts.sorcier", "www.gringotts.sorcier")])', 'Les préfixes comme « client. » ou « aide. » appartiennent bien à Gringotts.')],
                     apres='C’est le bon réflexe face à l’<b>hameçonnage</b> : lire le domaine de droite à gauche, jusqu’au premier `/`. Un cadenas ou le mot « https » ne prouvent pas l’honnêteté d’un site.'),
        ]),
        dict(t='La réserve interdite', plus=True, blocs=[
            question('q9', '★ Des balises bien fermées', '''<p>En HTML, la dernière balise ouverte doit être la première fermée. On le vérifie avec une <b>pile</b> : on empile chaque balise ouvrante (`append`). Pour une balise fermante, on retire le sommet (`pop()`), qui doit lui correspondre. À la fin, la pile doit être vide.</p><p>Écrivez la fonction `correcte(balises)` et affichez la <b>liste des indices</b> des pages correctes.</p>''',
                     'pages = «l»\n\ndef correcte(balises):\n    pile = []\n    for b in balises:\n        if b[0] != "/":\n            pile.append(b)\n        else:\n            if pile == [] or pile.pop() != b[1:]:\n                return False\n    return pile == []\n\nl = []\nfor i in range(len(pages)):\n    if correcte(pages[i]):\n        l.append(i)\nprint(l)',
                     ['Une balise fermante commence par `/`. Son nom est `b[1:]`.', 'Trois causes d’erreur : pile vide au moment de fermer, mauvaise balise au sommet, pile non vide à la fin.', 'Erreur classique : compter seulement les ouvertures et les fermetures. `b, i, /b, /i` a le bon compte mais le mauvais ordre.'],
                     depart='pages = «!aff»\n\ndef correcte(balises):\n    pile = []\n    # À compléter\n    ...\n\n', min=9, format='La liste affichée, avec ou sans les crochets', donnees=piles,
                     erreurs=[('print([i for i, b in enumerate(«l») if sum(x[0] == "/" for x in b) * 2 == len(b)])', 'Vous n’avez comparé que les nombres. L’ordre et le nom des balises comptent aussi.')],
                     apres='La pile (dernier arrivé, premier servi) sert aussi au bouton « Annuler » et au bouton « Page précédente ».'),
            lecon('Les expressions régulières', '<p>Le module `re` cherche des <b>motifs</b>. `\\d` est un chiffre, `\\w` une lettre ou un chiffre, `+` signifie « un ou plusieurs », `{4}` « exactement quatre », et `\\b` une limite de mot. On écrit un `r` devant le motif.</p>',
                  'import re\nt = "salle 12, puis 7h30"\nprint(re.findall(r"\\d+", t))\nprint(re.findall(r"\\d+h\\d+", t))', "['12', '7', '30']\n['7h30']"),
            question('q10', '★ Extraire des informations', '''<p>Dans ce texte, comptez les <b>heures</b> (comme `9h45` ou `18h05`), puis les <b>années</b> (exactement 4 chiffres).</p><p>« «!t» »</p>''',
                     'import re\ntexte = "«!t»"\nheures = re.findall(r"\\d+h\\d+", texte)\nannees = re.findall(r"\\b\\d{4}\\b", texte)\nprint(len(heures), len(annees))',
                     ['`re.findall` renvoie une liste. Affichez-la avant de compter.', 'Les heures : `r"\\d+h\\d+"`. Les années : `r"\\b\\d{4}\\b"`.', 'Erreur classique : oublier le `r` devant le motif. Python interpréterait `\\b` autrement.'],
                     depart='import re\ntexte = "«!t»"\n\n# À compléter\n', min=6, format='Deux nombres, séparés par une espace', donnees=texte,
                     erreurs=[('import re\nt = "«!t»"\nprint(len(re.findall(r"\\d+h\\d+", t)), len(re.findall(r"\\d+", t)))', 'Vous avez compté tous les nombres. Une année a exactement 4 chiffres.')],
                     apres='Les formulaires des sites utilisent ces motifs pour vérifier une adresse e-mail ou un numéro de téléphone.'),
            question('q11', '★ Effacer les balises', '''<p>Un lecteur d’écran ne lit que le texte. Parcourez la page caractère par caractère, en retenant dans une variable si vous êtes <b>à l’intérieur d’une balise</b>. Affichez le nombre de caractères du texte <b>hors des balises</b>, puis le nombre de caractères de la page entière.</p>''',
                     'page = «p»\ndedans = False\nnb = 0\nfor c in page:\n    if c == "<":\n        dedans = True\n    elif c == ">":\n        dedans = False\n    elif not dedans:\n        nb = nb + 1\nprint(nb, len(page))',
                     ['`dedans` passe à `True` quand on lit `<`, et à `False` quand on lit `>`.', 'On compte le caractère s’il n’est ni `<`, ni `>`, et que `dedans` vaut `False`.', 'Erreur classique : compter les `>`. Ils appartiennent à la balise.'],
                     depart='page = «p»\ndedans = False\nnb = 0\n# À compléter\n\nprint(nb, len(page))', min=7, format='Deux nombres, séparés par une espace', donnees=nus,
                     erreurs=[('import re\np = «p»\nprint(len(re.sub("<[^>]*>", "", p)) + p.count(">"), len(p))', 'Les caractères `>` ont été comptés. Ils font partie des balises.')],
                     apres='C’est un <b>automate</b> à deux états. Les navigateurs analysent le HTML avec un automate de plusieurs dizaines d’états.'),
            question('q12', '★ La réponse du serveur', '''<p>Une réponse HTTP commence par une ligne d’état, suivie d’en-têtes de la forme `Nom: valeur`. Rangez les en-têtes dans un <b>dictionnaire</b> (TP Internet 2).</p><p>Affichez le <b>code</b> de la réponse, puis la valeur de <b>Content-Length</b>.</p>''',
                     'reponse = «l»\ncode = reponse[0].split(" ")[1]\nd = {}\nfor i in range(1, len(reponse)):\n    m = reponse[i].split(": ")\n    d[m[0]] = m[1]\nprint(code, d["Content-Length"])',
                     ['La ligne d’état contient trois parties séparées par des espaces. Le code est la deuxième.', 'Pour les autres lignes : `m = ligne.split(": ")`, puis `d[m[0]] = m[1]`.', 'Erreur classique : supposer que Content-Length est toujours à la même place. L’ordre des en-têtes change.'],
                     depart='reponse = «l»\nd = {}\n# À compléter\n', min=6, format='Deux nombres, séparés par une espace', donnees=http,
                     apres='200 : tout va bien. 301 : la page a déménagé. 404 : page introuvable. 500 : erreur du serveur.'),
        ]),
    ],
    cours=[
        cours('url', 'L’anatomie d’une URL', '''<pre>https://www.poudlard.sorcier/cours/potions?page=2</pre><table><thead><tr><th>Partie</th><th>Rôle</th></tr></thead><tbody><tr><td>`https`</td><td>protocole : la façon de communiquer</td></tr><tr><td>`www.poudlard.sorcier`</td><td>domaine : quel serveur</td></tr><tr><td>`/cours/potions`</td><td>chemin : quelle page</td></tr><tr><td>`?page=2`</td><td>paramètres</td></tr></tbody></table><div class="retain"><b>À retenir.</b> Pour savoir à qui appartient un site, lisez les derniers morceaux du domaine, juste avant le premier `/`.</div>'''),
        cours('html', 'Le HTML', '''<table><thead><tr><th>Balise</th><th>Contenu</th></tr></thead><tbody><tr><td>`<title>`</td><td>nom de l’onglet</td></tr><tr><td>`<h1>`, `<h2>`</td><td>titres</td></tr><tr><td>`<p>`</td><td>paragraphe</td></tr><tr><td>`<a href="...">`</td><td>lien</td></tr><tr><td>`<img src="..." alt="...">`</td><td>image</td></tr><tr><td>`<ul>` et `<li>`</td><td>liste et ses éléments</td></tr></tbody></table><p>Le HTML dit <b>ce que c’est</b>, le CSS dit <b>à quoi ça ressemble</b>.</p>'''),
        cours('chercher', 'Chercher et remplacer', '''<table><thead><tr><th>Écriture</th><th>Résultat</th></tr></thead><tbody><tr><td>`t.find("x")`</td><td>première position, ou −1</td></tr><tr><td>`t.find("x", i)`</td><td>cherche à partir de i</td></tr><tr><td>`t.count("x")`</td><td>nombre d’apparitions</td></tr><tr><td>`"x" in t`</td><td>`True` ou `False`</td></tr><tr><td>`t.replace("x", "y")`</td><td>nouveau texte</td></tr></tbody></table><pre>def entre(texte, debut, fin):
    i = texte.find(debut) + len(debut)
    j = texte.find(fin, i)
    return texte[i:j]</pre>'''),
        cours('hamecon', 'Repérer un faux site', '''<ul><li>`banque.fr.verif.com` appartient à `verif.com`.</li><li>`verif.com/banque.fr` appartient aussi à `verif.com`.</li><li>Méfiez-vous des lettres manquantes, doublées ou remplacées.</li><li>`https` garantit que l’échange est chiffré, et non que le site est honnête.</li></ul><div class="retain"><b>À retenir.</b> En cas de doute, ne cliquez pas : tapez vous-même l’adresse du site.</div>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Pile</b> : `append` pour empiler, `pop()` pour retirer le sommet.</li><li><b>Expressions régulières</b> : `re.findall(motif, texte)`.</li><li><b>Automate</b> : une variable retient dans quel état on se trouve.</li></ul>'''),
    ],
    quiz=[
        quiz('Que renvoie `"Poudlard".find("z")` ?', ['0', '−1', '`False`', 'Une erreur'], 1, '−1 signifie « absent ».'),
        quiz('Dans `https://www.ecole.fr/clubs/photo`, quel est le nom de domaine ?', ['https', 'www.ecole.fr', 'clubs/photo', 'ecole.fr/clubs'], 1, 'Entre `//` et le premier `/` suivant.'),
        quiz('Quelle balise crée un lien ?', ['`<link>`', '`<a href="...">`', '`<url>`', '`<p>`'], 1, '`href` donne l’adresse visée.'),
        quiz('`t = "abc"`, puis `t.replace("a", "x")`. Que vaut ensuite `t` ?', ['"xbc"', '"abc"', '"x"', 'Une erreur'], 1, 'Le nouveau texte n’a pas été rangé. Il faut écrire `t = t.replace("a", "x")`.'),
        quiz('À qui appartient `https://impots.fr.remboursement.com/` ?', ['impots.fr', 'remboursement.com', 'fr.remboursement', 'On ne peut pas savoir'], 1, 'Ce sont les derniers morceaux du domaine qui comptent.'),
        quiz('À quoi sert l’attribut `alt` ?', ['À agrandir l’image', 'À décrire l’image par un texte', 'À créer un lien', 'À changer la couleur'], 1, 'Il est lu par les lecteurs d’écran, et affiché si l’image manque.'),
        quiz('Comment un moteur de recherche découvre-t-il de nouvelles pages ?', ['En suivant les liens', 'En essayant des adresses au hasard', 'Les auteurs les lui envoient toujours', 'Il les écrit'], 0, 'Un robot passe de lien en lien.'),
        quiz('Le cadenas et « https » garantissent…', ['que le site est honnête', 'que l’échange est chiffré', 'que le site est français', 'qu’il n’y a pas de cookies'], 1, 'Un site frauduleux peut aussi utiliser https.'),
        quiz('★ On empile A, puis B, puis C. Que renvoie `pop()` ?', ['A', 'B', 'C', 'Une erreur'], 2, 'Dernier arrivé, premier sorti.'),
    ])
