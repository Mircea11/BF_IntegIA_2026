---
tags: [parcours, checklist]
cssclasses: [checklist]
---

# Checklist du parcours

> [!abstract] Mode d’emploi (30 secondes)
> 1. Cette note est une **liste de cases**. **Cliquez sur une case** ☐ : elle devient ☑ et Obsidian l’enregistre tout seul.
> 2. **Cochez seulement ce que vous pouvez montrer** : un ✅ dans un notebook, un score noté dans le journal, un fichier rangé.
> 3. Cliquez sur le **titre bleu** d’une étape pour arriver à ses consignes. Le tableau en colonnes, c’est le [[01 Kanban du parcours]] : même parcours, autre présentation.
> 4. Mode d’emploi complet : [[11 Guide pratique - installer et ouvrir#10 · Utiliser la checklist|guide pratique, partie 10]].

## Jour 1 · Réactiver

*LangChain, RAG, exemples et schéma : tout ce que vous avez déjà vu, remis en réflexe · ⏱ ≈ 6 h 50 (journée dense)*

- [x] **[[04 Jour 1 - Réactiver#E1 · Préparer le terrain|E1 · Préparer le terrain]]** · ⏱ 30 min
    - [x] Résultat atteint : La cellule « Mise en place » de la capsule 1 affiche « Ollama répond » avec `gemma3:4b` dans la liste des modèles.
    - [x] Gardé : Première entrée du [[08 Journal de bord]] : machine, versions, ce qui a coincé.
- [x] **[[04 Jour 1 - Réactiver#E2 · Capsule 1 · LCEL et JSON|E2 · Capsule 1 · LCEL et JSON]]** · ⏱ 75 min
    - [x] Résultat atteint : Les 3 cellules de pause affichent ✅ et `ligne_de_base.json` est sauvegardé (votre score de départ).
    - [x] Gardé : [[Fiche Capsule 1 - LCEL et JSON]] complétée, avec votre propre schéma de la chaîne.
- [ ] **[[04 Jour 1 - Réactiver#E3 · Séries à l’aveugle · capsule 1|E3 · Séries à l’aveugle · capsule 1]]** · ⏱ 20 min
    - [ ] Résultat atteint : Les quatre séries ⭐ affichent ✅, ou sont rangées dans « À refaire demain » du Kanban.
    - [ ] Gardé : Les cartes déplacées dans [[02 Kanban des séries]].
- [ ] **[[04 Jour 1 - Réactiver#E4 · Capsule 2 · RAG|E4 · Capsule 2 · RAG]]** · ⏱ 90 min
    - [ ] Résultat atteint : 3 ✅ et un RAG qui répond à partir des fiches, et qui refuse de répondre quand l’information n’y est pas.
    - [ ] Gardé : [[Fiche Capsule 2 - RAG]] : notez ce qui était cassé dans le RAG à réparer, et pourquoi.
- [ ] **[[04 Jour 1 - Réactiver#E5 · Séries à l’aveugle · capsule 2|E5 · Séries à l’aveugle · capsule 2]]** · ⏱ 20 min
    - [ ] Résultat atteint : Les trois séries ⭐ affichent ✅, ou sont rangées dans « À refaire demain ».
    - [ ] Gardé : Les cartes déplacées dans [[02 Kanban des séries]].
- [ ] **[[04 Jour 1 - Réactiver#E6 · Capsule 3 · Exemples, schéma, mesure|E6 · Capsule 3 · Exemples, schéma, mesure]]** · ⏱ 105 min
    - [ ] Résultat atteint : 3 ✅, le tableau de scores (`scores_capsule3.json`) et un `ChatOpenAI` qui répond via Ollama (`http://localhost:11434/v1`).
    - [ ] Gardé : [[Fiche Capsule 3 - Few-shot Pydantic mesure]] et le tableau de scores recopié dans le journal.
- [ ] **[[04 Jour 1 - Réactiver#E7 · Séries à l’aveugle · capsule 3 et mélange|E7 · Séries à l’aveugle · capsule 3 et mélange]]** · ⏱ 30 min
    - [ ] Résultat atteint : Les six séries ⭐ affichent ✅, ou sont rangées dans « À refaire demain ».
    - [ ] Gardé : Les cartes déplacées dans [[02 Kanban des séries]].
- [ ] **[[04 Jour 1 - Réactiver#E8 · Quiz 1 et bilan du jour 1|E8 · Quiz 1 et bilan du jour 1]]** · ⏱ 40 min
    - [ ] Résultat atteint : Deux scores notés et trois points faibles identifiés.
    - [ ] Gardé : Entrée « Jour 1 » du [[08 Journal de bord]] : scores et 3 points à revoir.

## Jour 2 · Comprendre

*LoRA et QLoRA, puis vos premiers entraînements sur Colab · ⏱ ≈ 6 h 40*

- [ ] **[[05 Jour 2 - Comprendre#E9 · Échauffement|E9 · Échauffement]]** · ⏱ 15 min
    - [ ] Résultat atteint : Les deux chaînes écrites de mémoire, puis corrigées.
    - [ ] Gardé : Dans le journal : ce qui manquait.
- [ ] **[[05 Jour 2 - Comprendre#E10 · Capsule 4 · LoRA et QLoRA|E10 · Capsule 4 · LoRA et QLoRA]]** · ⏱ 90 min
    - [ ] Résultat atteint : 3 ✅ ; vous savez dire ce que contrôlent `r`, `lora_alpha`, `target_modules` et `load_in_4bit`.
    - [ ] Gardé : [[Fiche Capsule 4 - LoRA et QLoRA]] complétée avec vos mots.
- [ ] **[[05 Jour 2 - Comprendre#E11 · Séries à l’aveugle · LoRA et QLoRA|E11 · Séries à l’aveugle · LoRA et QLoRA]]** · ⏱ 40 min
    - [ ] Résultat atteint : Les dix séries affichent ✅, ou sont rangées dans « À refaire demain ».
    - [ ] Gardé : Les cartes déplacées dans [[02 Kanban des séries]].
- [ ] **[[05 Jour 2 - Comprendre#E12 · Chasse à la documentation · D1 à D4|E12 · Chasse à la documentation · D1 à D4]]** · ⏱ 60 min
    - [ ] Résultat atteint : Quatre fiches de recherche complètes : réponse, lien, version, impact.
    - [ ] Gardé : [[07 Chasse à la documentation]], questions D1 à D4 remplies.
- [ ] **[[05 Jour 2 - Comprendre#E13 · Colab : préparer le GPU|E13 · Colab : préparer le GPU]]** · ⏱ 30 min
    - [ ] Résultat atteint : Un GPU T4 attribué (ou un plan B décidé) et les deux fichiers de données repérés.
    - [ ] Gardé : Journal : modèle de GPU obtenu, heure de début.
- [ ] **[[05 Jour 2 - Comprendre#E14 · Notebook 01 · Charger et mesurer|E14 · Notebook 01 · Charger et mesurer]]** · ⏱ 70 min
    - [ ] Résultat atteint : Une ligne de base chiffrée sur 30 tickets, recopiée dans le journal.
    - [ ] Gardé : Journal : score de départ (JSON valide, catégorie, priorité, action).
- [ ] **[[05 Jour 2 - Comprendre#E15 · Notebook 02 · Entraîner avec LoRA|E15 · Notebook 02 · Entraîner avec LoRA]]** · ⏱ 95 min
    - [ ] Résultat atteint : `lora_ticketbot.zip` téléchargé sur votre poste, une courbe de perte, un avant / après et une ligne d’expérience.
    - [ ] Gardé : Journal : durée d’entraînement, perte finale, réglage testé et effet observé.

## Jour 3 · Livrer

*Évaluer, servir le modèle, puis le projet final façon « client » · ⏱ ≈ 5 h 40*

- [ ] **[[06 Jour 3 - Livrer#E16 · Notebook 03 · Évaluer et exporter|E16 · Notebook 03 · Évaluer et exporter]]** · ⏱ 85 min
    - [ ] Résultat atteint : Un tableau base / fine-tuné sur 60 tickets et une liste d’erreurs commentée.
    - [ ] Gardé : Journal : les scores, les erreurs systématiques, ce que vous livreriez.
- [ ] **[[06 Jour 3 - Livrer#E17 · Notebook 04 · Servir avec vLLM|E17 · Notebook 04 · Servir avec vLLM]]** · ⏱ 55 min
    - [ ] Résultat atteint : Deux modèles listés par le serveur (le modèle de base et `ticketbot`) et l’application qui répond.
    - [ ] Gardé : Journal : la commande de lancement de vLLM, avec vos mots.
- [ ] **[[06 Jour 3 - Livrer#E18 · Projet final · lire et planifier|E18 · Projet final · lire et planifier]]** · ⏱ 20 min
    - [ ] Résultat atteint : Un plan en cinq lignes et un Kanban de projet rempli.
    - [ ] Gardé : Journal : votre plan, votre découpage du temps.
- [ ] **[[06 Jour 3 - Livrer#E19 · Projet final · réaliser|E19 · Projet final · réaliser]]** · ⏱ 110 min
    - [ ] Résultat atteint : Un notebook qui s’exécute de haut en bas et produit les chiffres de la recette.
    - [ ] Gardé : Le notebook `projet_final.ipynb` complété (téléchargé depuis Colab).
- [ ] **[[06 Jour 3 - Livrer#E20 · Projet final · recette et livraison|E20 · Projet final · recette et livraison]]** · ⏱ 30 min
    - [ ] Résultat atteint : Une recette signée par vous-même et trois livrables rangés.
    - [ ] Gardé : Dossier `Livrables_projet_final/`.
- [ ] **[[06 Jour 3 - Livrer#E21 · Bilan final et plan TFF|E21 · Bilan final et plan TFF]]** · ⏱ 40 min
    - [ ] Résultat atteint : Une fiche d’une page et un plan en cinq questions pour votre TFF.
    - [ ] Gardé : Votre dossier de sortie : journal, fiches de recherche, scores, fiche d’une page, livrables du projet.

## Fin du parcours

- [ ] Mon [[09 Mon bilan et mon plan TFF|bilan et mon plan TFF]] est complet
- [ ] Mon [[08 Journal de bord]] est à jour
- [ ] Mes livrables du projet final sont rangés dans `Livrables_projet_final/`
