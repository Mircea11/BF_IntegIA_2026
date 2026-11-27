# Guide pratique · installer, ouvrir, suivre

> [!abstract] Lisez ce guide une fois, dans l’ordre
> **Tout est expliqué en détail, et c’est voulu** : non par doute sur vos compétences, mais parce que vous êtes seuls pendant ces trois jours et que personne ne doit se perdre. Il vous prend par la main : **où cliquer, quoi taper, quel dossier ouvrir, quel notebook choisir**. Les parties 1 à 5 se font **une seule fois**, le premier jour. Ensuite, tout le parcours se déroule dans le même dossier. La même chose existe en PDF : `00_COMMENCER_ICI/Guide_etudiant_Parcours_PEFT.pdf`.

## 0 · Ce que vous avez dans les mains

⏱ 2 min

**Tout est expliqué en détail, et c’est voulu.** Je ne doute pas de vos compétences : vous êtes **seuls pendant ces trois jours**, et je ne veux pas qu’un seul d’entre vous se perde ou reste bloqué sur une installation. Lisez chaque étape, même si vous pensez la connaître.

Vous avez reçu **un seul dossier**, `Parcours_PEFT_Bstorm`. Tout le parcours se passe dedans. **Ne changez pas les noms des dossiers** : les consignes les citent exactement.

| Dossier | Ce qu’il contient | Quand l’ouvrir |
|---|---|---|
| `00_COMMENCER_ICI` | Ce guide (PDF), la cheat sheet (PDF), `LISEZ-MOI.txt` | Maintenant |
| `01_Ressources` | Les 4 capsules, les séries à l’aveugle, les quiz, le kit PEFT (notebooks 01 à 04), le projet final (cahier des charges et notebook) | Pendant tout le parcours |
| `02_Corriges_a_ouvrir_apres_avoir_essaye` | Les corrigés | **Seulement après avoir essayé** |
| `03_Coffre_Obsidian` | Les notes : Kanban, checklist, journal, fiches, cheat sheet | Tout le temps (via Obsidian) |

> [!tip] À retenir
> Rangez le dossier dans un **chemin court**, sans espaces ni accents : par exemple `C:\Parcours_PEFT_Bstorm` sous Windows, `~/Parcours_PEFT_Bstorm` sous Mac. Les commandes des pages suivantes partent de là.

| Ordre | Ce que vous installez | Partie |
|---|---|---|
| 1 | Ollama et le modèle (téléchargement long : lancez-le en premier) | 1 |
| 2 | Python et les bibliothèques | 2 |
| 3 | Jupyter, pour ouvrir les notebooks | 3 et 4 |
| 4 | Obsidian, **avec l’extension Kanban**, pour suivre le parcours | 5 |
| 5 | Un compte Google pour Colab (jours 2 et 3) | 8 |

## 1 · Installer Ollama et le modèle

⏱ 15 min (téléchargement)

**Ollama** fait tourner un modèle de langage sur votre ordinateur. Les capsules 1 à 3 s’en servent. **Prévoyez ≈ 5 Go d’espace libre** et une bonne connexion : le modèle pèse ≈ 3 Go.

1. Allez sur **ollama.com/download** et téléchargez la version de votre système.
2. **Windows** : double-cliquez sur le fichier téléchargé et suivez l’installateur jusqu’à la fin. **Mac** : ouvrez le fichier téléchargé, glissez **Ollama** dans *Applications*, puis lancez-le une fois.
3. **Fermez, puis ouvrez un nouveau terminal** (sinon la commande `ollama` reste introuvable). Sous Windows : touche **Windows**, tapez `PowerShell`, **Entrée**. Sous Mac : application **Terminal**.
4. Vérifiez l’installation : tapez `ollama --version`. Un numéro de version s’affiche.
5. Téléchargez le modèle : tapez la commande ci-dessous puis **Entrée**. Des barres de progression défilent ; elle se termine par `success`. Cela peut prendre plusieurs minutes : laissez-la finir.

**Dans le terminal**

```bash
ollama pull gemma3:4b
```

