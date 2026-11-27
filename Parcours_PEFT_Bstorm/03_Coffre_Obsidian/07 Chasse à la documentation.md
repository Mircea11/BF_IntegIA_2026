# Chasse à la documentation

> [!abstract] Le but
> Pendant votre TFF, personne ne vous donnera la page à lire. Savoir **trouver la bonne réponse dans la source officielle**, et savoir à quelle version elle correspond, est une compétence en soi. Ces neuf quêtes servent à vous entraîner, en lien direct avec ce que vous faites dans les notebooks.

## La méthode en 5 réflexes

1. **Reformulez** la question avec vos mots, puis cherchez avec les mots de la documentation (noms de classes, de paramètres).
2. **Allez à la source officielle** : la doc du projet, ou la page « abs » du papier. Un article de blog n’est qu’un point de départ.
3. **Lisez autour** de la phrase trouvée : un paramètre n’a de sens que dans son exemple.
4. **Notez la version ou la date** de la page. Ces bibliothèques changent vite.
5. **Testez** : essayez dans un notebook ce que dit la doc. Un écart entre la doc et votre essai est une information utile : notez-le.

Pour chaque quête, recopiez [[Modèle - Fiche de recherche]] dans votre [[08 Journal de bord]] (réponse en une phrase, lien exact, version ou date, impact sur TicketBot, doute restant). Après avoir répondu, vous pouvez comparer avec le corrigé du dossier `02_Corriges_a_ouvrir_apres_avoir_essaye`.

## Sites officiels

