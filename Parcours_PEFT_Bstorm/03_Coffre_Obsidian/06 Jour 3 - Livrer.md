# Jour 3 · Livrer

*Évaluer, servir le modèle, puis le projet final façon « client »*

⏱ Durée de travail estimée : ≈ 5 h 40 · tableau de bord : [[01 Kanban du parcours]] · liste à cocher : [[03 Checklist du parcours]]

## E16 · Notebook 03 · Évaluer et exporter

⏱ 85 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Kit_PEFT/notebooks/` → **`03_evaluer_exporter.ipynb`**
> - Il vous faut `lora_ticketbot.zip` (téléchargé hier) et `tickets_test.jsonl`

**Objectif.** Comparer base et fine-tuné pour de bon, regarder où le modèle se trompe, choisir un format de livraison.

**Ce qu’on fait**
- [ ] Échauffement (10 min) : refaites de mémoire les questions flash de la capsule 4
- [ ] Nouvelle session Colab (GPU T4), importez `03_evaluer_exporter.ipynb`, renvoyez `lora_ticketbot.zip` et `tickets_test.jsonl` si demandé
- [ ] Comparez base et fine-tuné sur 60 tickets ; analysez les erreurs : au hasard ou toujours les mêmes ?
- [ ] Test de robustesse : 5 tickets de votre invention (fautes, anglais, deux problèmes, ton agressif, hors sujet)
- [ ] Trois façons de livrer : adaptateur, modèle fusionné 16 bits, GGUF (l’export GGUF prend 5 à 10 min : facultatif si le temps manque)

**Résultat concret.** Un tableau base / fine-tuné sur 60 tickets et une liste d’erreurs commentée.

**Document à garder.** Journal : les scores, les erreurs systématiques, ce que vous livreriez.

**Ressources.** `01_Ressources/Kit_PEFT/notebooks/03_evaluer_exporter.ipynb`

## E17 · Notebook 04 · Servir avec vLLM

⏱ 55 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Kit_PEFT/notebooks/` → **`04_servir_vllm_et_app.ipynb`**
> - Fichiers à envoyer : `lora_ticketbot.zip`, `app.py` (dossier `01_Ressources/Kit_PEFT/app/`), `tickets_test.jsonl`

**Objectif.** Servir le modèle fine-tuné comme une API OpenAI et le brancher à une application.

