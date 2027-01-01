"""Briques pour écrire un TP.

Un TP est un dictionnaire TP (voir tp_python_1_harry_potter.py) composé de parties, elles-mêmes composées de blocs :
  lecon(titre, html, code)   un rappel de cours court, avec un exemple
  question(...)              une question ; l'élève saisit un résultat

question :
  id         identifiant unique dans le TP (q1, q2…)
  mode       'code' : on programme dans Basthon ; 'tete' : on prédit le résultat sans exécuter
  texte      énoncé (HTML) ; `code` entre accents graves
  depart     code de départ ouvert dans Basthon
  solution   corrigé complet ; sa dernière ligne affichée est LA réponse attendue
  donnees    fonction(r) -> dict : valeurs propres à chaque poste (r : random.Random)
             la clé 'cas' (liste de dict) demande plusieurs essais ; la réponse est alors la suite des résultats
  indices    3 indices, du plus général au plus précis
  erreurs    [(code faux, explication)] : la page reconnaît la réponse fausse correspondante
  apres      ce qu'il faut retenir, affiché après la question
Dans les textes et les codes : «x» est remplacé par la valeur (écriture Python dans un code), «!x» par le texte brut.
"""

def lecon(titre, html, code=None, resultat=None):
    return {'genre': 'lecon', 't': titre, 'x': html, 'c': code, 'r': resultat}

def question(id, titre, texte, solution, indices, depart=None, donnees=None, erreurs=(), apres='', mode='code', min=5, bug=False, direct=False, format=''):
    s = lambda c: c and c.strip('\n')
    return dict(genre='question', id=id, titre=titre, texte=texte.strip(), solution=s(solution), indices=indices, depart=s(depart), donnees=donnees,
                erreurs=[(s(c), t) for c, t in erreurs], apres=apres, mode=mode, min=min, bug=bug, direct=direct, format=format)

def quiz(q, options, bonne, pourquoi):
    """bonne : indice de la bonne réponse dans la liste"""
    return {'q': q, 'o': options, 'a': bonne, 'w': pourquoi}

def cours(id, t, h):
    return {'id': id, 't': t, 'h': h.strip()}

def ciel(c1, c2, id='ciel'):
    return f'<defs><linearGradient id="{id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="960" height="170" fill="url(#{id})"/>'
