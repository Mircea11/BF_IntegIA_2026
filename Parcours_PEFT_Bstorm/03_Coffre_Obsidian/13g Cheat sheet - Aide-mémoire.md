# Cheat sheet · Aide-mémoire

← [[13f Cheat sheet - Évaluer et servir (notebooks 03 et 04)]] · [[13 Cheat sheet - Sommaire|Sommaire]]

## Les réglages à connaître

| Réglage | Valeur du parcours | Effet |
|---|---|---|
| `load_in_4bit` | `True` | Modèle de base sur 4 bits : QLoRA, 4 fois moins de mémoire |
| `max_seq_length` | 1024 (kit) · 2048 (capsule 4) | Longueur maximale d’une conversation |
| `r` | 16 | Capacité de l’adaptateur |
| `lora_alpha` | 16 | Intensité (effet ∝ α / r) |
| `target_modules` | 7 projections (attention + MLP) | Couches adaptées |
| `per_device_train_batch_size` × `gradient_accumulation_steps` | 2 × 4 = 8 | Taille de lot effective |
| `num_train_epochs` | 2 | Passages sur les données |
| `learning_rate` | `2e-4` | Pas d’apprentissage |
| `optim` | `adamw_8bit` | Optimiseur économe en mémoire |
| `random_state` / `seed` | 3407 | Reproductibilité |

**Choisir la technique**

| Si… | Alors… |
|---|---|
| Les connaissances changent souvent, ou il faut **citer des sources** | RAG |
| Il faut un **format** ou un **ton** précis, avec quelques exemples | Exemples dans le prompt (few-shot) |
| Un comportement doit être **stable à grande échelle**, le prompt devient trop long | Fine-tuning (LoRA / QLoRA) |
| Dans **tous** les cas | Schéma Pydantic + ligne de base + mesure |

> [!tip] À retenir
> Le RAG apporte des **connaissances**, le fine-tuning apporte un **comportement**.

## Quand ça casse · ports, adresses, réflexes

| Symptôme | Piste |
|---|---|
| `Connection refused` sur `localhost:11434` | Ollama n’est pas lancé : `ollama list` |
| Modèle introuvable | `ollama pull gemma3:4b` ; nom exact dans `ollama list` |
| `ModuleNotFoundError` | Bibliothèque manquante : `pip install …`, puis redémarrer le noyau |
| `OutputParserException` / JSON invalide | Regarder la sortie brute avant le parser |
| `ValidationError` (Pydantic) | Le modèle a inventé une valeur : le schéma a fait son travail |
| `CUDA out of memory` (Colab) | Redémarrer ; réduire `per_device_train_batch_size` ou `max_seq_length` |
| Colab se réinitialise | Les fichiers disparaissent : télécharger `lora_ticketbot.zip` tout de suite |
| vLLM ne démarre pas | Nouvelle session Colab ; lire `vllm.log` |

| Service | Adresse |
|---|---|
| Ollama | `http://localhost:11434` · API OpenAI : `/v1` |
| vLLM | `http://localhost:8000/v1` |
| LM Studio | `http://localhost:1234/v1` |
| Application Gradio du kit | `http://localhost:7860` |

**La méthode en cinq gestes**
1. Lire l’erreur **en entier**, en commençant par la dernière ligne.
2. Isoler : quelle cellule, quelle donnée ?
3. Chercher le nom exact dans la **documentation officielle**.
4. Changer **une** chose, relancer.
5. Noter l’erreur, la cause et la solution dans le journal.

← [[13f Cheat sheet - Évaluer et servir (notebooks 03 et 04)]] · [[13 Cheat sheet - Sommaire|Sommaire]]