6. Vérifiez : tapez `ollama list`. La ligne `gemma3:4b` doit apparaître.
7. Test facultatif : ouvrez `http://localhost:11434` dans le navigateur. Il affiche « Ollama is running ».

> [!warning] Attention
> Le terminal répond que `ollama` est introuvable ou non reconnu : fermez **tous** les terminaux, ouvrez-en un nouveau. Si cela ne change rien, redémarrez l’ordinateur, puis recommencez la vérification.

> [!tip] À retenir
> Ollama tourne en arrière-plan (icône dans la barre des tâches ou en haut de l’écran). S’il ne tourne pas, lancez l’application **Ollama** une fois. Pendant que le modèle se télécharge, vous pouvez installer Obsidian (partie 5) : ce sont deux choses indépendantes.

## 2 · Installer Python et les bibliothèques

⏱ 20 min

Les notebooks sont écrits en **Python**. On installe les bibliothèques dans un **environnement virtuel** : un espace à part, pour ne rien casser d’autre sur votre machine.

1. Vérifiez si Python est déjà là : dans le terminal, tapez `python --version` (sous Mac : `python3 --version`). Il faut **3.10 ou plus** ; **3.11 ou 3.12** est le plus sûr. Sous Windows, si la commande ouvre le *Microsoft Store* ou ne répond rien, essayez `py --version`.
2. Sinon, installez-le depuis **python.org/downloads**. Sous Windows, **cochez « Add python.exe to PATH »** en bas de la première fenêtre, puis *Install Now*. Fermez puis rouvrez le terminal, et revérifiez.
3. Créez l’environnement (**une seule fois**), puis activez-le (**à refaire à chaque nouveau terminal**, mais sans recréer l’environnement).

**Windows (PowerShell)**

```bash
python -m venv $HOME\venv_peft
$HOME\venv_peft\Scripts\Activate.ps1
```

**Mac / Linux (Terminal)**

```bash
python3 -m venv ~/venv_peft
source ~/venv_peft/bin/activate
```

Quand c’est activé, `(venv_peft)` s’affiche **au début de la ligne** du terminal. Sans cela, ne continuez pas.

> [!warning] Attention
> Sous Windows, si PowerShell répond que l’exécution de scripts est désactivée : tapez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, répondez `O`, puis recommencez la ligne d’activation.

4. Installez les bibliothèques (**une seule fois**, plusieurs Go sur certains systèmes, une dizaine de minutes). Des lignes défilent : c’est normal. Un `WARNING` n’est pas bloquant ; seule une ligne `ERROR` l’est.

**Dans le terminal (environnement activé)**

```bash
pip install -U langchain langchain-core langchain-ollama langchain-openai langchain-huggingface langchain-chroma chromadb sentence-transformers pydantic requests torch transformers peft jupyter
```

5. Vérifiez : `python -c "import langchain_ollama, chromadb, peft; print('ok')"` doit afficher `ok`.

> [!warning] Attention
> `pip` est introuvable : tapez `python -m pip install ...` à la place (même commande, avec `python -m` devant). Une bibliothèque refuse de s’installer avec une version de Python très récente : installez la **3.12**, puis recréez l’environnement.

> [!tip] À retenir
> Pas de GPU sur votre PC ? Ce n’est pas un problème : les capsules tournent sans GPU. Le GPU n’intervient que sur **Google Colab**, aux jours 2 et 3.

## 3 · Lancer Jupyter

⏱ 3 min

**Jupyter** est l’application qui ouvre les notebooks (`.ipynb`) dans votre navigateur. On le lance **depuis le dossier `01_Ressources`**, pour que tous les fichiers du parcours soient visibles à gauche.

1. Ouvrez un terminal et **activez l’environnement** (partie 2) : `(venv_peft)` doit s’afficher.
2. Allez dans le dossier `01_Ressources`, puis lancez Jupyter. **Si vous avez rangé le dossier ailleurs**, remplacez le chemin après `cd` : sous Windows, clic droit sur `01_Ressources` dans l’Explorateur (ou Maj + clic droit) → *Copier en tant que chemin*, puis collez-le après `cd `.

**Windows (PowerShell)**

