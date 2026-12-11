# Jour 1 · Réactiver

*LangChain, RAG, exemples et schéma : tout ce que vous avez déjà vu, remis en réflexe*

⏱ Durée de travail estimée : ≈ 6 h 50 (journée dense) · tableau de bord : [[01 Kanban du parcours]] · liste à cocher : [[03 Checklist du parcours]]

## E1 · Préparer le terrain

⏱ 30 min

> [!example] 📂 Ce que vous ouvrez
> - Tout commence par le **Guide pratique** (note [[11 Guide pratique - installer et ouvrir]] ou PDF `00_COMMENCER_ICI/Guide_etudiant_Parcours_PEFT.pdf`, parties 1 à 5)

**Objectif.** Un poste prêt, un coffre Obsidian ouvert, un journal en route.

**Ce qu’on fait**
- [x] Dézippez le dossier et rangez-le dans un chemin court, par exemple `C:\Parcours_PEFT_Bstorm`
- [x] Installez **Ollama** puis le modèle : `ollama pull gemma3:4b` (guide pratique, partie 1)
- [x] Installez **Python** et les bibliothèques (guide pratique, partie 2)
- [x] Lancez **Jupyter** depuis le dossier `01_Ressources` (guide pratique, partie 3)
- [x] Ouvrez `Capsule1_LCEL_JSON_guide.ipynb` et exécutez la cellule **« 0. Mise en place »** : elle doit afficher « Ollama répond »
- [x] Ouvrez le coffre **Obsidian** et **activez l’extension Kanban** (guide pratique, partie 5), vérifiez que la note `01 Kanban du parcours` s’affiche en colonnes, puis écrivez votre première entrée dans le [[08 Journal de bord]]

**Résultat concret.** La cellule « Mise en place » de la capsule 1 affiche « Ollama répond » avec `gemma3:4b` dans la liste des modèles.

**Document à garder.** Première entrée du [[08 Journal de bord]] : machine, versions, ce qui a coincé.

## E2 · Capsule 1 · LCEL et JSON

⏱ 75 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Capsule1_LCEL_JSON/` → notebook **`Capsule1_LCEL_JSON_guide.ipynb`**

**Objectif.** Construire une chaîne `prompt | llm | parser` et obtenir une fiche JSON exploitable.

**Ce qu’on fait**
- [ ] **Carte mentale (2 min)** : ouvrez le fichier [[Capsule1_LCEL_JSON_carte_mentale.png]] et regardez-la en entier
- [ ] **Vidéo** : lancez [[Capsule1_LCEL_JSON_video_sans_son.mp4]] (sans son : tout est écrit à l’écran). Elle s’arrête 3 fois : ce sont les **⏸ PAUSE 1, 2, 3**
- [ ] **Notebook** : ouvrez `Capsule1_LCEL_JSON_guide.ipynb` dans Jupyter (voir [[11 Guide pratique - installer et ouvrir#4 · Ouvrir un notebook|le guide pratique, partie 4]]). À chaque pause, trouvez la section « ⏸ PAUSE n » et complétez la cellule d’exercice
- [ ] Ouvrez les **indices 1, 2, 3 dans l’ordre**, seulement si vous êtes bloqués, puis exécutez la cellule de vérification (✅ ou ❌)
- [ ] Finissez par la section **« Test de sortie »** : sans regarder le notebook
- [ ] Notez les **5 questions flash** de la fin du notebook : vous les refaites demain matin

**Résultat concret.** Les 3 cellules de pause affichent ✅ et `ligne_de_base.json` est sauvegardé (votre score de départ).

**Document à garder.** [[Fiche Capsule 1 - LCEL et JSON]] complétée, avec votre propre schéma de la chaîne.

**Ressources.** `01_Ressources/Capsule1_LCEL_JSON/Capsule1_LCEL_JSON_guide.ipynb` · [[Capsule1_LCEL_JSON_carte_mentale.png]] · [[Capsule1_LCEL_JSON_video_sans_son.mp4]] · [[Capsule1_LCEL_JSON_presentation.pdf]]

## E3 · Séries à l’aveugle · capsule 1

⏱ 20 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Entrainement_a_l_aveugle/` → notebook **`Entrainement_aveugle.ipynb`**

**Objectif.** Que la syntaxe LCEL devienne un réflexe.

