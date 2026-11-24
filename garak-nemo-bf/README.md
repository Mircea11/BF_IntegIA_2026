# Garak & NeMo Guardrails — v3.0
24/11/2026 | AIS | `/home/bm/formation/garak-nemo-bf`

## Progression
- J1 : installation et risques LLM. Docker et Qwen lancés sur 8080 (confirmation utilisateur). Santé API et Python à vérifier. Reprise : PDF p.57.
- J2 : Storm, scan Garak, premiers rails.
- J3 : politique de sécurité, comparaison des scans, faux positifs et latence.

## Reprise immédiate (Bash)
```bash
cd /home/bm/formation/garak-nemo-bf
curl http://127.0.0.1:8080/health
python3 --version
```
Attendu : `{"status":"ok"}` ; Python 3.11–3.13. Versions du cours : Garak 0.17.1, NeMo Guardrails 0.25.0. Environnement Python dédié, installation à vérifier.

## Méthode
- Réponses condensées ; une étape vérifiable à la fois ; distinguer Bash et Python.
- ChatGPT : apprentissage et diagnostic. Codex : modifications et tests ciblés.
- Checkpoint toutes les 1 h 30 de travail ; noter résultat, blocage, prochaine action.
- Git push à 11h45 et 15h45 (heure de Bruxelles), après vérification du diff et des fichiers sensibles. Ne pas pousser de modèles, venv ou secrets.
- Ne pas modifier Calorvia. Tests sur le laboratoire local uniquement.
- Compétences : vu / assisté / autonome / prouvé. Ne pas confondre installation et maîtrise.
- Documentation minimale : README et AGENTS uniquement ; versionner les changements dans Git, sans multiplier les copies.

## Dernier checkpoint
24/11 : modèle lancé selon utilisateur. Prochaine étape : vérifier API et Python. Aucun scan ni rail validé.