```bash
cd C:\Parcours_PEFT_Bstorm\01_Ressources
jupyter lab
```

**Mac / Linux (Terminal)**

```bash
cd ~/Parcours_PEFT_Bstorm/01_Ressources
jupyter lab
```

3. Votre navigateur s’ouvre sur `http://localhost:8888`. À gauche, vous voyez les dossiers `Capsule1_LCEL_JSON`, `Capsule2_RAG`, `Entrainement_a_l_aveugle`, `Kit_PEFT`, `Projet_final`…

> [!warning] Attention
> **Ne fermez pas le terminal** tant que vous travaillez : il fait tourner Jupyter. Pour arrêter à la fin de la journée : `Ctrl + C` dans le terminal.

| Si… | Alors… |
|---|---|
| `jupyter` est introuvable | L’environnement n’est pas activé : refaites la partie 2 (ligne d’activation) |
| Le navigateur ne s’ouvre pas | Copiez l’adresse `http://localhost:8888/...` affichée dans le terminal et collez-la dans le navigateur |
| `cd` répond que le chemin est introuvable | Le dossier n’est pas où vous le pensez : utilisez *Copier en tant que chemin* (étape 2) |

## 4 · Ouvrir un notebook

⏱ 5 min à lire une fois

La consigne dit toujours : « **dossier** → **notebook** ». Voici comment suivre cela, avec l’exemple de la capsule 1.

1. Dans Jupyter, panneau de gauche : **double-cliquez** sur le dossier `Capsule1_LCEL_JSON`.
2. Dans ce dossier, **double-cliquez** sur `Capsule1_LCEL_JSON_guide.ipynb`. Si Jupyter demande un noyau (*kernel*), choisissez **Python 3**.
3. Le notebook est fait de **cellules**. Une cellule de texte explique ; une cellule de code (fond gris, `[ ]:` à gauche) s’exécute.
4. **Exécuter une cellule** : cliquez dedans puis **Maj + Entrée**. Un `[*]` à gauche veut dire « en cours » ; un numéro `[3]` veut dire « terminé ».
5. **Toujours de haut en bas.** La première cellule de code (**« Mise en place »**) s’exécute **en premier**, à chaque fois que vous rouvrez le notebook.
6. Sauvegardez avec **Ctrl + S** (Cmd + S sur Mac).

| Si… | Alors… |
|---|---|
| Une cellule affiche `NameError` | Vous avez sauté une cellule plus haut : exécutez-les dans l’ordre |
| La cellule « Mise en place » affiche `Connection refused` (port 11434) | Ollama n’est pas lancé : ouvrez l’application **Ollama** (partie 1), puis ré-exécutez la cellule |
| Vous êtes perdu | *Kernel > Restart Kernel*, puis ré-exécutez de haut en bas jusqu’à votre cellule |
| Vous préférez VS Code | Ouvrez le dossier `01_Ressources` dans VS Code, ouvrez le `.ipynb`, choisissez l’interpréteur `venv_peft` en haut à droite |

| Contrôle final · vous êtes prêts quand… | Partie |
|---|---|
| `ollama list` montre `gemma3:4b` | 1 |
| `(venv_peft)` s’affiche et l’import affiche `ok` | 2 |
| Jupyter s’ouvre et montre les dossiers du parcours | 3 |
| La cellule « Mise en place » de la capsule 1 affiche « Ollama répond » | 4 |
| La note `01 Kanban du parcours` s’affiche en **colonnes** dans Obsidian | 5 |

**Comment sont nommés les fichiers.** `…_guide.ipynb` : le notebook que **vous remplissez**. `…_corrige.ipynb` (dans `02_Corriges_a_ouvrir_apres_avoir_essaye`) : la solution, à ouvrir **après**.

## 5 · Ouvrir le coffre Obsidian

⏱ 10 min

**Obsidian** ouvre les notes du parcours (Kanban, checklist, journal, fiches, cheat sheet). Les notes sont de simples fichiers `.md` : Obsidian les rend lisibles et liées entre elles.

