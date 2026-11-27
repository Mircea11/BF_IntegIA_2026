# Journal de bord

C’est votre **dossier de sortie** : on y voit comment vous avez avancé, pas seulement le résultat. Une entrée par étape terminée suffit, modèle : [[Modèle - Entrée de journal]].

## Mon poste
- **Système et machine :** Ubuntu Linux — HP Z4 G4 Workstation.
- **Version de Python :** 3.12.14.
- **Environnement virtuel :** `~/venv_peft`, créé avec `uv`.
- **Ollama :** installé.
- **Gemma3:4b :** téléchargement à vérifier.
- **IDE :** VS Code.
- **Obsidian :** 1.15.1.
- **Versionnage :** Git/GitHub — BF_IntegIA_2026, branche main.
- -### Versions notables (`uv pip list`)

|Bibliothèque|Version|
|---|---|
|Python|3.12.14|
|LangChain|1.5.2|
|LangChain Core|1.8.5|
|LangChain Ollama|1.2.0|
|LangChain OpenAI|1.8.5|
|LangChain HuggingFace|1.3.0|
|LangChain Chroma|1.2.0|
|ChromaDB|1.5.9|
|Sentence Transformers|6.3.0|
|Transformers|5.24.1|
|PyTorch|2.15.0|
|PEFT|0.22.0|
|Accelerate|1.16.0|
|Pydantic|2.14.4|
|NumPy|2.5.5|
|Requests|2.34.2|
|Jupyter|1.1.1|
|IPyKernel|7.4.0|
|Ollama (client Python)|0.6.3|

**Environnement :** `/home/bm/venv_peft`

**Test d'importation :** réussi.



## Jour 1
(Une entrée par étape. Scores des quiz : capsule 1 …/20 · capsule 2 …)
- 
  ### E1 — Préparer le terrain

**Travail réalisé :** préparation du dossier, synchronisation GitHub, installation d'Ollama, création de l'environnement Python, installation des bibliothèques et lancement d'Obsidian.

**Difficultés rencontrées :**

- Organisation du projet dans le dépôt Git.
    
- Sélection de Python 3.12 au lieu de 3.14.
    
- Absence de `pip` dans l'environnement créé avec `uv`.
    
- Sélection de l'interpréteur dans VS Code.
    

**Solutions et acquis :**

- Compréhension de la différence entre dépôt, branche et dossier.
    
- Utilisation de `uv` pour gérer les versions de Python et les dépendances.
    
- Utilisation de `chmod +x` pour rendre un AppImage exécutable.
### E1 — Installation et lancement d’Obsidian

**Date :** 27/11/2026

**Actions réalisées :**

- Téléchargement d’Obsidian 1.15.1 au format AppImage.
    
- Attribution du droit d’exécution avec `chmod +x`.
    
- Lancement avec `./Obsidian-1.15.1.AppImage`.
    

**Erreurs rencontrées :**

- `ENOENT` : fichiers de configuration absents.
    
- Incompatibilité entre Wayland et Vulkan.
    

**Analyse :** erreurs non bloquantes dans le journal de lancement. En cas de problème graphique, utiliser l’option `--ozone-platform=x11`.

**Acquis :** permissions Linux, fonctionnement des AppImage et lecture des journaux système.

**Résultat :** application lancée, version à jour. Aucun correctif appliqué.
## Jour 2

## Jour 3
(GPU obtenu sur Colab, durée d’entraînement, perte finale, tableau base / fine-tuné.)

## Mes trois questions encore ouvertes
1. 
2. 
3. 
