# Chasse à la documentation · corrigé

> **À ouvrir après avoir répondu.** Ces réponses résument ce que disent les pages officielles listées ci-dessous. Ces pages évoluent : **vérifiez dans la version que vous utilisez**, et notez votre propre version dans votre fiche de recherche.

## D1 · LoRA dans la doc PEFT

**Question.** Dans la documentation Hugging Face PEFT, que contrôlent `r`, `lora_alpha` et `target_modules` dans `LoraConfig` ? Quelles valeurs le paramètre `bias` accepte-t-il ?

**Source.** <https://huggingface.co/docs/peft/main/conceptual_guides/lora>

**Réponse.**
- `r` : le rang des matrices de mise à jour. Plus il est petit, moins il y a de paramètres entraînables.
- `lora_alpha` : le facteur d’échelle de LoRA.
- `target_modules` : les modules (par exemple les blocs d’attention) qui reçoivent les matrices de mise à jour.
- `bias` accepte `'none'`, `'all'` ou `'lora_only'` (faut-il entraîner les biais).

## D2 · Fusionner un adaptateur

**Question.** Après l’entraînement, quelle est la différence entre `merge_adapter()`, `merge_and_unload()` et `unload()` ?

**Source.** <https://huggingface.co/docs/peft/main/conceptual_guides/lora>

**Réponse.**
- `merge_adapter()` fusionne les couches LoRA dans le modèle de base tout en gardant le `PeftModel` : on peut défusionner ensuite.
- `merge_and_unload()` fusionne et rend le modèle de base ; elle ne garde pas les poids de l’adaptateur en mémoire.
- `unload()` rend le modèle de base **sans** fusion : on retrouve le modèle d’origine.
- Selon la version de la doc, les détails de ces trois méthodes figurent dans le guide conceptuel ou dans le guide pratique LoRA : notez la version consultée.

## D3 · Le papier LoRA

**Question.** Dans le résumé du papier LoRA : de combien réduit-on les paramètres entraînables et le matériel nécessaire pour GPT-3 175B, par rapport au fine-tuning complet ? Y a-t-il une latence d’inférence en plus ?

**Source.** <https://arxiv.org/abs/2106.09685>

**Réponse.**
- Les paramètres entraînables sont divisés par environ 10 000 et le matériel nécessaire par environ 3, par rapport au fine-tuning complet de GPT-3 175B.
- Pas de latence d’inférence supplémentaire : on peut fusionner les matrices avec les poids d’origine au déploiement.

## D4 · Le papier QLoRA

**Question.** Quelles sont les trois innovations de QLoRA citées dans le résumé ? Quel exploit annonce-t-il pour un modèle de 65 milliards de paramètres ?

**Source.** <https://arxiv.org/abs/2305.14314>

**Réponse.**
- Trois innovations : le type 4 bits NormalFloat (NF4), la double quantification, les optimiseurs paginés (paged optimizers).
- Fine-tuner un modèle de 65 milliards de paramètres sur un seul GPU de 48 Go, en conservant la performance d’un fine-tuning 16 bits.

## D5 · Unsloth et les hyperparamètres

**Question.** Dans le guide des hyperparamètres LoRA d’Unsloth : quelle valeur de départ recommande-t-on pour le learning rate en LoRA/QLoRA, et combien d’époques ? Comment se comparent LoRA et QLoRA côté mémoire ? Et vous, qu’avez-vous mis dans le notebook 02 ?

**Source.** <https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide>

**Réponse.**
- Valeur de départ recommandée pour le learning rate en LoRA/QLoRA : 2e-4 (le notebook 02 utilise cette valeur).
- Époques : la page consultée à la préparation recommande 1 à 3 ; au-delà, le gain diminue et le surapprentissage guette (le notebook 02 en fait 2).
- LoRA (16 bits) est un peu plus rapide et un peu plus précis ; QLoRA (4 bits) consomme environ 4 fois moins de mémoire GPU.
- Les pages Unsloth évoluent vite : notez la date de consultation.

## D6 · bitsandbytes et NF4

**Question.** Dans la documentation Transformers sur bitsandbytes : quel type de quantification 4 bits recommande-t-on pour entraîner un modèle de base en 4 bits ? Que peut-on entraîner quand les poids sont en 4 bits ?

**Source.** <https://huggingface.co/docs/transformers/quantization/bitsandbytes>

**Réponse.**
- NF4 (NormalFloat 4 bits, issu du papier QLoRA) est le type recommandé pour entraîner un modèle de base en 4 bits.
- Avec des poids 8 bits ou 4 bits, on n’entraîne que des paramètres supplémentaires (les adaptateurs LoRA), pas les poids quantifiés eux-mêmes.

## D7 · TRL et le format des données

**Question.** Dans la documentation TRL de `SFTTrainer` : quels formats de jeux de données sont acceptés ? Comment limiter la perte aux réponses de l’assistant ? Comparez avec le format de `tickets_train.jsonl` et avec `train_on_responses_only` du notebook 02.

**Source.** <https://huggingface.co/docs/trl/sft_trainer>

**Réponse.**
- `SFTTrainer` accepte des jeux de données de modélisation du langage ou « prompt-completion », en format standard ou conversationnel.
- `tickets_train.jsonl` est au format conversationnel : une liste de messages avec les rôles `system`, `user`, `assistant`.
- Pour ne calculer la perte que sur la réponse de l’assistant : TRL propose l’option `assistant_only_loss` de `SFTConfig` (voir la doc de votre version) ; Unsloth propose `train_on_responses_only`, utilisée dans le notebook 02.
- Les noms de réglages de TRL changent d’une version à l’autre : vérifiez dans la version installée.

## D8 · vLLM et les adaptateurs LoRA

**Question.** Dans la documentation vLLM sur les adaptateurs LoRA : quelles options de `vllm serve` activent les adaptateurs ? Comment un adaptateur apparaît-il pour le client, et comment le choisit-on dans une requête ? Comparez avec le notebook 04.

**Source.** <https://docs.vllm.ai/en/stable/features/lora/>

**Réponse.**
- `--enable-lora` active les adaptateurs ; `--lora-modules nom=chemin` déclare chaque adaptateur ; d’autres réglages existent (`max_loras`, `max_lora_rank`, `max_cpu_loras`).
- Chaque adaptateur apparaît comme un modèle de plus dans `/v1/models`, à côté du modèle de base.
- On le choisit avec le paramètre `model` de la requête, comme n’importe quel autre modèle.

## D9 · LangChain et la sortie structurée

**Question.** Bonus. Quelle méthode la documentation LangChain recommande-t-elle pour obtenir des données structurées d’un modèle ? Quel lien avec le `PydanticOutputParser` de la capsule 3 ? Essayez-la avec `ChatOllama(model="gemma3:4b")` : que se passe-t-il ?

**Source.** <https://python.langchain.com/docs/how_to/structured_output>

**Réponse.**
- La doc présente `with_structured_output()` comme la façon la plus simple et la plus fiable d’obtenir des sorties structurées, avec les modèles qui la prennent en charge.
- Elle remplace le couple « parser + instructions de format » quand le modèle la prend en charge ; le résultat de votre essai avec `gemma3:4b` est votre propre constat (pas de réponse unique).

## Et si votre réponse est différente ?

C’est une information utile : comparez la version de la page, la version de la bibliothèque installée, puis testez dans un notebook. Notez l’écart dans votre journal de bord.