**Ce qu’on fait**
- [x] Ouvrez `Entrainement_aveugle.ipynb` et exécutez la **« Cellule 0 »** (elle prépare le faux modèle et les contrôles)
- [x] Faites **A1, A3, A7 et A9** (les séries ⭐), une cellule à la fois (**Maj + Entrée**), sans « Tout exécuter »
- [x] Règle d’or : ni capsule ni corrigé ouverts pendant une série ; bloqué plus de 2 minutes → regardez la carte mentale
- [x] Une série réussie : cochez-la dans [[02 Kanban des séries]] ; une série ratée : rangez-la dans « À refaire demain »

**Résultat concret.** Les quatre séries ⭐ affichent ✅, ou sont rangées dans « À refaire demain » du Kanban.

**Document à garder.** Les cartes déplacées dans [[02 Kanban des séries]].

**Ressources.** `01_Ressources/Entrainement_a_l_aveugle/Entrainement_aveugle.ipynb`

## E4 · Capsule 2 · RAG

⏱ 90 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Capsule2_RAG/` → notebook **`Capsule2_RAG_guide.ipynb`**
> - La première exécution télécharge le modèle d’embeddings (≈ 90 Mo) : c’est normal si c’est lent

**Objectif.** Construire un assistant qui répond à partir de documents… et qui sait dire « Je ne sais pas. »

**Ce qu’on fait**
- [x] **Carte mentale (2 min)** : ouvrez le fichier [[Capsule2_RAG_carte_mentale.png]] et regardez-la en entier
- [x] **Vidéo** : lancez [[Capsule2_RAG_video_sans_son.mp4]] (sans son : tout est écrit à l’écran). Elle s’arrête 3 fois : ce sont les **⏸ PAUSE 1, 2, 3**
- [x] **Notebook** : ouvrez `Capsule2_RAG_guide.ipynb` dans Jupyter (voir [[11 Guide pratique - installer et ouvrir#4 · Ouvrir un notebook|le guide pratique, partie 4]]). À chaque pause, trouvez la section « ⏸ PAUSE n » et complétez la cellule d’exercice
- [x] Ouvrez les **indices 1, 2, 3 dans l’ordre**, seulement si vous êtes bloqués, puis exécutez la cellule de vérification (✅ ou ❌)
- [x] Finissez par la section **« Test de sortie »** : sans regarder le notebook
- [x] Section « Répare le RAG cassé » : la chaîne contient **trois bugs** à trouver puis à corriger

**Résultat concret.** 3 ✅ et un RAG qui répond à partir des fiches, et qui refuse de répondre quand l’information n’y est pas.

**Document à garder.** [[Fiche Capsule 2 - RAG]] : notez ce qui était cassé dans le RAG à réparer, et pourquoi.

**Ressources.** `01_Ressources/Capsule2_RAG/Capsule2_RAG_guide.ipynb` · [[Capsule2_RAG_carte_mentale.png]] · [[Capsule2_RAG_video_sans_son.mp4]] · [[Capsule2_RAG_presentation.pdf]]

## E5 · Séries à l’aveugle · capsule 2

⏱ 20 min

> [!example] 📂 Ce que vous ouvrez
> - Même notebook : **`Entrainement_aveugle.ipynb`** (dossier `01_Ressources/Entrainement_a_l_aveugle/`)

**Objectif.** Que Chroma, le retriever et la chaîne RAG deviennent un réflexe.

**Ce qu’on fait**
- [ ] Dans `Entrainement_aveugle.ipynb`, faites **B7, B8 et B10** (les séries ⭐)
- [ ] Même règle : ni capsule ni corrigé pendant la série
- [ ] Une série qui résiste reste dans « En cours » jusqu’à demain

**Résultat concret.** Les trois séries ⭐ affichent ✅, ou sont rangées dans « À refaire demain ».

**Document à garder.** Les cartes déplacées dans [[02 Kanban des séries]].

**Ressources.** `01_Ressources/Entrainement_a_l_aveugle/Entrainement_aveugle.ipynb`

## E6 · Capsule 3 · Exemples, schéma, mesure

⏱ 105 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Capsule3_FewShot_Pydantic/` → notebook **`Capsule3_FewShot_Pydantic_guide.ipynb`**
> - **Ollama doit tourner** avant de commencer (`ollama list`)