1. Téléchargez et installez Obsidian : **obsidian.md/download**.
2. Lancez Obsidian. Sur l’écran d’accueil, cliquez **« Open folder as vault »** (*Ouvrir un dossier comme coffre*).
3. Choisissez le dossier **`Parcours_PEFT_Bstorm`** (celui qui contient `00_COMMENCER_ICI`, `01_Ressources`…). **Pas** un sous-dossier : sinon les images ne s’afficheront pas.

> [!warning] Attention
> **Avant d’ouvrir le moindre Kanban, activez l’extension Kanban** (étapes 4 à 6). Sans elle, un Kanban s’affiche comme du texte avec des `- [ ]`, pas en colonnes. Le plugin est déjà fourni dans le dossier : il n’y a rien à télécharger, seulement à activer.

4. Obsidian demande s’il faut **faire confiance à l’auteur du coffre** : cliquez **« Trust author and enable plugins »**. Si la question n’apparaît pas, passez à l’étape 5.
5. Vérifiez : cliquez la **roue dentée** (*Réglages*, en bas à gauche) → **Plugins communautaires**. Le **mode restreint** doit être **désactivé** (sinon cliquez **« Désactiver le mode restreint »**). Dans la liste des plugins installés, **Kanban** doit être là, avec son interrupteur **activé** (coloré).
6. Si **Kanban** n’est pas dans la liste : cliquez **Parcourir**, tapez **Kanban**, choisissez celui de **mgmeyers**, puis **Installer** et **Activer** (il faut Internet). Fermez les réglages.
7. Dans le panneau de gauche, dépliez le dossier **`03_Coffre_Obsidian`** et cliquez sur la note **`00 Accueil`**. Vous êtes dans le parcours. **Seulement maintenant**, vous pouvez ouvrir un Kanban.

> [!tip] À retenir
> Test rapide : ouvrez la note `01 Kanban du parcours`. Vous devez voir des **colonnes** (Mode d’emploi, Jour 1, Jour 2…). Si vous voyez une liste de lignes avec `- [ ]` : l’extension n’est pas active. Reprenez les étapes 5 et 6, puis rouvrez la note.

| Pour… | Faites… |
|---|---|
| Ouvrir une note par son nom | **Ctrl + O** (Cmd + O), tapez le début du nom, **Entrée** |
| Suivre un lien (texte bleu) | Un clic ; **Ctrl + clic** pour l’ouvrir dans un nouvel onglet |
| Revenir en arrière | Flèche **←** en haut à gauche de la note |
| Cocher une case | Cliquez simplement sur la case ☐ |
| Écrire dans une note | **Ctrl + E** passe de la lecture à l’édition |

## 6 · Suivre une capsule pas à pas

⏱ 5 min à lire une fois

Chaque capsule (1 à 4) se suit **de la même façon**, dans cet ordre. Exemple avec la capsule 1 ; pour les autres, changez simplement le nom du dossier.

1. **Carte mentale (2 min).** Dans votre explorateur de fichiers, ouvrez `01_Ressources/Capsule1_LCEL_JSON/Capsule1_LCEL_JSON_carte_mentale.png` (ou cliquez sur son lien dans Obsidian). Regardez-la en entier.
2. **Vidéo.** Lancez `Capsule1_LCEL_JSON_video_sans_son.mp4` dans le même dossier. Elle est **sans son** : tout est écrit à l’écran. Elle s’arrête trois fois : ce sont les **⏸ PAUSE 1, 2, 3**.
3. **Notebook.** Ouvrez `Capsule1_LCEL_JSON_guide.ipynb` dans Jupyter (partie 4). Exécutez d’abord « Mise en place ».
4. **À chaque pause**, trouvez dans le notebook la section « ⏸ PAUSE n », lisez la consigne et **complétez la cellule d’exercice** (là où il y a `...`).
5. Exécutez la **cellule de vérification** juste après : elle affiche ✅ ou ❌.
6. **Bloqué ?** Ouvrez l’**indice 1**, puis 2, puis 3, **dans l’ordre**, jamais avant d’avoir essayé.
7. Terminez par la section **« Test de sortie »**, **sans regarder** le notebook.
8. Seulement ensuite : le corrigé `02_Corriges_a_ouvrir_apres_avoir_essaye/Capsule1_LCEL_JSON_corrige.ipynb`, pour comparer.