**Ce qu’on fait**
- [ ] Ouvrez une **nouvelle** session Colab (*Exécution > Déconnecter et supprimer l’environnement* si besoin) : vLLM et Unsloth ne cohabitent pas bien
- [ ] Importez `04_servir_vllm_et_app.ipynb`, démarrez le serveur vLLM avec l’adaptateur, vérifiez les modèles listés par `/v1/models`
- [ ] Appelez le modèle avec le client OpenAI, puis lancez l’application et faites un duel base / fine-tuné
- [ ] Mini-quête [[07 Chasse à la documentation#D8 · vLLM et les adaptateurs LoRA|D8]] (10 min)

**Résultat concret.** Deux modèles listés par le serveur (le modèle de base et `ticketbot`) et l’application qui répond.

**Document à garder.** Journal : la commande de lancement de vLLM, avec vos mots.

**Ressources.** `01_Ressources/Kit_PEFT/notebooks/04_servir_vllm_et_app.ipynb` · `01_Ressources/Kit_PEFT/app/app.py`

## E18 · Projet final · lire et planifier

⏱ 20 min

> [!example] 📂 Ce que vous ouvrez
> - Dossier `01_Ressources/Projet_final/` → PDF **`Cahier_des_charges_Projet_final.pdf`** (ou la note [[14 Projet final - Cahier des charges]])
> - Notebook de départ : **`projet_final.ipynb`** (même dossier)

**Objectif.** Lire un cahier des charges comme en entreprise et en tirer un plan.

**Ce qu’on fait**
- [ ] Lisez le cahier des charges **en entier** (10 min), crayon en main
- [ ] Soulignez les exigences **Must** (B1 à B3) : ce sont celles qui décident de la recette
- [ ] Découpez en tâches dans [[15 Projet final - Kanban]] et répartissez vos 110 minutes
- [ ] Écrivez en cinq lignes votre plan dans le journal

**Résultat concret.** Un plan en cinq lignes et un Kanban de projet rempli.

**Document à garder.** Journal : votre plan, votre découpage du temps.

**Ressources.** [[Cahier_des_charges_Projet_final.pdf]] · `01_Ressources/Projet_final/projet_final.ipynb`

## E19 · Projet final · réaliser

⏱ 110 min

> [!example] 📂 Ce que vous ouvrez
> - Notebook **`projet_final.ipynb`** (dossier `01_Ressources/Projet_final/`), à importer dans Colab
> - Fichiers : `lora_ticketbot.zip`, `tickets_test.jsonl`

**Objectif.** Construire le service demandé par le client avec tout ce que vous avez appris.

**Ce qu’on fait**
- [ ] Importez `projet_final.ipynb` dans une session Colab neuve (GPU T4)
- [ ] **Partie A** (≈ 15 min) : serveur vLLM (cellules fournies)
- [ ] **Partie B** (≈ 35 min) : tri des tickets avec LangChain + Pydantic, branché sur vLLM, et garde-fous (exigences B1 et B3)
- [ ] **Partie C** (≈ 30 min) : assistant RAG sur la base de connaissances (exigence B2)
- [ ] **Partie D** (≈ 30 min) : mesure et robustesse (exigence B4)
- [ ] **Facultatif** si vos Must sont propres : **partie E** (≈ 25 min), une page web Streamlit (exigence B6)
- [ ] Cochez les cartes du [[15 Projet final - Kanban]] au fur et à mesure

**Résultat concret.** Un notebook qui s’exécute de haut en bas et produit les chiffres de la recette.

**Document à garder.** Le notebook `projet_final.ipynb` complété (téléchargé depuis Colab).

**Ressources.** `01_Ressources/Projet_final/projet_final.ipynb`

## E20 · Projet final · recette et livraison

⏱ 30 min

> [!example] 📂 Ce que vous ouvrez
> - Cahier des charges, section « Recette » et « Livrables »
> - Dossier à créer : `Livrables_projet_final/` (où vous voulez)

**Objectif.** Contrôler son travail comme un client le ferait, et livrer.

**Ce qu’on fait**
- [ ] Exécutez la **cellule de recette** en fin de notebook et vérifiez chaque critère
- [ ] Rédigez la **note de décision** (1 page) : pour chaque besoin, quelle technique, pourquoi, quelles limites, quel plan B
- [ ] Rangez les livrables : notebook, note de décision, tableau de scores (et, si vous avez fait B6, la page Streamlit avec sa capture)
- [ ] Relisez avec les yeux du client : « Est-ce que je peux m’en servir lundi ? »

**Résultat concret.** Une recette signée par vous-même et trois livrables rangés.

**Document à garder.** Dossier `Livrables_projet_final/`.

## E21 · Bilan final et plan TFF

⏱ 40 min

> [!example] 📂 Ce que vous ouvrez
> - Notes [[09 Mon bilan et mon plan TFF]] et [[08 Journal de bord]]

**Objectif.** Rassembler ce que vous savez faire, preuves à l’appui, et préparer le TFF.

**Ce qu’on fait**
- [ ] Complétez [[09 Mon bilan et mon plan TFF]] : chaque case « Je sais… » avec sa preuve
- [ ] Écrivez la fiche d’une page « Mon pipeline TicketBot, de la capsule 1 au modèle servi »
- [ ] Bonus : quête [[07 Chasse à la documentation#D9 · LangChain et la sortie structurée|D9]]
- [ ] Notez trois questions encore ouvertes pour le TFF

**Résultat concret.** Une fiche d’une page et un plan en cinq questions pour votre TFF.

**Document à garder.** Votre dossier de sortie : journal, fiches de recherche, scores, fiche d’une page, livrables du projet.
