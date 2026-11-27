# Fiche · Notebooks PEFT - la recette

*Le jour 3 : du chargement du modèle jusqu’au service avec vLLM.*

Dossier : `01_Ressources/Kit_PEFT/notebooks/`

## Ma recette en huit étapes
Remplissez avec vos mots et vos valeurs.

1. Charger le modèle en 4 bits (modèle, `max_seq_length`, `load_in_4bit`) : 
2. Mesurer la ligne de base (jeu de test, critère) : 
3. Ajouter les adaptateurs LoRA (`r`, `lora_alpha`, `target_modules`) : 
4. Préparer les données (format, chat template) : 
5. Entraîner (`SFTTrainer`, learning rate, époques, `train_on_responses_only`) : 
6. Lire la courbe de perte : 
7. Évaluer base contre fine-tuné, analyser les erreurs : 
8. Livrer (adaptateur, modèle fusionné, GGUF) et servir (vLLM) : 

## Mon tableau d’expériences
| N° | Réglage changé | Valeur | Perte finale | Score test | Ce que j’en conclus |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

Retour : [[06 Jour 3 - Livrer]]