| Capsule | Dossier (dans `01_Ressources`) | Notebook à remplir |
|---|---|---|
| 1 · LCEL et JSON | `Capsule1_LCEL_JSON` | `Capsule1_LCEL_JSON_guide.ipynb` |
| 2 · RAG | `Capsule2_RAG` | `Capsule2_RAG_guide.ipynb` |
| 3 · Exemples, schéma, mesure | `Capsule3_FewShot_Pydantic` | `Capsule3_FewShot_Pydantic_guide.ipynb` |
| 4 · LoRA et QLoRA | `Capsule4_LoRA_QLoRA` | `Capsule4_LoRA_QLoRA_guide.ipynb` |

## 7 · Les séries à l’aveugle et les quiz

⏱ 3 min à lire

**Séries à l’aveugle** : de petits exercices chronométrés pour que la syntaxe devienne un réflexe. Elles sont dans `01_Ressources/Entrainement_a_l_aveugle/`.

| Fichier | Séries |
|---|---|
| `Entrainement_aveugle.ipynb` | A (capsule 1), B (capsule 2), C (capsule 3), M (mélange) |
| `Entrainement_aveugle_LoRA.ipynb` | L (LoRA et QLoRA) |

1. Ouvrez le notebook, exécutez la **« Cellule 0 »** (elle prépare un faux modèle et les contrôles).
2. Exécutez **une cellule à la fois**, jamais « Tout exécuter ».
3. **Ni capsule ni corrigé** ouverts pendant une série. Bloqué plus de 2 minutes : regardez la carte mentale.
4. Série réussie : déplacez sa carte dans « Réussi ✅ » du [[02 Kanban des séries]]. Série ratée : « À refaire demain ».

**Quiz 1** : dans `01_Ressources/Quiz/`, **double-cliquez** sur `Quiz1_LangChain_RAG_capsules_1_2.html` : il s’ouvre dans votre navigateur. Choisissez la capsule et le nombre de questions ; **⏹ Stop** à tout moment donne votre score et vos erreurs.

## 8 · Google Colab : le GPU gratuit

⏱ 10 min

Aux jours 2 et 3, les notebooks du kit (`Kit_PEFT/notebooks`) et le projet final tournent sur **Google Colab**, qui prête un GPU gratuit (T4).

1. Allez sur **colab.research.google.com** et connectez-vous avec un compte Google (un compte personnel suffit).
2. *Fichier > Importer un notebook > onglet Importer > Choisir un fichier* : sélectionnez le `.ipynb` demandé (si Colab est en anglais : *File > Upload notebook*).
3. *Exécution > Modifier le type d’exécution* (en anglais : *Runtime > Change runtime type*) : choisissez **T4 GPU**, puis **Enregistrer**.
4. Cliquez **Connecter** en haut à droite. Dans la première cellule du notebook, l’affichage du GPU doit montrer une carte (par exemple « Tesla T4 »). Sinon, relisez l’étape précédente.
5. Pour envoyer des fichiers (données, adaptateur) : icône **dossier** à gauche, puis **glissez** les fichiers dans le panneau. Le notebook le demande quand c’est nécessaire.
6. Exécutez **cellule par cellule**, avec **Maj + Entrée**, comme dans Jupyter.
7. En fin de journée : *Fichier > Télécharger > Télécharger .ipynb*, pour garder votre travail sur votre ordinateur.

> [!warning] Attention
> La session Colab est **éphémère** : si elle s’arrête, **tout disparaît**, y compris votre adaptateur. Téléchargez `lora_ticketbot.zip` dès que l’entraînement est fini.

> [!warning] Attention
> Le GPU gratuit n’est **pas garanti** : si Colab répond qu’aucun GPU n’est disponible, réessayez un peu plus tard, ou suivez le plan B.

> [!tip] À retenir
> Pas de GPU disponible ? Plan B détaillé dans [[10 Si ça casse]] : on lit, on annote, on continue.

## 9 · Utiliser le Kanban

⏱ 3 min à lire

