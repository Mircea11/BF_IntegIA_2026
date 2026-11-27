# Si ça casse

Une erreur n’est pas un échec : c’est la meilleure façon de comprendre. Méthode : **lire**, **isoler**, **chercher dans la documentation**, **noter** dans le [[08 Journal de bord]].

## Méthode
1. Lisez le message d’erreur **en entier**, en commençant par la dernière ligne.
2. Isolez : dans quelle cellule, avec quelle donnée ?
3. Cherchez le nom exact de l’erreur ou du paramètre dans la documentation officielle ([[07 Chasse à la documentation]]).
4. Changez **une** chose, puis relancez.
5. Notez l’erreur, la cause et la solution dans le journal.

## Les pannes classiques
| Symptôme | Piste |
|---|---|
| `Connection refused` vers `localhost:11434` | Ollama n’est pas lancé. Lancez-le puis vérifiez avec `ollama list`. |
| Le modèle `gemma3:4b` est introuvable | `ollama pull gemma3:4b` |
| `ModuleNotFoundError` | Il manque une bibliothèque : voir la commande d’installation dans [[11 Guide pratique - installer et ouvrir]]. Redémarrez le noyau Jupyter après l’installation. |
| Le téléchargement du modèle d’embeddings est lent ou bloqué | Il se fait une seule fois (≈ 90 Mo) ; vérifiez la connexion. |
| La sortie du modèle n’est pas un JSON valide | Regardez la sortie brute avant le parser : c’est le sujet des capsules 1 et 3. |
| Colab : `CUDA out of memory` | Redémarrez la session, puis réduisez `per_device_train_batch_size` ou `max_seq_length`. |
| Colab : la session se réinitialise | Les fichiers disparaissent : téléchargez `lora_ticketbot.zip` dès que l’entraînement est fini. |
| vLLM ne démarre pas, ou la mémoire GPU est déjà prise | Ouvrez une **nouvelle** session Colab pour le notebook 04 ; lisez `vllm.log`. |
| Une cellule du kit échoue avec une version récente d’une bibliothèque | Unsloth, TRL et vLLM évoluent vite : lisez l’erreur, cherchez dans la doc de votre version, notez ce que vous avez trouvé. |

## Plan B : pas de GPU sur Colab
Un GPU gratuit n’est pas toujours disponible. Dans ce cas, les jours 2 et 3 restent utiles :
1. Lisez et annotez les notebooks 01 à 04 **sans les exécuter** : avant chaque cellule, écrivez ce que vous pensez voir comme sortie.
2. Terminez les quêtes D5 à D8 de [[07 Chasse à la documentation]] : ce sont celles qui parlent de ce que fait chaque notebook.
3. Refaites les séries `L` de `Entrainement_aveugle_LoRA.ipynb` qui vous manquent.
4. **Projet final** : dans `projet_final.ipynb`, mettez `BACKEND = "ollama"` : tout s’exécute sur votre PC avec `gemma3:4b` (la comparaison base / fine-tuné sera plate : dites-le dans la note de décision).
5. Écrivez la fiche d’une page de [[09 Mon bilan et mon plan TFF]] à partir de ce que vous avez lu et compris.
6. Réessayez Colab plus tard dans la journée, ou un autre jour, et notez-le dans le journal.

## Quand vous demandez de l’aide
Notez d’abord : l’erreur complète, la cellule, ce que vous avez essayé, ce que dit la doc. Une question posée sous cette forme est toujours plus facile à résoudre.