- **PEFT et LoRA** : huggingface.co/docs/peft (https://huggingface.co/docs/peft/main/conceptual_guides/lora)
- **Quantification 4 bits** : huggingface.co/docs/transformers : bitsandbytes (https://huggingface.co/docs/transformers/quantization/bitsandbytes)
- **SFTTrainer (TRL)** : huggingface.co/docs/trl (https://huggingface.co/docs/trl/sft_trainer)
- **Unsloth** : unsloth.ai/docs (https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide)
- **vLLM** : docs.vllm.ai (https://docs.vllm.ai/en/stable/features/lora/)
- **LangChain** : python.langchain.com/docs (https://python.langchain.com/docs/how_to/structured_output)
- **Papier LoRA** : arxiv.org/abs/2106.09685 (https://arxiv.org/abs/2106.09685)
- **Papier QLoRA** : arxiv.org/abs/2305.14314 (https://arxiv.org/abs/2305.14314)

## D1 · LoRA dans la doc PEFT

**Jour 2** · Dans la documentation Hugging Face PEFT, que contrôlent `r`, `lora_alpha` et `target_modules` dans `LoraConfig` ? Quelles valeurs le paramètre `bias` accepte-t-il ?

> [!question]- Indice : où chercher
> huggingface.co/docs/peft : guide conceptuel LoRA

**Lien avec TicketBot.** Comparez avec `get_peft_model(...)` du notebook 02.

**Ma réponse (une phrase) :** 

**Lien exact :** 

**Version ou date de la page :** 

**Ce que ça change pour TicketBot :** 

## D2 · Fusionner un adaptateur

**Jour 2** · Après l’entraînement, quelle est la différence entre `merge_adapter()`, `merge_and_unload()` et `unload()` ?

> [!question]- Indice : où chercher
> huggingface.co/docs/peft : guides LoRA (conceptuel et pratique)

**Lien avec TicketBot.** Reliez à la section « Sauver, recharger, fusionner » de la capsule 4.

**Ma réponse (une phrase) :** 

**Lien exact :** 

**Version ou date de la page :** 

**Ce que ça change pour TicketBot :** 

## D3 · Le papier LoRA

**Jour 2** · Dans le résumé du papier LoRA : de combien réduit-on les paramètres entraînables et le matériel nécessaire pour GPT-3 175B, par rapport au fine-tuning complet ? Y a-t-il une latence d’inférence en plus ?

> [!question]- Indice : où chercher
> arXiv 2106.09685 (page « abs »)

**Lien avec TicketBot.** Relisez la phrase « LoRA gèle le modèle et n’entraîne que de petites matrices » de la capsule 4.

**Ma réponse (une phrase) :** 

**Lien exact :** 

**Version ou date de la page :** 

**Ce que ça change pour TicketBot :** 

## D4 · Le papier QLoRA

**Jour 2** · Quelles sont les trois innovations de QLoRA citées dans le résumé ? Quel exploit annonce-t-il pour un modèle de 65 milliards de paramètres ?

> [!question]- Indice : où chercher
> arXiv 2305.14314 (page « abs »)

**Lien avec TicketBot.** Comparez avec ce que fait `load_in_4bit=True` dans les notebooks.

**Ma réponse (une phrase) :** 

**Lien exact :** 

**Version ou date de la page :** 

**Ce que ça change pour TicketBot :** 

## D5 · Unsloth et les hyperparamètres

**Jour 2** · Dans le guide des hyperparamètres LoRA d’Unsloth : quelle valeur de départ recommande-t-on pour le learning rate en LoRA/QLoRA, et combien d’époques ? Comment se comparent LoRA et QLoRA côté mémoire ? Et vous, qu’avez-vous mis dans le notebook 02 ?

> [!question]- Indice : où chercher
> unsloth.ai/docs : guide du fine-tuning, hyperparamètres LoRA

**Lien avec TicketBot.** Comparez avec `learning_rate`, `num_train_epochs`, `r` et `lora_alpha` du notebook 02.

**Ma réponse (une phrase) :** 

**Lien exact :** 

**Version ou date de la page :** 

**Ce que ça change pour TicketBot :** 

## D6 · bitsandbytes et NF4

**Jour 2** · Dans la documentation Transformers sur bitsandbytes : quel type de quantification 4 bits recommande-t-on pour entraîner un modèle de base en 4 bits ? Que peut-on entraîner quand les poids sont en 4 bits ?

> [!question]- Indice : où chercher
> huggingface.co/docs/transformers : quantification, bitsandbytes

**Lien avec TicketBot.** Reliez à `load_in_4bit=True` (notebook 01) et au « modèle compressé » de la capsule 4.

**Ma réponse (une phrase) :** 

**Lien exact :** 

**Version ou date de la page :** 

**Ce que ça change pour TicketBot :** 

## D7 · TRL et le format des données

**Jour 2** · Dans la documentation TRL de `SFTTrainer` : quels formats de jeux de données sont acceptés ? Comment limiter la perte aux réponses de l’assistant ? Comparez avec le format de `tickets_train.jsonl` et avec `train_on_responses_only` du notebook 02.

> [!question]- Indice : où chercher
> huggingface.co/docs/trl : SFT Trainer

**Lien avec TicketBot.** Regardez une ligne de `tickets_train.jsonl` : de quel format s’agit-il ?

**Ma réponse (une phrase) :** 

**Lien exact :** 

**Version ou date de la page :** 

**Ce que ça change pour TicketBot :** 

## D8 · vLLM et les adaptateurs LoRA

**Jour 3** · Dans la documentation vLLM sur les adaptateurs LoRA : quelles options de `vllm serve` activent les adaptateurs ? Comment un adaptateur apparaît-il pour le client, et comment le choisit-on dans une requête ? Comparez avec le notebook 04.

> [!question]- Indice : où chercher
> docs.vllm.ai : fonctionnalités, adaptateurs LoRA

**Lien avec TicketBot.** Relisez la commande `vllm serve` du notebook 04.

**Ma réponse (une phrase) :** 

**Lien exact :** 

**Version ou date de la page :** 

**Ce que ça change pour TicketBot :** 

## D9 · LangChain et la sortie structurée

**Jour 3** · Bonus. Quelle méthode la documentation LangChain recommande-t-elle pour obtenir des données structurées d’un modèle ? Quel lien avec le `PydanticOutputParser` de la capsule 3 ? Essayez-la avec `ChatOllama(model="gemma3:4b")` : que se passe-t-il ?

> [!question]- Indice : où chercher
> python.langchain.com/docs : « How to return structured data from a model »

**Lien avec TicketBot.** Notez votre constat, même si ça échoue : c’est une information utile.

**Ma réponse (une phrase) :** 

**Lien exact :** 

**Version ou date de la page :** 

**Ce que ça change pour TicketBot :** 