Le **Kanban** est un tableau en colonnes : vos étapes y sont des **cartes** que vous déplacez, de gauche à droite, au fil de votre avancement. Deux tableaux : [[01 Kanban du parcours]] (les 21 étapes) et [[02 Kanban des séries]] (les séries à l’aveugle).

1. **D’abord**, vérifiez que l’extension Kanban est activée (partie 5, étapes 4 à 6).
2. Dans Obsidian, ouvrez la note `01 Kanban du parcours` (**Ctrl + O**, tapez « Kanban du parcours »). Elle s’affiche en colonnes.
3. La première colonne de lecture est « 📖 Mode d’emploi ». Ensuite, **Jour 1**, **Jour 2**, **Jour 3** : toutes vos étapes y sont.
4. Quand vous **commencez** une étape : attrapez la carte avec la souris et **glissez-la** dans la colonne **« En cours »**.
5. **Cliquez sur le titre** d’une carte : un lien vous mène aux consignes détaillées de l’étape.
6. Quand vous avez **fini** : glissez la carte dans **« Terminé ✅ »**.
7. Un blocage ? Glissez la carte dans **« Bloqué »** et écrivez la cause dans le journal de bord.

> [!tip] À retenir
> Règle simple : **une seule carte « En cours »** à la fois. Si vous en avez trois, vous êtes en train de vous disperser.

> [!warning] Attention
> Si vous voyez du texte avec des `- [ ]` au lieu de colonnes, le plugin Kanban n’est pas actif (partie 5). Vous pouvez aussi cliquer sur **⋮ > Open as Kanban board**.

## 10 · Utiliser la checklist

⏱ 2 min à lire

La note [[03 Checklist du parcours]] est la **même liste d’étapes**, sous forme de cases à cocher : plus simple à parcourir en un coup d’œil, avec les résultats concrets à vérifier pour chaque étape.

1. Ouvrez `03 Checklist du parcours` dans Obsidian.
2. **Cliquez sur une case** ☐ pour la cocher ☑ : Obsidian enregistre tout seul.
3. Ne cochez **que si vous pouvez le montrer** (un ✅ dans le notebook, un score noté dans le journal).
4. En fin de journée, relisez ce qui est coché : c’est votre bilan du jour, à recopier dans le journal de bord.

| Kanban | Checklist |
|---|---|
| Pour **organiser** : où j’en suis (à faire, en cours, terminé) | Pour **vérifier** : ai-je bien atteint le résultat de chaque étape ? |
| On **glisse** des cartes | On **coche** des cases |

## 11 · Où trouver quoi

⏱ mémo

| Je cherche… | Je vais dans… |
|---|---|
| Les consignes d’une étape | Les notes `04 Jour 1 - Réactiver`, `05 Jour 2 - Comprendre`, `06 Jour 3 - Livrer`, ou le guide PDF |
| Le code d’une étape, pour vérifier | Les notes « 13 Cheat sheet » (ou le PDF `Cheat_sheet_Parcours_PEFT.pdf`) |
| Le projet final | `01_Ressources/Projet_final/` (PDF et notebook), note `14 Projet final - Cahier des charges` |
| Où je me suis trompé et ce que j’ai appris | La note `08 Journal de bord` |
| Un mot que je ne connais pas | La note `12 Glossaire` |
| De l’aide quand ça casse | La note `10 Si ça casse` |
| Les sites officiels (documentation) | La note `07 Chasse à la documentation` |

## Sites officiels

- **PEFT et LoRA** : https://huggingface.co/docs/peft/main/conceptual_guides/lora
- **Quantification 4 bits** : https://huggingface.co/docs/transformers/quantization/bitsandbytes
- **SFTTrainer (TRL)** : https://huggingface.co/docs/trl/sft_trainer
- **Unsloth** : https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide
- **vLLM** : https://docs.vllm.ai/en/stable/features/lora/
- **LangChain** : https://python.langchain.com/docs/how_to/structured_output
- **Papier LoRA** : https://arxiv.org/abs/2106.09685
- **Papier QLoRA** : https://arxiv.org/abs/2305.14314
