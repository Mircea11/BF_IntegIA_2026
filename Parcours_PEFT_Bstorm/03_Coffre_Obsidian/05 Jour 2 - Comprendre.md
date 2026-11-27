# Jour 2 · Comprendre

*LoRA et QLoRA, puis vos premiers entraînements sur Colab*

⏱ Durée de travail estimée : ≈ 6 h 40 · tableau de bord : [[01 Kanban du parcours]] · liste à cocher : [[03 Checklist du parcours]]

## E9 · Échauffement

⏱ 15 min

> [!example] 📂 Ce que vous ouvrez
> - Rien à ouvrir au début : feuille blanche ou cellule vide
> - Puis : **`Entrainement_aveugle.ipynb`**, section « 🎲 le tirage au sort », en fin de notebook

**Objectif.** Vérifier ce qui reste le lendemain.

**Ce qu’on fait**
- [ ] Sans rien ouvrir : écrivez la chaîne LCEL → JSON complète, puis la chaîne RAG complète
- [ ] Comparez avec [[Fiche Capsule 1 - LCEL et JSON]] et [[Fiche Capsule 2 - RAG]] (ou les corrigés) et corrigez en rouge
- [ ] Faites le **tirage au sort** : cinq séries tirées parmi celles que vous n’avez pas encore réussies

**Résultat concret.** Les deux chaînes écrites de mémoire, puis corrigées.

**Document à garder.** Dans le journal : ce qui manquait.

**Ressources.** `01_Ressources/Entrainement_a_l_aveugle/Entrainement_aveugle.ipynb`

## E10 · Capsule 4 · LoRA et QLoRA

⏱ 90 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Capsule4_LoRA_QLoRA/` → notebook **`Capsule4_LoRA_QLoRA_guide.ipynb`**
> - Ce notebook tourne **sans GPU**, sur un petit modèle jouet. Il faut `torch transformers peft` (≈ 2 Go, une seule fois)

**Objectif.** Comprendre ce que font `r`, `lora_alpha`, `target_modules` et `load_in_4bit`, et écrire la recette Unsloth sans se tromper de nom de réglage.

**Ce qu’on fait**
- [ ] **Carte mentale (2 min)** : ouvrez le fichier [[Capsule4_LoRA_QLoRA_carte_mentale.png]] et regardez-la en entier
- [ ] **Vidéo** : lancez [[Capsule4_LoRA_QLoRA_video_sans_son.mp4]] (sans son : tout est écrit à l’écran). Elle s’arrête 3 fois : ce sont les **⏸ PAUSE 1, 2, 3**
- [ ] **Notebook** : ouvrez `Capsule4_LoRA_QLoRA_guide.ipynb` dans Jupyter (voir [[11 Guide pratique - installer et ouvrir#4 · Ouvrir un notebook|le guide pratique, partie 4]]). À chaque pause, trouvez la section « ⏸ PAUSE n » et complétez la cellule d’exercice
- [ ] Ouvrez les **indices 1, 2, 3 dans l’ordre**, seulement si vous êtes bloqués, puis exécutez la cellule de vérification (✅ ou ❌)
- [ ] Finissez par la section **« Test de sortie »** : sans regarder le notebook
- [ ] Section « Le pont vers les notebooks PEFT » : relisez-la, c’est la suite de votre journée

**Résultat concret.** 3 ✅ ; vous savez dire ce que contrôlent `r`, `lora_alpha`, `target_modules` et `load_in_4bit`.

**Document à garder.** [[Fiche Capsule 4 - LoRA et QLoRA]] complétée avec vos mots.

**Ressources.** `01_Ressources/Capsule4_LoRA_QLoRA/Capsule4_LoRA_QLoRA_guide.ipynb` · [[Capsule4_LoRA_QLoRA_carte_mentale.png]] · [[Capsule4_LoRA_QLoRA_video_sans_son.mp4]] · [[Capsule4_LoRA_QLoRA_presentation.pdf]]

## E11 · Séries à l’aveugle · LoRA et QLoRA

⏱ 40 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Entrainement_a_l_aveugle/` → notebook **`Entrainement_aveugle_LoRA.ipynb`**

**Objectif.** Que la recette LoRA / QLoRA / Unsloth devienne un réflexe.

**Ce qu’on fait**
- [ ] Ouvrez `Entrainement_aveugle_LoRA.ipynb` et exécutez la **« Cellule 0 »**
- [ ] Faites **L1 à L10**, une cellule à la fois (🔧 = code à corriger, 🧩 = à remettre en ordre)

**Résultat concret.** Les dix séries affichent ✅, ou sont rangées dans « À refaire demain ».

**Document à garder.** Les cartes déplacées dans [[02 Kanban des séries]].

**Ressources.** `01_Ressources/Entrainement_a_l_aveugle/Entrainement_aveugle_LoRA.ipynb`

## E12 · Chasse à la documentation · D1 à D4

⏱ 60 min

> [!example] 📂 Ce que vous ouvrez
> - Note [[07 Chasse à la documentation]] (quêtes D1 à D4) ou PDF du guide, page « La chasse à la documentation »
> - Sites : documentation Hugging Face PEFT, papiers arXiv LoRA et QLoRA

