from commun import *

DESSIN = '<svg class="banner" viewBox="0 0 960 170" role="img" aria-label="Trois parchemins anciens, une loupe et une maquette de navire">' + ciel('#6b4a2c', '#c99a5f') + '''
<path d="M0 138h960v32H0z" fill="#4a2f1a"/><path d="M0 138h960v6H0z" fill="#80532e"/>
<g stroke="#a5814a" stroke-width="2"><g transform="rotate(-7 210 90)"><path d="M150 40q60-10 120 0v98q-60-10-120 0z" fill="#f3dfae"/></g><g transform="rotate(3 370 90)"><path d="M310 36q60-10 120 0v98q-60-10-120 0z" fill="#f6e5ba"/></g><g transform="rotate(9 530 90)"><path d="M470 42q60-10 120 0v98q-60-10-120 0z" fill="#f0d9a2"/></g></g>
<g font-family="ui-monospace,monospace" font-size="15" fill="#6f4b22"><g transform="rotate(-7 210 90)"><text x="166" y="66">0 1 0 1</text><text x="166" y="90">1 0 0 1</text><text x="166" y="114">0 0 1 0</text></g><g transform="rotate(3 370 90)"><text x="326" y="64">1 0 0 1</text><text x="326" y="88">0 0 1 1</text><text x="326" y="112">1 0 1 0</text></g><g transform="rotate(9 530 90)"><text x="486" y="68">0 0 1 1</text><text x="486" y="92">1 1 0 0</text><text x="486" y="116">0 1 0 1</text></g></g>
<g><circle cx="440" cy="92" r="30" fill="#dff1fb" opacity=".55"/><circle cx="440" cy="92" r="30" fill="none" stroke="#2f2a26" stroke-width="6"/><path d="M462 114l30 30" stroke="#2f2a26" stroke-width="10" stroke-linecap="round"/></g>
<g><path d="M706 112h156l-22 20H726z" fill="#5d3518"/><path d="M736 112V44M784 112V26M830 112V50" stroke="#3c210e" stroke-width="4"/><path d="M714 54h44q6 20 0 42h-44q8-20 0-42zM760 36h50q7 28 0 60h-50q8-30 0-60zM812 58h38q6 18 0 38h-38q7-18 0-38z" fill="#fbf1d8"/><path d="M784 26l24 6-24 7z" fill="#c33a2e"/><path d="M750 138v-6h70v6z" fill="#2b170a"/></g></svg>'''

def b8(s): return ''.join(f'{ord(c):08b}' for c in s)
def coul(r): return '#' + ''.join(f'{r.randint(17, 250):02X}' for _ in range(3))

def trois(r):
    m = r.choice(['AIGLE', 'SABRE', 'TRESOR', 'CRYPTE', 'STATUE', 'JARDIN', 'GLOBE', 'CROIX', 'CAVE', 'PUITS', 'MOULIN', 'TOUR', 'GROTTE', 'PONT', 'CHENE', 'ARCHE', 'PHARE', 'CANON'])
    b = b8(m)
    while len(b) % 3: m += '!'; b = b8(m)
    return dict(a=b[0::3], b=b[1::3], c=b[2::3])

PHRASES = ['le tresor est cache derriere la grande statue de pierre et personne ne le cherche', 'cherchez la clef de la crypte sous la dalle de pierre blanche pres de la fenetre', 'prenez le sentier de gauche et comptez cent pas vers le grand chene de la clairiere', 'montez en haut de la tour et regardez le reflet de la lune dans le verre de la lanterne',
           'rendez vous ce soir devant la vieille eglise avec une lampe et une corde de dix metres', 'le capitaine a enterre le coffre au pied de la croix de pierre a trente metres de la mer']
def cesar(r):
    k = r.randint(2, 24)
    return dict(m=''.join(chr(97 + (ord(c) - 97 + k) % 26) if c != ' ' else c for c in r.choice(PHRASES)))

def bande(r):
    t, c = '', r.choice('01')
    for _ in range(r.randint(7, 10)): t += c * r.choice([1, 2, 3, 5, 6, 8, 9]); c = '10'[int(c)]
    return dict(s=t)

