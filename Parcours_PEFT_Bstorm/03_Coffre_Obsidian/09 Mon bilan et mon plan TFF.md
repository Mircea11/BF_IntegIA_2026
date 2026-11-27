# Mon bilan et mon plan TFF

## Ce que je sais faire, preuves à l’appui
Pour chaque ligne : cochez seulement si vous pouvez le montrer (un fichier, un score, une entrée du journal).

- [ ] Construire une chaîne `prompt | llm | parser` et obtenir un JSON valide. Preuve :
- [ ] Construire un RAG (embeddings, Chroma, retriever) qui sait répondre « Je ne sais pas ». Preuve :
- [ ] Expliquer quand choisir RAG, exemples dans le prompt, ou fine-tuning. Preuve :
- [ ] Définir un schéma Pydantic et mesurer la qualité d’une sortie. Preuve :
- [ ] Brancher `ChatOpenAI` sur Ollama ou sur vLLM (`base_url`). Preuve :
- [ ] Expliquer `r`, `lora_alpha`, `target_modules` et `load_in_4bit`. Preuve :
- [ ] Entraîner TicketBot avec LoRA (Unsloth + TRL) sur Colab et lire la courbe de perte. Preuve :
- [ ] Comparer le modèle de base et le modèle fine-tuné sur un jeu de test, et analyser les erreurs. Preuve :
- [ ] Servir un modèle fine-tuné avec vLLM et l’appeler comme une API OpenAI. Preuve :
- [ ] Trouver une réponse technique dans la documentation officielle, avec la version. Preuve :

## Ma fiche d’une page
« Mon pipeline TicketBot, de la capsule 1 au modèle servi » : un schéma, cinq phrases, trois chiffres. Écrivez-la ici ou dans un fichier à côté.

## Mon plan TFF en 5 questions
1. **Quel problème précis** je veux résoudre, pour qui ?
2. **Quelles données** j’ai (et lesquelles me manquent) ?
3. **RAG, exemples dans le prompt ou fine-tuning** : lequel d’abord, et pourquoi ?
4. **Comment je mesure** : ligne de base, jeu de test, critère de réussite ?
5. **Comment je livre**, et quel est mon plan B si la machine ou le service me lâche ?

## Mes trois points à revoir avant le TFF
1. 
2. 
3. 