**Objectif.** Trouver soi-même la réponse dans la source officielle.

**Ce qu’on fait**
- [ ] Pour chaque quête : trouvez la réponse dans la **source officielle**, pas dans un résumé
- [ ] Recopiez le [[Modèle - Fiche de recherche]] et remplissez : réponse en une phrase, lien exact, version ou date, impact sur TicketBot
- [ ] Ouvrez le corrigé (`02_Corriges_a_ouvrir_apres_avoir_essaye/Chasse_a_la_documentation_reponses.md`) **seulement après** avoir répondu

**Résultat concret.** Quatre fiches de recherche complètes : réponse, lien, version, impact.

**Document à garder.** [[07 Chasse à la documentation]], questions D1 à D4 remplies.

**Ressources.** `02_Corriges_a_ouvrir_apres_avoir_essaye/Chasse_a_la_documentation_reponses.md`

## E13 · Colab : préparer le GPU

⏱ 30 min

> [!example] 📂 Ce que vous ouvrez
> - Site **colab.research.google.com** (compte Google)
> - Fichiers à envoyer plus tard : dossier `01_Ressources/Kit_PEFT/donnees/` → `tickets_train.jsonl` et `tickets_test.jsonl`

**Objectif.** Savoir tout de suite si vous avez un GPU, et avoir les fichiers prêts.

**Ce qu’on fait**
- [ ] Ouvrez Colab, créez un notebook, puis menu *Exécution > Modifier le type d’exécution* > **T4 GPU**
- [ ] Dans une cellule : `!nvidia-smi` doit afficher une carte (T4). Un GPU gratuit n’est pas toujours disponible : sans GPU, voir le [[10 Si ça casse]]
- [ ] Repérez où sont `tickets_train.jsonl` et `tickets_test.jsonl` : vous allez les glisser dans le panneau **Fichiers** de Colab (icône dossier, à gauche)

**Résultat concret.** Un GPU T4 attribué (ou un plan B décidé) et les deux fichiers de données repérés.

**Document à garder.** Journal : modèle de GPU obtenu, heure de début.

**Ressources.** `01_Ressources/Kit_PEFT/donnees/tickets_train.jsonl` · `01_Ressources/Kit_PEFT/donnees/tickets_test.jsonl`

## E14 · Notebook 01 · Charger et mesurer

⏱ 70 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Kit_PEFT/notebooks/` → **`01_charger_et_tester.ipynb`**
> - Dans Colab : *Fichier > Importer un notebook > Importer* → choisissez ce fichier

**Objectif.** Charger un modèle en 4 bits, comprendre tokens et chat template, mesurer la ligne de base.

**Ce qu’on fait**
- [ ] Importez `01_charger_et_tester.ipynb` dans Colab et exécutez-le cellule par cellule (**Maj + Entrée**)
- [ ] Glissez `tickets_train.jsonl` et `tickets_test.jsonl` dans le panneau Fichiers quand le notebook le demande
- [ ] Notez la mémoire GPU utilisée, le nombre de tokens d’une phrase, la forme du chat template
- [ ] Mesurez la ligne de base sur 30 tickets, puis tentez l’exercice « faire mieux sans entraîner »
- [ ] Mini-quête [[07 Chasse à la documentation#D6 · bitsandbytes et NF4|D6]] (10 min)

**Résultat concret.** Une ligne de base chiffrée sur 30 tickets, recopiée dans le journal.

**Document à garder.** Journal : score de départ (JSON valide, catégorie, priorité, action).

**Ressources.** `01_Ressources/Kit_PEFT/notebooks/01_charger_et_tester.ipynb`

## E15 · Notebook 02 · Entraîner avec LoRA

⏱ 95 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Kit_PEFT/notebooks/` → **`02_entrainer_lora.ipynb`**

**Objectif.** Entraîner TicketBot avec LoRA (QLoRA) et lire ce qui se passe.

**Ce qu’on fait**
- [ ] Importez `02_entrainer_lora.ipynb` dans Colab ; chargez le modèle, ajoutez les adaptateurs LoRA (`r`, `lora_alpha`, `target_modules`)
- [ ] Envoyez les fichiers de données, configurez l’entraînement, lancez-le (3 à 6 minutes sur T4)
- [ ] Lisez la courbe de perte, comparez avant / après sur un même ticket
- [ ] **Téléchargez `lora_ticketbot.zip`** (dernière cellule de sauvegarde) : sans lui, vous devrez tout refaire
- [ ] Exercice « un seul réglage à la fois » : un réglage, une ligne dans le tableau
- [ ] Mini-quêtes [[07 Chasse à la documentation#D5 · Unsloth et les hyperparamètres|D5]] et [[07 Chasse à la documentation#D7 · TRL et le format des données|D7]] (20 min)

**Résultat concret.** `lora_ticketbot.zip` téléchargé sur votre poste, une courbe de perte, un avant / après et une ligne d’expérience.

**Document à garder.** Journal : durée d’entraînement, perte finale, réglage testé et effet observé.

**Ressources.** `01_Ressources/Kit_PEFT/notebooks/02_entrainer_lora.ipynb`