TP = dict(
    numero=2, label='TP Nombres 2', titre='Le secret des trois parchemins', univers='Tintin', court='TPN2',
    desc='TP de Python en ligne pour la seconde, dans l’univers de Tintin : coder les caractères et les couleurs, découper un texte, avec indices et corrigés.',
    dessin=DESSIN,
    recit='<p>Dans le mât d’une vieille maquette, Tintin découvre un parchemin couvert de 0 et de 1. Il en existe deux autres. Dans le TP précédent, les bits étaient des nombres. Mais pour un ordinateur, <b>tout</b> est nombre : les lettres et les couleurs aussi. Tout dépend de la façon de lire les bits.</p>',
    notions=['Découper un texte : `texte[a:b]`', 'Avancer par paquets : `range(0, n, 8)`', 'Passer d’un caractère à son code : `ord` et `chr`', 'Lire et écrire en hexadécimal', 'Décoder une couleur `#RRVVBB`'],
    acquis=['binaire', 'parcours d’un texte', 'fonctions', 'accumulateur'],
    parties=[
        dict(t='Découper', blocs=[
            lecon('Une tranche de texte', '<p>`texte[a:b]` donne les caractères de l’indice a <b>compris</b> à l’indice b <b>non compris</b>. Sans a, on part du début. Sans b, on va jusqu’à la fin.</p>',
                  'mot = "PARCHEMIN"\nprint(mot[0:4])\nprint(mot[4:])\nprint(mot[2:5])', 'PARC\nHEMIN\nRCH'),
            question('q1', 'Le mot déchiré', '''<p><b>Sans ordinateur</b>, qu’affiche ce programme ?</p>''', 'mot = "«!m»"\nprint(mot[«a»:«b»] + mot[:2])',
                     ['Écrivez les indices au-dessus des lettres, en partant de 0.', '`mot[«a»:«b»]` contient «b» − «a» lettres. La lettre d’indice «b» n’y est pas.', 'Erreur classique : prendre la lettre d’indice «b», ou compter à partir de 1.'],
                     depart='mot = "«!m»"\nprint(mot[«a»:«b»] + mot[:2])', mode='tete', min=4,
                     donnees=lambda r: dict(m=r.choice(['CAPITAINE', 'PROFESSEUR', 'AVENTURIER', 'DETECTIVE', 'PARCHEMINS', 'CARAVELLE', 'MOULINSART', 'JOURNALISTE']), a=r.randint(3, 4), b=r.randint(6, 7)),
                     erreurs=[('m = "«!m»"\nprint(m[«a»:«b» + 1] + m[:3])', 'La fin n’est pas comprise dans la tranche : vous avez pris une lettre de trop à chaque fois.'), ('m = "«!m»"\nprint(m[«a» - 1:«b» - 1] + m[:2])', 'Vous avez compté à partir de 1. Le premier indice est 0.')],
                     apres='La longueur de `texte[a:b]` est b − a : pratique pour vérifier.'),
            question('q2', 'La couleur du sceau', '''<p>Une couleur s’écrit `#RRVVBB` : deux chiffres hexadécimaux pour le rouge, deux pour le vert, deux pour le bleu. `int("FF", 16)` donne 255.</p><p>Affichez les trois valeurs décimales de la couleur «c».</p>''',
                     'couleur = "«!c»"\nr = int(couleur[1:3], 16)\nv = int(couleur[3:5], 16)\nb = int(couleur[5:7], 16)\nprint(r, v, b)',
                     ['Le caractère `#` occupe l’indice 0. Le rouge commence donc à l’indice 1.', 'Le rouge est `couleur[1:3]`. Continuez pour le vert et le bleu, puis convertissez avec `int(..., 16)`.', 'Erreur classique : oublier le 16. Python lirait le texte comme un nombre décimal, ou signalerait une erreur.'],
                     depart='couleur = "«!c»"\nr = int(couleur[1:3], 16)\n# À compléter\n\nprint(r, v, b)', min=5, format='Trois nombres, séparés par des espaces', donnees=lambda r: dict(c=coul(r)),
                     erreurs=[('c = "«!c»"\nprint(int(c[5:7], 16), int(c[3:5], 16), int(c[1:3], 16))', 'L’ordre est rouge, vert, bleu.'), ('c = "«!c»"\nprint(c[1:3], c[3:5], c[5:7])', 'Le découpage est bon. Il reste à convertir en décimal avec `int(..., 16)`.')],
                     apres='Trois octets, soit 256 × 256 × 256 : plus de 16 millions de couleurs possibles.'),
            lecon('Chaque caractère a un numéro', '<p>`ord(c)` donne le numéro d’un caractère, et `chr(n)` le caractère numéro n. Les lettres se suivent : A vaut 65, B vaut 66… et a vaut 97.</p><p>`range(0, 24, 8)` avance de 8 en 8 : 0, 8, 16. C’est le moyen de traiter un texte par paquets.</p>',
                  'print(ord("A"), chr(66))\ntexte = "ABCDEF"\nfor i in range(0, 6, 2):\n    print(texte[i:i+2])', '65 B\nAB\nCD\nEF'),
            question('q3', 'Le premier parchemin', '''<p>Le message est écrit en binaire, avec <b>8 bits par caractère</b>. Découpez-le en octets, convertissez chaque octet en nombre, puis en caractère.</p>''',
                     'bits = "«!b»"\ntexte = ""\nfor i in range(0, len(bits), 8):\n    octet = bits[i:i+8]\n    texte = texte + chr(int(octet, 2))\nprint(texte)',
                     ['Une boucle qui avance de 8 en 8 : `for i in range(0, len(bits), 8):`.', 'L’octet est `bits[i:i+8]`. Son numéro est `int(octet, 2)`, et son caractère `chr(...)`.', 'Erreur classique : oublier le pas de 8. Les paquets se chevaucheraient.'],
                     depart='bits = "«!b»"\ntexte = ""\nfor i in range(0, len(bits), 8):\n    # À compléter\n    ...\nprint(texte)', min=7,
                     donnees=lambda r: dict(b=b8(r.choice(['LICORNE', 'BOUSSOLE', 'GALION', 'CORSAIRE', 'ILE PERDUE', 'RAPIERE', 'LANTERNE', 'VIGIE', 'TEMPETE', 'ANTILLES', 'PAVILLON', 'AMARRES', 'CARTE', 'HUBLOT']))),
                     erreurs=[('print(chr(int("«!b»"[-8:], 2)))', 'Il ne reste que la dernière lettre : ajoutez chaque caractère au texte déjà construit.'), ('b = "«!b»"\nprint(*[int(b[i:i+8], 2) for i in range(0, len(b), 8)])', 'Ce sont les numéros des lettres. Il reste à appliquer `chr`.')],
                     apres='Les bits sont les mêmes que dans le TP précédent. Seule la façon de les lire a changé.'),
        ]),
        dict(t='Coder', blocs=[
            question('q4', 'La réponse de Tintin', '''<p>Tintin répond par radio, lettre par lettre, avec les numéros des caractères. Écrivez la fonction `codes(texte)` qui renvoie la <b>liste</b> des numéros. Affichez `codes("«!m»")`.</p>''',
                     'def codes(texte):\n    liste = []\n    for c in texte:\n        liste.append(ord(c))\n    return liste\n\nprint(codes("«!m»"))',
                     ['Partez d’une liste vide et remplissez-la dans une boucle (TP 5).', 'Le numéro du caractère c est `ord(c)`.', 'Erreur classique : écrire le mot en minuscules. a et A n’ont pas le même numéro.'],
                     depart='def codes(texte):\n    liste = []\n    # À compléter\n\n    return liste\n\nprint(codes("«!m»"))', min=4, format='La liste affichée, avec ou sans les crochets', donnees=lambda r: dict(m=r.choice(['ARRIVE', 'ATTENDS', 'DANGER', 'SUIS LA', 'CACHEZ', 'FUYEZ', 'MILOU', 'PRET', 'SECOURS', 'DEMAIN', 'MINUIT', 'NEPTUNE'])),
                     erreurs=[('print([ord(c) for c in "«!m»".lower()])', 'Ce sont les numéros des minuscules. Gardez le mot en majuscules.'), ('print([ord(c) - 64 for c in "«!m»"])', 'C’est la place dans l’alphabet. On veut le numéro donné par `ord`.')],
                     apres='L’espace aussi est un caractère : son numéro est 32.'),
            question('q5', 'Le poids des accents', '''<p>Les caractères sans accent tiennent sur <b>1 octet</b>. En UTF-8, le codage utilisé sur le Web, les lettres accentuées (é, è, à, ç…) en prennent <b>2</b>.</p><p>Les caractères dont le numéro dépasse 127 sont ceux qui prennent 2 octets. Affichez le nombre de <b>caractères</b>, puis le nombre d’<b>octets</b> de cette phrase : « «!p» »</p>''',
                     'phrase = "«!p»"\noctets = 0\nfor c in phrase:\n    if ord(c) > 127:\n        octets = octets + 2\n    else:\n        octets = octets + 1\nprint(len(phrase), octets)',
                     ['Le nombre de caractères est donné par `len`.', 'Pour les octets : un accumulateur, auquel on ajoute 2 si `ord(c) > 127`, et 1 sinon.', 'Erreur classique : oublier les espaces et la ponctuation. Ce sont des caractères, qui pèsent 1 octet.'],
                     depart='phrase = "«!p»"\noctets = 0\n# À compléter\n\nprint(len(phrase), octets)', min=5, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: dict(p=r.choice(['Le trésor est caché', 'Une île', 'Un été', 'La clé dorée', 'Le blé a gelé']) + r.choice([' près du château', ' à côté', ' derrière la forêt', ' où la mère a pêché']) + r.choice([', déjà.', ' en février.', ' ; garçon, tais-toi.', '.', ' !'])),
                     erreurs=[('p = "«!p»"\nprint(len(p), len(p))', 'Les lettres accentuées comptent pour 2 octets.'), ('p = "«!p»"\nprint(len(p), 2 * len(p))', 'Seuls les caractères accentués pèsent 2 octets. Les autres en pèsent 1.')],
                     apres='Quand un texte affiche « Ã© » à la place de « é », c’est que deux octets ont été lus comme deux caractères : le mauvais codage a été choisi.'),
            question('q6', 'L’inspection de Dupond et Dupont', '''<p>Les deux policiers veulent classer chaque caractère. Je dirais même plus : ils veulent un <b>compte</b> exact.</p><p>Dans ce texte, comptez les <b>majuscules</b>, puis les <b>chiffres</b>. Python sait comparer des caractères : `"A" <= c <= "Z"` est vrai pour une majuscule.</p>''',
                     'texte = "«!t»"\nmaj = 0\nchiffres = 0\nfor c in texte:\n    if "A" <= c <= "Z":\n        maj = maj + 1\n    if "0" <= c <= "9":\n        chiffres = chiffres + 1\nprint(maj, chiffres)',
                     ['Il faut deux compteurs et un parcours du texte.', 'Pour les chiffres, c’est le même type de test : `"0" <= c <= "9"`.', 'Erreur classique : écrire `0 <= c <= 9` sans guillemets. Python refuse de comparer un texte et un nombre.'],
                     depart='texte = "«!t»"\nmaj = 0\nchiffres = 0\n# À compléter\n\nprint(maj, chiffres)', min=5, format='Deux nombres, séparés par une espace',
                     donnees=lambda r: dict(t=''.join(r.choice(['Dupont', 'Dupond', 'XFLR', 'xflr', 'Agent', 'quai', 'Ottokar', 'Porte', 'KARABOUDJAN']) + r.choice(['-', ' ', '/']) + str(r.randint(3, 99999)) + r.choice([' ', '. ', ' ; ']) for _ in range(5)).strip()),
                     erreurs=[('t = "«!t»"\nprint(sum("0" <= c <= "9" for c in t), sum("A" <= c <= "Z" for c in t))', 'Les deux nombres sont échangés : les majuscules d’abord.'), ('t = "«!t»"\nprint(sum("a" <= c <= "z" for c in t), sum("0" <= c <= "9" for c in t))', 'Vous avez compté les minuscules.')],
                     apres='Ces comparaisons utilisent les numéros des caractères. C’est ainsi qu’un site vérifie qu’un mot de passe contient une majuscule et un chiffre.'),
        ]),
        dict(t='Les trois parchemins réunis', blocs=[
            lecon('Écrire en hexadécimal', '<p>`f"{n:02X}"` écrit n en hexadécimal, en majuscules, sur 2 chiffres au moins. Le 0 demande de compléter avec des zéros.</p>', 'n = 10\nprint(f"{255:02X}", f"{n:02X}")', 'FF 0A'),
            question('q7', 'Le négatif', '''<p>Haddock a photographié une tache d’encre, mais il n’a que le <b>négatif</b>. Dans un négatif, chaque composante x devient 255 − x.</p><p>Écrivez la fonction `negatif(couleur)`, qui reçoit et renvoie un code `#RRVVBB`. Affichez `negatif("«!c»")`.</p>''',
                     'def negatif(couleur):\n    resultat = "#"\n    for i in range(1, 7, 2):\n        x = int(couleur[i:i+2], 16)\n        resultat = resultat + f"{255 - x:02X}"\n    return resultat\n\nprint(negatif("«!c»"))',
                     ['Découpez les trois composantes, comme à la question 2, calculez 255 − x, puis réécrivez en hexadécimal.', 'Une boucle évite de tout écrire trois fois : `for i in range(1, 7, 2):`, avec `couleur[i:i+2]`.', 'Erreur classique : oublier de remettre le `#` au début, ou écrire le résultat en décimal.'],
                     depart='def negatif(couleur):\n    resultat = "#"\n    # À compléter\n\n    return resultat\n\nprint(negatif("#000000"))     # doit afficher #FFFFFF\nprint(negatif("«!c»"))', min=8, format='Un code couleur, avec le #', donnees=lambda r: dict(c=coul(r)),
                     erreurs=[('c = "«!c»"\nprint("#" + "".join(str(255 - int(c[i:i+2], 16)) for i in (1, 3, 5)))', 'Les valeurs sont justes, mais écrites en décimal. Utilisez `f"{255 - x:02X}"`.'), ('c = "«!c»"\nprint("".join(f"{255 - int(c[i:i+2], 16):02X}" for i in (1, 3, 5)))', 'Il manque le `#` au début.')],
                     apres='Les filtres photo font exactement cela, pour chaque pixel.'),
            question('q8', 'Par transparence', '''<p>« Trois frères unis. Trois navires voguant de conserve parleront. » Tintin superpose les trois parchemins devant une lampe : il faut lire <b>un bit de chacun, à tour de rôle</b>.</p>
<p>Le premier bit vient de `p1`, le deuxième de `p2`, le troisième de `p3`, le quatrième de `p1`, et ainsi de suite. Reconstituez la suite de bits, puis décodez-la (8 bits par caractère). <b>Quel est le mot ?</b></p>''',
                     'p1 = "«!a»"\np2 = "«!b»"\np3 = "«!c»"\n\nbits = ""\nfor i in range(len(p1)):\n    bits = bits + p1[i] + p2[i] + p3[i]\n\ntexte = ""\nfor i in range(0, len(bits), 8):\n    texte = texte + chr(int(bits[i:i+8], 2))\nprint(texte)',
                     ['Il y a deux étapes : mélanger les trois textes, puis décoder comme à la question 3. Affichez `bits` pour vérifier la première étape.', 'Les trois textes ont la même longueur : pour chaque i, ajoutez `p1[i] + p2[i] + p3[i]`.', 'Erreur classique : mettre les parchemins bout à bout, `p1 + p2 + p3`. Le message serait illisible.'],
                     depart='p1 = "«!a»"\np2 = "«!b»"\np3 = "«!c»"\n\nbits = ""\n# 1. mélanger les trois parchemins\n\n# 2. décoder\ntexte = ""\n\nprint(texte)', min=10, format='Le mot, avec sa ponctuation s’il y en a', donnees=trois,
                     erreurs=[('a, b, c = "«!a»", "«!b»", "«!c»"\nprint("".join(x + y + z for x, y, z in zip(a, b, c)))', 'La suite de bits est bonne ! Il reste à la décoder, octet par octet.')],
                     apres='Un parchemin seul ne révèle rien. Partager un secret en plusieurs morceaux est une vraie technique de sécurité.'),
        ]),
        dict(t='Le cabinet des codes', plus=True, blocs=[
            lecon('Agir bit par bit', '<p>`&` (ET), `|` (OU) et `^` (XOR) comparent deux nombres bit par bit. `n >> 8` décale les bits de 8 places vers la droite. Le XOR a une propriété étonnante : l’appliquer deux fois redonne la valeur de départ.</p>',
                  'print(12 & 10, 12 | 10, 12 ^ 10)\nprint((77 ^ 42) ^ 42)\nprint(1024 >> 8)', '8 14 6\n77\n4'),
            question('q9', '★ Le chiffre du général', '''<p>Chaque caractère a été chiffré par un XOR avec la clé «k» : code reçu = `ord(c) ^ «k»`. Déchiffrez la liste.</p>''',
                     'recus = «l»\ntexte = ""\nfor n in recus:\n    texte = texte + chr(n ^ «k»)\nprint(texte)',
                     ['Comment annuler un XOR ? Relisez la leçon.', 'Appliquez le même XOR à chaque nombre, puis `chr`.', 'Erreur classique : confondre `^` et `**`. En Python, `^` n’est pas une puissance.'],
                     depart='recus = «l»\ntexte = ""\n# À compléter\n\nprint(texte)', min=5,
                     donnees=lambda r: (lambda k, m: dict(k=k, l=[ord(c) ^ k for c in m]))(r.randint(130, 250), r.choice(['SCEPTRE D OTTOKAR', 'CHATEAU DE MOULIN', 'AFFAIRE TOURNESOL', 'SEPT BOULES', 'TEMPLE DU SOLEIL', 'CRABE D OR', 'OREILLE CASSEE', 'LOTUS BLEU', 'ETOILE MYSTERE', 'COKE EN STOCK', 'BIJOUX VOLES', 'VOL POUR SYDNEY'])),
                     erreurs=[('print(*«l»)', 'Les nombres n’ont pas été déchiffrés.')],
                     apres='Avec une clé aléatoire aussi longue que le message, et utilisée une seule fois, ce chiffrement est impossible à casser.'),
            question('q10', '★ Le canal vert', '''<p>Une couleur peut tenir dans un seul nombre : `rouge * 65536 + vert * 256 + bleu`. Sans passer par un texte, retrouvez les trois composantes de la couleur numéro «n», avec `>>` et `& 255`.</p>''',
                     'n = «n»\nprint((n >> 16) & 255, (n >> 8) & 255, n & 255)',
                     ['`& 255` ne garde que les 8 bits de droite.', 'Pour le vert, décalez d’abord de 8 bits. Pour le rouge, de 16 bits.', 'Erreur classique : oublier le masque `& 255` pour le vert. Il resterait aussi les bits du rouge.'],
                     min=5, format='Trois nombres, séparés par des espaces', donnees=lambda r: dict(n=r.randint(40, 250) * 65536 + r.randint(20, 250) * 256 + r.randint(20, 250)),
                     erreurs=[('n = «n»\nprint(n >> 16, n >> 8, n & 255)', 'Pour le vert, il faut aussi masquer : `(n >> 8) & 255`.'), ('n = «n»\nprint(n & 255, (n >> 8) & 255, n >> 16)', 'L’ordre demandé est rouge, vert, bleu.')],
                     apres='Décaler de 8 bits revient à diviser par 256. Le processeur le fait bien plus vite qu’une division.'),
            question('q11', '★ Compresser une bande', '''<p>Une ligne d’image en noir et blanc contient de longues suites identiques. On la compresse en notant la <b>longueur de chaque suite</b> : `0001111011` devient 3, 4, 1, 2.</p><p>Affichez la liste des longueurs pour la ligne `«!s»`.</p>''',
                     's = "«!s»"\nlongueurs = []\nn = 1\nfor i in range(1, len(s)):\n    if s[i] == s[i - 1]:\n        n = n + 1\n    else:\n        longueurs.append(n)\n        n = 1\nlongueurs.append(n)\nprint(longueurs)',
                     ['Comparez chaque caractère au précédent. S’il est identique, la suite s’allonge.', 'S’il est différent : ajoutez la longueur à la liste, et repartez de 1.', 'Erreur classique : oublier la dernière suite. Après la boucle, il faut encore l’ajouter.'],
                     depart='s = "«!s»"\nlongueurs = []\nn = 1\n# À compléter\n\nprint(longueurs)', min=8, format='La liste affichée, avec ou sans les crochets', donnees=bande,
                     erreurs=[('import itertools\nprint([len(list(g)) for k, g in itertools.groupby("«!s»")][:-1])', 'Il manque la dernière suite : ajoutez-la après la boucle.')],
                     apres='C’est le codage RLE, longtemps utilisé par les télécopieurs. Il est sans perte : on retrouve exactement l’image de départ.'),
            question('q12', '★ Casser le code', '''<p>Un message a été chiffré en décalant toutes les lettres du même nombre de places (les espaces sont restées). On ignore le décalage, mais en français la lettre la plus fréquente est presque toujours le <b>e</b>.</p>
<p>Trouvez la lettre la plus fréquente du message, déduisez-en le décalage, et affichez les <b>deux premiers mots</b> du message déchiffré.</p>''',
                     'message = "«!m»"\n\nmeilleure = "a"\nfor k in range(26):\n    c = chr(97 + k)\n    if message.count(c) > message.count(meilleure):\n        meilleure = c\ndecalage = ord(meilleure) - ord("e")\n\nclair = ""\nfor c in message:\n    if c == " ":\n        clair = clair + c\n    else:\n        clair = clair + chr(97 + (ord(c) - 97 - decalage) % 26)\nmots = clair.split(" ")\nprint(mots[0], mots[1])',
                     ['Trois étapes : compter chaque lettre, calculer le décalage, déchiffrer. `message.count(c)` compte un caractère.', 'Si la lettre la plus fréquente est x, le décalage est `ord("x") - ord("e")`. Pour déchiffrer, reculez d’autant, avec `% 26`.', 'Erreur classique : déchiffrer aussi les espaces. Recopiez-les sans les changer.'],
                     depart='message = "«!m»"\n\n# 1. la lettre la plus fréquente\n\n# 2. le décalage\n\n# 3. le message en clair\n', min=10, format='Deux mots, séparés par une espace', donnees=cesar,
                     erreurs=[('print(*"«!m»".split(" ")[:2])', 'Le message n’est pas déchiffré.')],
                     apres='L’<b>analyse des fréquences</b> date du IX<sup>e</sup> siècle. C’est elle qui a rendu inutilisables tous les codes où chaque lettre est toujours remplacée par la même.'),
        ]),
    ],
    cours=[
        cours('tranche', 'Découper un texte', '''<table><thead><tr><th>Écriture</th><th>Résultat avec `t = "LICORNE"`</th></tr></thead><tbody><tr><td>`t[0:3]`</td><td>LIC</td></tr><tr><td>`t[3:]`</td><td>ORNE</td></tr><tr><td>`t[:2]`</td><td>LI</td></tr><tr><td>`t[-1]`</td><td>E</td></tr></tbody></table><p>Par paquets de n : `for i in range(0, len(t), n):`, puis `t[i:i+n]`.</p><div class="retain"><b>À retenir.</b> Le début est compris, la fin ne l’est pas.</div>'''),
        cours('car', 'Coder les caractères', '''<table><thead><tr><th>Caractère</th><th>`ord`</th></tr></thead><tbody><tr><td>espace</td><td>32</td></tr><tr><td>0 à 9</td><td>48 à 57</td></tr><tr><td>A à Z</td><td>65 à 90</td></tr><tr><td>a à z</td><td>97 à 122</td></tr><tr><td>é</td><td>233</td></tr></tbody></table><ul><li><b>ASCII</b> : 128 caractères, sans accent, 1 octet chacun.</li><li><b>Unicode</b> donne un numéro à tous les caractères du monde, émojis compris.</li><li><b>UTF-8</b> écrit ces numéros sur 1 à 4 octets. C’est le codage du Web.</li></ul>'''),
        cours('couleurs', 'Coder les couleurs', '''<p>Une couleur `#RRVVBB` contient trois octets : rouge, vert, bleu, chacun de 00 à FF (0 à 255).</p><ul><li>`#000000` : noir ; `#FFFFFF` : blanc ; `#FF0000` : rouge.</li><li>Trois valeurs égales donnent un gris.</li><li>`int("7F", 16)` lit l’hexadécimal, `f"{127:02X}"` l’écrit.</li></ul>'''),
        cours('sens', 'Les bits n’ont pas de sens tout seuls', '''<p>L’octet `01001101` peut représenter le nombre 77, la lettre M ou une nuance de gris foncé. C’est le <b>format</b> du fichier qui dit comment le lire.</p><div class="retain"><b>À retenir.</b> Coder, c’est se mettre d’accord sur une façon de lire les bits.</div>'''),
        cours('plus', '★ Pour aller plus loin', '''<div class="plus"><p>Notions non exigibles en seconde.</p></div><ul><li>Opérateurs sur les bits : `&`, `|`, `^`, `>>`, `<<`.</li><li>Masque : `n & 255` garde les 8 bits de droite.</li><li>Compression sans perte : RLE note la longueur des suites.</li><li>Un décalage fixe (code de César) se casse par l’analyse des fréquences.</li></ul>'''),
    ],
    quiz=[
        quiz('Avec `t = "TRESOR"`, que vaut `t[1:4]` ?', ['TRE', 'RES', 'RESO', 'TRES'], 1, 'Indices 1, 2 et 3 : R, E, S.'),
        quiz('Combien de caractères contient `t[5:9]` si le texte est assez long ?', ['3', '4', '5', '9'], 1, '9 − 5 = 4.'),
        quiz('`ord("A")` vaut 65. Que vaut `chr(67)` ?', ['"B"', '"C"', '"67"', '"c"'], 1, 'A : 65, B : 66, C : 67.'),
        quiz('Que représente `#00FF00` ?', ['Du rouge', 'Du vert', 'Du bleu', 'Du blanc'], 1, 'Seule la composante du milieu, le vert, est au maximum.'),
        quiz('Combien d’octets faut-il pour une couleur `#RRVVBB` ?', ['1', '2', '3', '6'], 2, 'Un octet par composante.'),
        quiz('En UTF-8, combien d’octets pèse le mot « été » ?', ['3', '4', '5', '6'], 2, 'Deux é de 2 octets, et un t de 1 octet.'),
        quiz('Quels nombres parcourt `range(0, 20, 8)` ?', ['0, 8, 16', '0, 8, 16, 24', '8, 16', '0 à 19'], 0, 'On avance de 8 en 8, sans atteindre 20.'),
        quiz('Un même octet peut-il représenter une lettre et un nombre ?', ['Oui, selon la façon de le lire', 'Non, jamais', 'Seulement en hexadécimal', 'Seulement s’il est pair'], 0, 'C’est le format qui donne un sens aux bits.'),
        quiz('★ Que vaut `(n ^ 50) ^ 50` ?', ['0', '50', 'n', '2 × n'], 2, 'Appliquer deux fois le même XOR annule l’opération.'),
    ])
