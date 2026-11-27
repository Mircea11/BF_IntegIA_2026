# Cheat sheet · Sommaire

[[13a Cheat sheet - LCEL et JSON]] →

> [!abstract] Le code exact, dans l’ordre du parcours
> Chaque morceau de code vient **tel quel** des notebooks corrigés et du kit. La même cheat sheet existe en PDF : `00_COMMENCER_ICI/Cheat_sheet_Parcours_PEFT.pdf`.

## Comment utiliser cette cheat sheet

**À quoi elle sert.** À retrouver en dix secondes le **code exact** de chaque étape du parcours, dans l’ordre où vous l’avez écrit, avec la carte mentale qui l’accompagne.

**Comment s’en servir.**
- Pendant les séries à l’aveugle : **non**, on n’y touche pas.
- Après une série ratée : cherchez la page, comparez, puis refaites la série.
- Pendant le projet final et le TFF : c’est votre aide-mémoire.

**Chaque morceau de code est copié tel quel du notebook corrigé** (ou du notebook du kit), avec le nom de la cellule d’origine. Si une variable (`MESSAGES`, `llm`…) vous manque, elle est définie plus haut dans le même notebook.

| Note | Contenu | Quand |
|---|---|---|
| 13a | LCEL et JSON : chaîne, pas à pas, parser, pièges, mesure | Capsule 1 |
| 13b | RAG : embeddings, Chroma, retriever, chaîne, RAG à réparer | Capsule 2 |
| 13c | Exemples, schéma Pydantic, mesure, `ChatOpenAI` | Capsule 3 |
| 13d | LoRA et QLoRA : configuration, 4 bits, sauver et fusionner, recette Unsloth | Capsule 4 |
| 13e | Entraîner : charger, ligne de base, LoRA, entraînement, courbe | Notebooks 01 et 02 |
| 13f | Évaluer, livrer, servir avec vLLM | Notebooks 03 et 04 |
| 13g | Aide-mémoire : réglages, choisir la technique, erreurs classiques | Toujours |

**Cinq phrases à retenir**
1. Le RAG apporte des **connaissances**, le fine-tuning apporte un **comportement**.
2. LoRA gèle le modèle et entraîne de petites matrices à côté : environ **1 %** des paramètres.
3. QLoRA fait la même chose sur un modèle en **4 bits** : un GPU gratuit suffit.
4. Les **données** font le modèle : la qualité avant la quantité, et le jeu de test reste séparé.
5. Un adaptateur se sert avec **vLLM** comme n’importe quel modèle, via une API OpenAI.

**Trois réflexes pour tout le parcours**
1. **Mesurer avant de changer**, et ne changer qu’un réglage à la fois.
2. **Rien ne sort sans contrôle** : le schéma valide, un humain rattrape le reste.
3. **Chercher dans la documentation officielle** avant de demander, et noter la version.

## Les notes

- [[13a Cheat sheet - LCEL et JSON]]
- [[13b Cheat sheet - RAG]]
- [[13c Cheat sheet - Exemples, Pydantic, mesure]]
- [[13d Cheat sheet - LoRA et QLoRA]]
- [[13e Cheat sheet - Entraîner (notebooks 01 et 02)]]
- [[13f Cheat sheet - Évaluer et servir (notebooks 03 et 04)]]
- [[13g Cheat sheet - Aide-mémoire]]

[[13a Cheat sheet - LCEL et JSON]] →