**Objectif.** Rendre TicketBot fiable et mesurable, et brancher un moteur interchangeable (`ChatOpenAI` + `base_url`).

**Ce qu’on fait**
- [ ] **Carte mentale (2 min)** : ouvrez le fichier [[Capsule3_FewShot_Pydantic_carte_mentale.png]] et regardez-la en entier
- [ ] **Vidéo** : lancez [[Capsule3_FewShot_Pydantic_video_sans_son.mp4]] (sans son : tout est écrit à l’écran). Elle s’arrête 3 fois : ce sont les **⏸ PAUSE 1, 2, 3**
- [ ] **Notebook** : ouvrez `Capsule3_FewShot_Pydantic_guide.ipynb` dans Jupyter (voir [[11 Guide pratique - installer et ouvrir#4 · Ouvrir un notebook|le guide pratique, partie 4]]). À chaque pause, trouvez la section « ⏸ PAUSE n » et complétez la cellule d’exercice
- [ ] Ouvrez les **indices 1, 2, 3 dans l’ordre**, seulement si vous êtes bloqués, puis exécutez la cellule de vérification (✅ ou ❌)
- [ ] Finissez par la section **« Test de sortie »** : sans regarder le notebook
- [ ] Lisez le tableau de scores (prompt simple, few-shot, Pydantic) : c’est votre première **mesure** sérieuse
- [ ] Section « Les quatre pièges de `ChatOpenAI` » : exécutez-la, lisez chaque erreur

**Résultat concret.** 3 ✅, le tableau de scores (`scores_capsule3.json`) et un `ChatOpenAI` qui répond via Ollama (`http://localhost:11434/v1`).

**Document à garder.** [[Fiche Capsule 3 - Few-shot Pydantic mesure]] et le tableau de scores recopié dans le journal.

**Ressources.** `01_Ressources/Capsule3_FewShot_Pydantic/Capsule3_FewShot_Pydantic_guide.ipynb` · [[Capsule3_FewShot_Pydantic_carte_mentale.png]] · [[Capsule3_FewShot_Pydantic_video_sans_son.mp4]] · [[Capsule3_FewShot_Pydantic_presentation.pdf]]

## E7 · Séries à l’aveugle · capsule 3 et mélange

⏱ 30 min

> [!example] 📂 Ce que vous ouvrez
> - Même notebook : **`Entrainement_aveugle.ipynb`**

**Objectif.** Réflexes few-shot, Pydantic, `ChatOpenAI`, et mélange des trois capsules.

**Ce qu’on fait**
- [ ] Dans `Entrainement_aveugle.ipynb`, faites **C4, C6, C9, C10**, puis **M3 et M5** (séries de mélange)

**Résultat concret.** Les six séries ⭐ affichent ✅, ou sont rangées dans « À refaire demain ».

**Document à garder.** Les cartes déplacées dans [[02 Kanban des séries]].

**Ressources.** `01_Ressources/Entrainement_a_l_aveugle/Entrainement_aveugle.ipynb`

## E8 · Quiz 1 et bilan du jour 1

⏱ 40 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Quiz/` → double-cliquez **`Quiz1_LangChain_RAG_capsules_1_2.html`** (il s’ouvre dans le navigateur)

**Objectif.** Mesurer ce qui tient, repérer ce qui ne tient pas encore.

**Ce qu’on fait**
- [ ] Dans le quiz : choisissez la capsule 1, une série de 10 à 30 questions, puis recommencez avec la capsule 2 (mélange de rétention et de compréhension)
- [ ] Répondez sans chercher ; « Je ne sais pas » est une réponse honnête
- [ ] Cliquez sur **⏹ Stop** à n’importe quel moment : le bilan donne votre score et les questions ratées avec les bonnes réponses
- [ ] Refaites **de mémoire** les questions flash des capsules 1, 2 puis 3 (en fin de chaque notebook)
- [ ] Écrivez le bilan du jour dans le journal

**Résultat concret.** Deux scores notés et trois points faibles identifiés.

**Document à garder.** Entrée « Jour 1 » du [[08 Journal de bord]] : scores et 3 points à revoir.

**Ressources.** `01_Ressources/Quiz/Quiz1_LangChain_RAG_capsules_1_2.html`
