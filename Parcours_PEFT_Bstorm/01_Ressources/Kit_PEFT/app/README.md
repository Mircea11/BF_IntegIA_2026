# Atelier Fine-tuning · application

Interface unique pour tous les exercices : Connexion, Chat, Duel, TicketBot, Évaluation.
Elle se connecte à n'importe quel serveur compatible OpenAI.

```bash
pip install -r requirements.txt
python app.py              # http://localhost:7860
python app.py --share      # lien public (Colab)
```

| Serveur | URL | Modèle de base | Modèle fine-tuné |
|---|---|---|---|
| vLLM (notebook 04) | `http://localhost:8000/v1` | `unsloth/Qwen2.5-1.5B-Instruct` | `ticketbot` |
| Ollama (GGUF du notebook 03) | `http://localhost:11434/v1` | `qwen2.5:1.5b` | `ticketbot` |
| LM Studio | `http://localhost:1234/v1` | nom affiché dans LM Studio | idem |

Variables d'environnement facultatives : `LLM_BASE_URL`, `LLM_API_KEY`, `MODELE_BASE`, `MODELE_FT`.
Le jeu de test par défaut est `../donnees/tickets_test.jsonl`.
