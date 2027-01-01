from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Un village ninja au pied d’une falaise, et des portraits reliés par des traits">' + ciel('#ffb45e', '#ffe9c4') + '''
<circle cx="840" cy="44" r="24" fill="#fff3d6"/><path d="M0 60q120-30 250-14t230-10 250 12 230-8v130H0z" fill="#c98b55"/><path d="M60 64v40M130 54v52M210 52v40M700 52v46M790 50v50M880 48v40" stroke="#ad7141" stroke-width="5" stroke-linecap="round"/>
<path d="M0 132h960v38H0z" fill="#7f9a4f"/>
<g><path d="M60 100h70v36H60z" fill="#f3e3c3"/><path d="M50 102q45-34 90 0z" fill="#c0392b"/><path d="M86 116h18v20H86z" fill="#7a4a24"/><path d="M160 108h60v28h-60z" fill="#f3e3c3"/><path d="M150 110q40-28 80 0z" fill="#2f7d5b"/><path d="M740 102h76v34h-76z" fill="#f3e3c3"/><path d="M730 104q48-36 96 0z" fill="#c0392b"/><path d="M768 116h20v20h-20z" fill="#7a4a24"/><path d="M846 110h56v26h-56z" fill="#f3e3c3"/><path d="M836 112q38-26 76 0z" fill="#2c5f9e"/></g>
<g stroke="#3b2a1c" stroke-width="4" opacity=".75"><path d="M330 52l100 52M430 104l90-60M520 44l104 48M430 104l194-12M330 52l190-8"/></g>
<g><circle cx="330" cy="52" r="25" fill="#ffd9ae" stroke="#3b2a1c" stroke-width="3"/><path d="M306 46l4-20 10 9 10-15 9 15 11-9 4 20z" fill="#ffd23c"/><path d="M306 43h48v8h-48z" fill="#2d4f86"/><path d="M320 43h20v8h-20z" fill="#d6dde3"/><circle cx="322" cy="58" r="2.6" fill="#22180f"/><circle cx="338" cy="58" r="2.6" fill="#22180f"/><path d="M310 60h7M310 65h7M343 60h7M343 65h7" stroke="#a5713f" stroke-width="1.6"/>
<circle cx="430" cy="104" r="25" fill="#ffe0c2" stroke="#3b2a1c" stroke-width="3"/><path d="M405 104q-2-30 25-30t25 30q-8-16-25-16t-25 16z" fill="#f191b4"/><circle cx="422" cy="108" r="2.6" fill="#22180f"/><circle cx="438" cy="108" r="2.6" fill="#22180f"/><path d="M424 117q6 4 12 0" stroke="#22180f" stroke-width="2" fill="none"/>
<circle cx="520" cy="44" r="25" fill="#ffe0c2" stroke="#3b2a1c" stroke-width="3"/><path d="M495 46q-8-22 10-26 20-8 32 4 14 8 8 22-10-14-24-12-16 0-26 12z" fill="#232a4a"/><circle cx="512" cy="49" r="2.6" fill="#22180f"/><circle cx="528" cy="49" r="2.6" fill="#22180f"/>
<circle cx="624" cy="92" r="25" fill="#ffe0c2" stroke="#3b2a1c" stroke-width="3"/><path d="M600 86q0-20 20-24 24-4 28 24l-12-10-10 8-8-8z" fill="#c9ced6"/><path d="M601 98q23 8 46 0-2 18-23 19-20-1-23-19z" fill="#2d4f86"/><circle cx="634" cy="92" r="2.6" fill="#22180f"/><path d="M600 88l24-4v9l-22 3z" fill="#2d4f86"/></g></svg>'''

GENS = ['Naruto', 'Sasuke', 'Sakura', 'Kakashi', 'Hinata', 'Shikamaru', 'Ino', 'Choji', 'Kiba', 'Shino', 'Neji', 'Lee', 'Tenten', 'Gaara', 'Temari']

def liens(r, n, m):
    """n comptes, m liens, graphe connexe."""
    g = r.sample(GENS, n); l = [(g[i], r.choice(g[:i])) for i in range(1, n)]
    while len(l) < m:
        a, b = r.sample(g, 2)
        if (a, b) not in l and (b, a) not in l: l.append((a, b))
    r.shuffle(l); return g, l
def graphe(r, n, m):
    g, l = liens(r, n, m); d = {x: [] for x in g}
    for a, b in l: d[a].append(b); d[b].append(a)
    return d
def suit(r, n, k=(2, 4)):
    g = r.sample(GENS, n); return {x: r.sample([y for y in g if y != x], r.randint(*k)) for x in g}
def aff(d): return '{\n    ' + ',\n    '.join(f'{k!r}: {v!r}' for k, v in d.items()) + '\n}'
def affl(l): return '[\n    ' + ',\n    '.join(', '.join(map(repr, l[i:i + 3])) for i in range(0, len(l), 3)) + '\n]'

def d1(r):
    g = graphe(r, 5, 6); a, b, c = r.sample(list(g), 3); return dict(g=g, aff=aff(g), a=a, b=b, c=c)
def d2(r):
    while True:
        g = graphe(r, 9, 13); v = sorted(map(len, g.values()))
        if v[-1] > v[-2]: return dict(g=g, aff=aff(g))
def d3(r):
    while True:
        g, l = liens(r, 7, 11); x = r.choice(g); d = sum(x in t for t in l); k = sum(x == t[0] for t in l)
        if d >= 3 and 0 < k < d: return dict(g=g, l=l, aff=affl(l), x=x)
def d4(r):
    g = graphe(r, r.randint(7, 9), r.randint(10, 17)); return dict(g=g, aff=aff(g))
def d5(r):
    while True:
        g = suit(r, 8); x = r.choice(list(g)); k = [a for a in g if x in g[a]]
        if 2 <= len(k) <= 4 and set(k) != set(g[x]): return dict(g=g, aff=aff(g), x=x)
def d6(r):
    while True:
        g = suit(r, 7, (2, 5)); x = r.choice(list(g)); k = [a for a in g[x] if x not in g[a]]
        if 2 <= len(k) < len(g[x]) and len(g[x]) > 3: return dict(g=g, aff=aff(g), x=x)
def d7(r):
    while True:
        g = graphe(r, 9, 18); a, b = r.sample(list(g), 2)
        if 2 <= len(set(g[a]) & set(g[b])) <= 4: return dict(g=g, aff=aff(g), a=a, b=b)
def d8(r):
    while True:
        g = graphe(r, 9, 10); x = max(g, key=lambda k: len(g[k])); s = [a for a in g if g[a] == [x]]
        if 1 <= len(s) <= 3 and len(g[x]) > 3: return dict(g=g, aff=aff(g), x=x)
def d9(r): return d7(r)
def d10(r):
    while True:
        g = graphe(r, 8, 15); x = r.choice(list(g)); v = g[x]; n = sum(a in g[b] for i, a in enumerate(v) for b in v[:i])
        if len(v) >= 4 and n > 1: return dict(g=g, aff=aff(g), x=x)
def d11(r):
    while True:
        g, l = liens(r, 6, 9); i, j = r.sample(range(6), 2); a = {x: {y for t in l for y in t if x in t and y != x} for x in g}
        if len(a[g[i]] & a[g[j]]) >= 1: return dict(g=g, l=l, aff=affl(l), i=i, a=g[i], b=g[j])
def d12(r):
    while True:
        g = graphe(r, 10, r.randint(12, 17)); n = [x for x in g if sum(len(g[a]) for a in g[x]) / len(g[x]) > len(g[x])]
        if 5 <= len(n) <= 9: return dict(g=g, aff=aff(g))

TP = dict(
    numero=1, label='TP Réseaux sociaux 1', titre='Les liens du village', univers='Naruto', court='TPR1',
    desc='TP de Python en ligne pour la seconde, dans l’univers de Naruto : représenter un réseau social par un graphe et l’interroger, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Au village caché, tout le monde se connaît, mais pas tout le monde est ami. Le Hokage vous demande de dresser la <b>carte des relations</b> entre ninjas. Cette carte est un <b>graphe</b> : des comptes reliés entre eux. C’est exactement ce qu’enregistre un réseau social. Les notions viennent de l’atelier <a href="activite_snt_reseaux_sociaux.html">Réseaux sociaux</a>.</p>',
    notions=['Représenter un graphe par un <b>dictionnaire de listes</b>', 'Calculer le nombre d’amis d’un compte', 'Construire le graphe à partir des liens', 'Distinguer amitié et abonnement', 'Chercher des amis communs, des comptes isolés'],
    acquis=['dictionnaires', 'listes, `append`, `in`', 'fonctions', 'recherche de maximum'],
    parties=[
        dict(t='La carte des amitiés', blocs=[
            lecon('Un dictionnaire de listes', '<p>À chaque compte, on associe la <b>liste</b> de ses amis. `g["Lee"]` est une liste, que l’on peut parcourir comme les autres. Si l’amitié est réciproque, chaque lien apparaît deux fois : une fois dans chaque liste.</p>',
                  'g = {"Lee": ["Neji", "Tenten"],\n     "Neji": ["Lee"],\n     "Tenten": ["Lee"]}\nprint(g["Lee"])\nprint(len(g["Lee"]))\nfor ami in g["Lee"]:\n    print("Bonjour", ami)\nprint("Neji" in g["Tenten"])', "['Neji', 'Tenten']\n2\nBonjour Neji\nBonjour Tenten\nFalse"),
            question('q1', 'Lire la carte', '''<p><b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'g = «g»\nprint(len(g["«!a»"]), g["«!b»"][0], "«!c»" in g["«!a»"])',
                     ['Repérez la ligne de «!a», puis comptez ses amis.', '`g["«!b»"][0]` est le premier ami de la liste de «!b». Le dernier affichage est `True` ou `False`.', 'Erreur classique : compter les lettres ou les comptes du réseau, au lieu des éléments de la liste.'],
                     depart='g = «!aff»\nprint(len(g["«!a»"]), g["«!b»"][0], "«!c»" in g["«!a»"])', mode='tete', min=4, format='Un nombre, un nom, puis True ou False', donnees=d1,
                     erreurs=[('g = «g»\nprint(len(g["«!a»"]), g["«!b»"][0], "«!c»" not in g["«!a»"])', 'Les deux premières valeurs sont justes. Relisez la question `"«!c»" in g["«!a»"]`.'), ('g = «g»\nprint(len(g["«!a»"]), g["«!b»"][min(1, len(g["«!b»"]) - 1)], "«!c»" in g["«!a»"])', 'L’indice 0 désigne le <b>premier</b> ami de la liste.')],
                     apres='Le nombre d’amis d’un compte s’appelle son <b>degré</b> dans le graphe.'),
            question('q2', 'Le plus populaire', '''<p>Affichez le nom du ninja qui a le <b>plus d’amis</b>, puis ce nombre d’amis.</p>''',
                     'g = «g»\nmeilleur = ""\nmaxi = -1\nfor nom in g:\n    if len(g[nom]) > maxi:\n        maxi = len(g[nom])\n        meilleur = nom\nprint(meilleur, maxi)',
                     ['`for nom in g:` parcourt les noms. Pour chacun, calculez la longueur de sa liste.', 'Un champion provisoire, avec deux variables : le nom et le nombre d’amis.', 'Erreur classique : comparer les listes elles-mêmes. Comparez leurs longueurs, avec `len`.'],
                     depart='g = «!aff»\nmeilleur = ""\nmaxi = -1\n# À compléter\n\nprint(meilleur, maxi)', min=5, format='Un nom et un nombre, séparés par une espace', donnees=d2,
                     erreurs=[('g = «g»\nn = max(g, key=lambda x: g[x])\nprint(n, len(g[n]))', 'Vous avez comparé les listes, et non leurs longueurs.')],
                     apres='Un compte très relié joue un rôle central : une information qui passe par lui atteint vite tout le réseau.'),
            question('q3', 'Construire le graphe', '''<p>Le réseau est enregistré comme une liste de liens. Chaque lien `(a, b)` signifie que a et b sont amis, <b>dans les deux sens</b>.</p><p>Construisez le dictionnaire `g`, puis affichez la liste des amis de <b>«!x»</b>, dans l’ordre des liens.</p>''',
                     'liens = «l»\ng = {}\nfor nom in «g»:\n    g[nom] = []\nfor a, b in liens:\n    g[a].append(b)\n    g[b].append(a)\nprint(g["«!x»"])',
                     ['Chaque compte commence avec une liste vide. Ensuite, chaque lien modifie deux listes.', 'Pour le lien `(a, b)` : `g[a].append(b)`. Et dans l’autre sens ?', 'Erreur classique : oublier la réciproque. b est aussi l’ami de a.'],
                     depart='liens = «!aff»\ng = {}\nfor nom in «g»:\n    g[nom] = []\nfor a, b in liens:\n    # À compléter\n    ...\nprint(g["«!x»"])', min=5, format='La liste affichée, avec ou sans les crochets', donnees=d3,
                     erreurs=[('print([b for a, b in «l» if a == "«!x»"])', 'Il manque des amis : le lien vaut dans les deux sens.')],
                     apres='Une liste de liens est facile à enregistrer. Un dictionnaire de listes est rapide à interroger.'),
            question('q4', 'Le bilan du village', '''<p>Affichez le <b>nombre de liens</b> d’amitié du réseau, puis le <b>nombre moyen d’amis</b> par ninja, arrondi à une décimale avec `round(…, 1)`.</p>''',
                     'g = «g»\ntotal = 0\nfor nom in g:\n    total = total + len(g[nom])\nprint(total // 2, round(total / len(g), 1))',
                     ['Commencez par la somme des degrés, c’est-à-dire de tous les nombres d’amis.', 'Chaque lien figure dans deux listes : il est compté deux fois dans cette somme.', 'Erreur classique : annoncer la somme des degrés comme nombre de liens. Il faut la diviser par 2.'],
                     depart='g = «!aff»\ntotal = 0\n# À compléter\n', min=6, format='Deux nombres, séparés par une espace. Exemple : 9 2.4', donnees=d4,
                     erreurs=[('g = «g»\nt = sum(map(len, g.values()))\nprint(t, round(t / len(g), 1))', 'La moyenne est juste. Mais chaque lien a été compté deux fois.'), ('g = «g»\nt = sum(map(len, g.values())) // 2\nprint(t, round(t / len(g), 1))', 'Le nombre de liens est juste. Mais la moyenne se calcule avec la somme des nombres d’amis.')],
                     apres='La somme des degrés est toujours le double du nombre de liens : c’est une propriété de tous les graphes de ce type.'),
        ]),
        dict(t='S’abonner n’est pas être amis', blocs=[
            lecon('Un lien à sens unique', '<p>Sur certains réseaux, on <b>s’abonne</b> à un compte sans que l’inverse soit vrai. Le graphe est alors <b>orienté</b> : `suit["Lee"]` est la liste des comptes que Lee suit, et non de ceux qui le suivent.</p>',
                  'suit = {"Lee": ["Gaara", "Neji"], "Neji": ["Gaara"], "Gaara": []}\nprint("Gaara" in suit["Lee"])\nprint("Lee" in suit["Gaara"])', 'True\nFalse'),
            question('q5', 'Les abonnés', '''<p>Affichez la liste des <b>abonnés</b> de «!x», c’est-à-dire de tous les comptes qui le suivent, dans l’ordre du dictionnaire.</p>''',
                     'suit = «g»\nabonnes = []\nfor nom in suit:\n    if "«!x»" in suit[nom]:\n        abonnes.append(nom)\nprint(abonnes)',
                     ['`suit["«!x»"]` donne les comptes que «!x» suit. Ce n’est pas la question.', 'Parcourez tous les comptes, et gardez ceux dont la liste contient «!x».', 'Erreur classique : confondre abonnés et abonnements.'],
                     depart='suit = «!aff»\nabonnes = []\n# À compléter\n\nprint(abonnes)', min=5, format='La liste affichée, avec ou sans les crochets', donnees=d5,
                     erreurs=[('print(«g»["«!x»"])', 'Ce sont les abonnements : les comptes que «!x» suit. On cherche ceux qui suivent «!x».')],
                     apres='Le nombre d’abonnés mesure l’audience d’un compte. C’est ce que regardent les annonceurs.'),
            question('q6', 'Sans retour', '''<p>Affichez la liste des comptes que <b>«!x»</b> suit, mais qui <b>ne le suivent pas</b> en retour, dans l’ordre de sa liste.</p>''',
                     'suit = «g»\nsans = []\nfor nom in suit["«!x»"]:\n    if "«!x»" not in suit[nom]:\n        sans.append(nom)\nprint(sans)',
                     ['Inutile de parcourir tout le réseau : seuls les comptes suivis par «!x» nous intéressent.', 'Pour chaque `nom` de `suit["«!x»"]`, regardez si «!x» est dans `suit[nom]`.', 'Erreur classique : écrire `suit["«!x»"]` dans la condition, au lieu de la liste de l’autre compte.'],
                     depart='suit = «!aff»\nsans = []\n# À compléter\n\nprint(sans)', min=5, format='La liste affichée, avec ou sans les crochets', donnees=d6,
                     erreurs=[('s = «g»\nprint([n for n in s["«!x»"] if "«!x»" in s[n]])', 'Ce sont ceux qui suivent «!x» en retour. On cherche les autres : `not in`.'), ('s = «g»\nprint([n for n in s if "«!x»" in s[n] and n not in s["«!x»"]])', 'C’est l’inverse : ceux qui suivent «!x» sans être suivis.')],
                     apres='Un compte qui suit beaucoup de monde et que presque personne ne suit peut être un faux compte. Les plateformes utilisent ce genre d’indice.'),
        ]),
        dict(t='Missions du Hokage', blocs=[
            question('q7', 'Les amis communs', '''<p>Ici, les amitiés sont de nouveau réciproques. Écrivez la fonction `communs(g, a, b)`, qui renvoie la liste des amis communs à a et b, dans l’ordre de la liste de a.</p><p>Affichez `communs(g, "«!a»", "«!b»")`.</p>''',
                     'g = «g»\n\ndef communs(g, a, b):\n    l = []\n    for nom in g[a]:\n        if nom in g[b]:\n            l.append(nom)\n    return l\n\nprint(communs(g, "«!a»", "«!b»"))',
                     ['Parcourez une liste d’amis, et testez l’appartenance à l’autre.', 'Dans la fonction, a et b sont des paramètres : `g[a]`, sans guillemets.', 'Erreur classique : placer `return` dans la boucle. La fonction s’arrêterait au premier ami.'],
                     depart='g = «!aff»\n\ndef communs(g, a, b):\n    l = []\n    # À compléter\n\n    return l\n\nprint(communs(g, "«!a»", "«!b»"))', min=6, format='La liste affichée, avec ou sans les crochets', donnees=d7,
                     erreurs=[('g = «g»\nprint([n for n in g["«!b»"] if n in g["«!a»"]])', 'Les noms sont justes, mais dans l’ordre de la liste de «!b». Parcourez celle de «!a».'), ('g = «g»\nprint([n for n in g["«!a»"] if n not in g["«!b»"]])', 'Ce sont les amis de «!a» qui ne sont pas ceux de «!b».')],
                     apres='« Vous avez 4 amis en commun » : cette phrase vient d’un calcul comme celui-ci.'),
            question('q8', 'Un compte disparaît', '''<p><b>«!x»</b> supprime son compte. Il faut le retirer du dictionnaire, mais aussi des listes de ses amis. `del g[cle]` supprime une clé, et `liste.remove(valeur)` retire une valeur d’une liste.</p><p>Affichez le <b>nombre de liens restants</b>, puis la liste des comptes qui n’ont <b>plus aucun ami</b>.</p>''',
                     'g = «g»\nfor ami in g["«!x»"]:\n    g[ami].remove("«!x»")\ndel g["«!x»"]\n\ntotal = 0\nisoles = []\nfor nom in g:\n    total = total + len(g[nom])\n    if g[nom] == []:\n        isoles.append(nom)\nprint(total // 2, isoles)',
                     ['Dans quel ordre ? Il faut la liste d’amis de «!x» pour prévenir chacun, donc la suppression vient après.', 'Pour chaque `ami` de `g["«!x»"]` : `g[ami].remove("«!x»")`. Ensuite `del g["«!x»"]`. Puis refaites le bilan.', 'Erreur classique : supprimer seulement la clé. Le compte resterait « fantôme » dans les listes des autres.'],
                     depart='g = «!aff»\n# 1. retirer le compte\n\n# 2. faire le bilan\ntotal = 0\nisoles = []\n\nprint(total // 2, isoles)', min=10, format='Un nombre puis une liste', donnees=d8,
                     erreurs=[('g = «g»\ndel g["«!x»"]\nprint(sum(map(len, g.values())) // 2, [n for n in g if g[n] == []])', 'Le compte est encore présent dans les listes de ses amis.'), ('g = «g»\nt = sum(map(len, g.values())) // 2\nx = g["«!x»"]\nprint(t, [n for n in g if g[n] == ["«!x»"]])', 'Les comptes isolés sont justes, mais vous avez compté les liens avant la suppression.')],
                     apres='Supprimer un compte ne supprime pas tout : messages envoyés, photos partagées par d’autres… Le droit à l’effacement existe, mais il faut le demander.'),
        ]),
        dict(t='La salle des parchemins', plus=True, blocs=[
            question('q9', '★ Les ensembles', '''<p>Un <b>ensemble</b> (`set`) ne contient jamais deux fois la même valeur. Avec deux ensembles A et B, `A & B` donne les éléments communs, et `A | B` ceux qui sont dans l’un ou dans l’autre.</p><p>La <b>ressemblance</b> entre deux comptes est : nombre d’amis communs ÷ nombre d’amis de l’un ou de l’autre. Affichez celle de «!a» et «!b», en pourcentage entier : `round(100 * … )`.</p>''',
                     'g = «g»\na = set(g["«!a»"])\nb = set(g["«!b»"])\nprint(len(a & b), len(a | b), round(100 * len(a & b) / len(a | b)))',
                     ['Transformez chaque liste d’amis en ensemble avec `set(…)`.', 'Le nombre d’éléments d’un ensemble se calcule avec `len`.', 'Erreur classique : additionner les longueurs des deux listes. Les amis communs seraient comptés deux fois.'],
                     depart='g = «!aff»\na = set(g["«!a»"])\nb = set(g["«!b»"])\n\n# Affichez : nombre d’amis communs, taille de A | B, pourcentage\n', min=5, format='Trois nombres : communs, réunion, pourcentage', donnees=d9,
                     erreurs=[('g = «g»\na = g["«!a»"]\nb = g["«!b»"]\nc = len(set(a) & set(b))\nprint(c, len(a) + len(b), round(100 * c / (len(a) + len(b))))', 'Les amis communs sont comptés deux fois dans le total. Utilisez `a | b`.')],
                     apres='C’est l’indice de Jaccard. On s’en sert pour comparer des goûts, des textes ou des listes d’achats.'),
            question('q10', '★ Un cercle soudé', '''<p>Les amis de <b>«!x»</b> sont-ils amis entre eux ? Comptez les <b>paires</b> d’amis de «!x» qui sont elles-mêmes amies. Comparez ce nombre au nombre total de paires possibles : n × (n − 1) ÷ 2, pour n amis.</p><p>Affichez ces deux nombres.</p>''',
                     'g = «g»\nv = g["«!x»"]\nn = len(v)\nnb = 0\nfor i in range(n):\n    for j in range(i + 1, n):\n        if v[j] in g[v[i]]:\n            nb = nb + 1\nprint(nb, n * (n - 1) // 2)',
                     ['Il faut examiner chaque paire une seule fois : deux boucles, sur les indices i et j.', 'Si j commence à `i + 1`, chaque paire est vue une fois. Les deux ninjas sont `v[i]` et `v[j]`.', 'Erreur classique : faire partir j de 0. Chaque amitié serait comptée deux fois.'],
                     depart='g = «!aff»\nv = g["«!x»"]\nn = len(v)\nnb = 0\n# À compléter\n\nprint(nb, n * (n - 1) // 2)', min=7, format='Deux nombres, séparés par une espace', donnees=d10,
                     erreurs=[('g = «g»\nv = g["«!x»"]\nprint(sum(a in g[b] for a in v for b in v), len(v) * (len(v) - 1) // 2)', 'Chaque amitié a été comptée deux fois.')],
                     apres='Le rapport de ces deux nombres s’appelle le <b>coefficient de regroupement</b>. Il est élevé dans les vrais réseaux sociaux : nos amis se connaissent souvent.'),
            question('q11', '★ Un tableau de 0 et de 1', '''<p>Autre représentation : la <b>matrice d’adjacence</b>. C’est une liste de listes `m`, où `m[i][j]` vaut 1 si les comptes d’indices i et j sont amis, et 0 sinon. Les indices sont ceux de la liste `noms`.</p><p>Affichez la ligne de <b>«!a»</b>, puis le nombre d’amis communs à <b>«!a»</b> et <b>«!b»</b> : c’est la somme des produits `m[i][k] * m[k][j]`, pour tous les k.</p>''',
                     'noms = «g»\nliens = «l»\nn = len(noms)\nm = []\nfor i in range(n):\n    m.append([0] * n)\nfor a, b in liens:\n    i = noms.index(a)\n    j = noms.index(b)\n    m[i][j] = 1\n    m[j][i] = 1\n\ni = noms.index("«!a»")\nj = noms.index("«!b»")\ns = 0\nfor k in range(n):\n    s = s + m[i][k] * m[k][j]\nprint(m[i], s)',
                     ['Créez d’abord n lignes de n zéros, puis placez les 1 en parcourant les liens.', '`noms.index(a)` donne l’indice du nom a. N’oubliez pas la symétrie : deux cases par lien.', 'Erreur classique : écrire `m = [[0] * n] * n`. Les n lignes seraient en fait une seule et même liste.'],
                     depart='noms = «g»\nliens = «!aff»\nn = len(noms)\nm = []\nfor i in range(n):\n    m.append([0] * n)\n# À compléter\n', min=9, format='Une liste de 0 et de 1, puis un nombre', donnees=d11,
                     erreurs=[('n = «g»\nl = «l»\nprint([int(("«!a»", x) in l) for x in n], sum((("«!a»", x) in l or (x, "«!a»") in l) and (("«!b»", x) in l or (x, "«!b»") in l) for x in n))', 'Il manque des 1 dans la ligne : chaque lien remplit deux cases, `m[i][j]` et `m[j][i]`.')],
                     apres='Le calcul effectué est celui d’un produit de matrices. Les moteurs de recherche et l’intelligence artificielle en font des milliards.'),
            question('q12', '★ Vos amis ont plus d’amis que vous', '''<p>C’est un résultat étonnant, vrai sur la plupart des réseaux. Vérifions-le ici.</p><p>Comptez les ninjas dont les amis ont, <b>en moyenne</b>, strictement plus d’amis qu’eux. Affichez ce nombre, puis celui du ninja pour qui cette moyenne est la plus <b>grande</b>, arrondie à 2 décimales.</p>''',
                     'g = «g»\nnb = 0\nmaxi = 0\nfor nom in g:\n    s = 0\n    for ami in g[nom]:\n        s = s + len(g[ami])\n    moyenne = s / len(g[nom])\n    if moyenne > len(g[nom]):\n        nb = nb + 1\n    if moyenne > maxi:\n        maxi = moyenne\nprint(nb, round(maxi, 2))',
                     ['Pour chaque ninja : calculez la moyenne des nombres d’amis de ses amis.', 'Deux boucles imbriquées : `for nom in g:`, puis `for ami in g[nom]:`. Le total repart de 0 pour chaque ninja.', 'Erreur classique : ne pas remettre `s` à 0 au début de chaque tour.'],
                     depart='g = «!aff»\nnb = 0\nmaxi = 0\n# À compléter\n\nprint(nb, round(maxi, 2))', min=7, format='Deux nombres, séparés par une espace', donnees=d12,
                     apres='L’explication : les comptes très populaires figurent dans beaucoup de listes, et tirent donc beaucoup de moyennes vers le haut. Se comparer aux autres en ligne est trompeur.'),
        ]),
    ],
    cours=[
        cours('graphe', 'Le graphe', '''<ul><li><b>Sommet</b> : un compte.</li><li><b>Arête</b> (ou lien) : une relation entre deux comptes.</li><li><b>Degré</b> : le nombre de liens d’un sommet.</li></ul><p>Un graphe est <b>orienté</b> si les liens ont un sens (abonnement), et non orienté s’ils sont réciproques (amitié).</p><div class="retain"><b>À retenir.</b> Dans un graphe non orienté, la somme des degrés est le double du nombre de liens.</div>'''),
        cours('python', 'Le graphe en Python', '''<pre>g = {"Lee": ["Neji", "Tenten"],
     "Neji": ["Lee"],
     "Tenten": ["Lee"]}</pre><table><thead><tr><th>Écriture</th><th>Sens</th></tr></thead><tbody><tr><td>`g["Lee"]`</td><td>la liste des amis de Lee</td></tr><tr><td>`len(g["Lee"])`</td><td>son nombre d’amis</td></tr><tr><td>`"Neji" in g["Lee"]`</td><td>sont-ils amis ?</td></tr><tr><td>`for nom in g:`</td><td>parcourt tous les comptes</td></tr></tbody></table>'''),
        cours('construire', 'Construire le graphe', '''<pre>g = {}
for nom in noms:
    g[nom] = []
for a, b in liens:
    g[a].append(b)
    g[b].append(a)</pre><p>Pour un réseau d’abonnements, on ne garde que la première des deux dernières lignes.</p>'''),
        cours('modifier', 'Modifier le réseau', '''<ul><li>`g[a].append(b)` ajoute b à la liste de a.</li><li>`g[a].remove(b)` retire b de la liste de a. Si b n’y est pas, Python signale une erreur.</li><li>`del g[a]` supprime la clé a.</li></ul>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li><b>Ensemble</b> : `set(l)`, `A & B` (intersection), `A | B` (réunion), `A - B` (différence).</li><li><b>Matrice d’adjacence</b> : une liste de listes de 0 et de 1.</li><li><b>Coefficient de regroupement</b> : la part des paires d’amis qui sont amies entre elles.</li></ul>'''),
    ],
    quiz=[
        quiz('Dans le graphe d’un réseau social, un sommet représente…', ['un lien', 'un compte', 'un message', 'un groupe'], 1, 'Les liens relient les comptes.'),
        quiz('`g = {"Lee": ["Neji"], "Neji": ["Lee"]}`. Combien y a-t-il de liens d’amitié ?', ['0', '1', '2', '4'], 1, 'Le même lien apparaît dans les deux listes.'),
        quiz('Que renvoie `len(g["Lee"])` ?', ['Le nombre de comptes', 'Le nombre d’amis de Lee', 'Le nombre de lettres de Lee', 'Le nombre de liens'], 1, '`g["Lee"]` est la liste de ses amis.'),
        quiz('La somme des degrés vaut 24. Combien y a-t-il de liens ?', ['48', '24', '12', '6'], 2, 'Chaque lien est compté deux fois.'),
        quiz('Un graphe d’abonnements est…', ['orienté', 'non orienté', 'toujours réciproque', 'sans sommet'], 0, 'On peut suivre quelqu’un sans être suivi.'),
        quiz('Pour trouver les abonnés de Lee, il faut…', ['lire `suit["Lee"]`', 'chercher "Lee" dans toutes les listes', 'compter les clés', 'trier le dictionnaire'], 1, '`suit["Lee"]` donne seulement ceux que Lee suit.'),
        quiz('`for ami in g["Lee"]:` parcourt…', ['tous les comptes', 'les amis de Lee', 'les lettres de Lee', 'les liens'], 1, 'C’est un parcours de liste.'),
        quiz('Supprimer seulement la clé d’un compte laisse…', ['tout en ordre', 'son nom dans les listes des autres', 'une liste vide', 'deux comptes'], 1, 'Il faut aussi le retirer des listes de ses amis.'),
        quiz('★ `{1, 2, 3} & {2, 3, 4}` vaut…', ['{1, 2, 3, 4}', '{2, 3}', '{1, 4}', '5'], 1, 'C’est l’intersection des deux ensembles.'),
    ])
