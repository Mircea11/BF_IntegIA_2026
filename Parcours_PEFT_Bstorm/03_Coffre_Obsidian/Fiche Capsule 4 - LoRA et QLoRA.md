# Fiche · Capsule 4 - LoRA et QLoRA

*Comprendre LoRA et QLoRA sur un modèle jouet, sans GPU, puis écrire la recette Unsloth.*

Notebook : `01_Ressources/Capsule4_LoRA_QLoRA/Capsule4_LoRA_QLoRA_guide.ipynb` · [[Capsule4_LoRA_QLoRA_carte_mentale.png]]

## En une phrase
(Ce que fait cette capsule, avec vos mots.)

## Mon schéma
(Dessinez ou décrivez la chaîne, de l’entrée à la sortie.)

## Ce que je sais refaire de mémoire
- [ ] Dire ce qui reste gelé pendant l’entraînement
- [ ] Compter les paramètres entraînables d’une configuration LoRA
- [ ] Expliquer `r`, `lora_alpha`, `target_modules`, `load_in_4bit`
- [ ] Écrire la recette Unsloth (`FastLanguageModel`, `get_peft_model`, `SFTTrainer`)
- [ ] Sauver l’adaptateur, le recharger, le fusionner

## Les pièges que j’ai rencontrés
- 

## Mes questions flash
1. Qu'est-ce qui reste gelé pendant un entraînement LoRA ?
   - Ma réponse : 
2. Que contrôle `r` ? Et que vaut en général `lora_alpha` ?
   - Ma réponse : 
3. Quelle est la différence entre LoRA et QLoRA ?
   - Ma réponse : 
4. Quelles sont les deux façons de servir un modèle fine-tuné avec LoRA ?
   - Ma réponse : 
5. Que mesure `evaluer()`, et pourquoi la relance-t-on après l'entraînement ?
   - Ma réponse : 

Retour : [[00 Accueil]]
