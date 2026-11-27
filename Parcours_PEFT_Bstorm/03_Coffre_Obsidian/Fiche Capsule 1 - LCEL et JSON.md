# Fiche · Capsule 1 - LCEL et JSON

*Chaîne LCEL et sortie JSON : le TicketBot v1.*

Notebook : `01_Ressources/Capsule1_LCEL_JSON/Capsule1_LCEL_JSON_guide.ipynb` · [[Capsule1_LCEL_JSON_carte_mentale.png]]

## En une phrase
(Ce que fait cette capsule, avec vos mots.)
Construire une chaîne LCEL pour transformer un message utilisateur en texte ou en données structurées exploitables.
## Mon schéma
(Dessinez ou décrivez la chaîne, de l’entrée à la sortie.)
`Message → Prompt → LLM → Parser → Résultat`
- `.invoke()` : traitement d'un message.
    
- `.batch()` : traitement de plusieurs messages.
## Ce que je sais refaire de mémoire
- [x] Écrire `prompt | llm | parser` sans regarder
- [ ] Brancher `ChatOllama` sur `gemma3:4b` (port 11434)
- [ ] Utiliser `JsonOutputParser` et `.partial` pour les instructions de format
- [ ] Sauvegarder une ligne de base (`ligne_de_base.json`)

## Les pièges que j’ai rencontrés
- Appeler `.invoke()` avant de définir la chaîne.
    
- Écraser le dictionnaire `fiche` par la liste `fiches`.
    
- Confondre le nombre de clés d'un dictionnaire avec le nombre de messages traités.
    
- Confondre la conversion JSON avec la validation de son contenu.

## Mes questions flash
1. Quel est le rôle du prompt, du modèle, du parser ?
   - Ma réponse : Le prompt prépare les instructions, le modèle génère la réponse, le parser la transforme en données exploitables.
1. Que fait le symbole `|` ?
   - Ma réponse : Il transmet la sortie d'un composant à l'entrée du suivant.
1. Quelle est la clé du dictionnaire passé à `invoke` ?
   - Ma réponse : `message`, correspondant à la variable `{message}` du prompt.
1. Quel parser pour obtenir un dict, et quelles deux autres pièces faut-il ajouter ?
   - Ma réponse : - `JsonOutputParser()`.
    
- `{format_instructions}` dans le prompt.
    
- `.partial(format_instructions=parser_json.get_format_instructions())`.
1. Que se passe-t-il si on écrit `llm | prompt | parser` ?
   - Ma réponse : L'ordre logique est incorrect : le modèle reçoit l'entrée avant sa préparation par le prompt. Cela peut provoquer une erreur de type ou de format.

Retour : [[00 Accueil]]
