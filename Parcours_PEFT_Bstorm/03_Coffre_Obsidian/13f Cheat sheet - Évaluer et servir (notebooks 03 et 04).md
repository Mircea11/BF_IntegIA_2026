# Cheat sheet · Évaluer et servir

← [[13e Cheat sheet - Entraîner (notebooks 01 et 02)]] · [[13 Cheat sheet - Sommaire|Sommaire]] · [[13g Cheat sheet - Aide-mémoire]] →

## Notebook 03 · évaluer

**Base contre fine-tuné sur 60 tickets** · *Notebook 03 · cellule 6*

```python
test = charger("tickets_test.jsonl")
with model.disable_adapter():
    r_base = evaluer(model, tokenizer, test)
r_ft = evaluer(model, tokenizer, test)
import pandas as pd
pd.DataFrame({"Base": r_base, "Fine-tuné": r_ft})
```

**Où le modèle se trompe** · *Notebook 03 · cellules 8 et 9*

```python
erreurs = []
for ticket, att in test:
    d = extraire_json(generer(model, tokenizer, ticket)) or {}
    for k in ("categorie", "priorite", "action"):
        if d.get(k) != att[k]:
            erreurs.append({"ticket": ticket[:80], "champ": k, "attendu": att[k], "obtenu": d.get(k)})
df = pd.DataFrame(erreurs); print(len(df), "erreurs"); df.head(15)

df.groupby(["champ", "attendu", "obtenu"]).size().sort_values(ascending=False).head(10) if len(df) else "Aucune erreur 🎉"
```

**Test de robustesse** · *Notebook 03 · cellule 11*

```python
mes_tickets = [
    "slt ma tv+ marche pu sa fai 5 jour",
    "Hello, I was charged twice for my mobile plan.",
    "Ma Box Fibre est lente ET ma facture a doublé.",
    "Quelle est la capitale de la Belgique ?",
    "",   # à vous
]
for t in mes_tickets:
    if t: print(t, "\n  →", generer(model, tokenizer, t), "\n")
```

**À retenir**
- Un score global **cache** les habitudes du modèle : regardez les erreurs, regroupées par champ, valeur attendue, valeur obtenue.
- Une erreur **systématique** (toujours la même confusion) se corrige par les données ; une erreur isolée, rarement.
- Testez des cas que le jeu de test ne contient pas : fautes, anglais, deux problèmes, hors sujet, ticket vide.

> [!tip] À retenir
> Le projet final reprend exactement cette démarche, avec un contrôle de plus : `statut = humain` quand la fiche n’est pas fiable.

## Livrer : trois formats

**Modèle fusionné 16 bits (≈ 1 min)** · *Notebook 03 · cellule 13*

```python
# Modèle fusionné (≈ 1 minute)
model.save_pretrained_merged("ticketbot_merged", tokenizer, save_method="merged_16bit")
!du -sh ticketbot_merged
```

**GGUF pour Ollama (5 à 10 min)** · *Notebook 03 · cellule 14*

```python
# GGUF pour Ollama (⏱️ 5 à 10 minutes : Unsloth compile llama.cpp la première fois)
model.save_pretrained_gguf("ticketbot_gguf", tokenizer, quantization_method="q4_k_m")
!ls -lh ticketbot_gguf
```

**Le `Modelfile` pour Ollama** · *Notebook 03 · cellule 15*

```python
# Modelfile pour Ollama : à télécharger avec le .gguf
gguf = [f for f in os.listdir("ticketbot_gguf") if f.endswith(".gguf")][0]
open("ticketbot_gguf/Modelfile", "w").write(f"""FROM ./{gguf}
PARAMETER temperature 0
SYSTEM \"\"\"{SYSTEM}\"\"\"
""")
print(open("ticketbot_gguf/Modelfile").read())
# Puis, sur votre PC :  ollama create ticketbot -f Modelfile   et   ollama run ticketbot
```

![[Schema_trois_facons_de_livrer.png]]
*Trois façons de livrer un fine-tuning*

## Notebook 04 · servir avec vLLM

**Démarrer le serveur avec l’adaptateur** · *Notebook 04 · cellule 2*

```python
# Démarrage du serveur en arrière-plan (--dtype half : le T4 ne gère pas le bfloat16)
cmd = ("vllm serve unsloth/Qwen2.5-1.5B-Instruct"
       " --enable-lora --lora-modules ticketbot=/content/lora_ticketbot --max-lora-rank 64"
       " --dtype half --max-model-len 2048 --gpu-memory-utilization 0.85 --port 8000")
!nohup {cmd} > vllm.log 2>&1 &

import time, requests
for _ in range(90):
    try:
        if requests.get("http://localhost:8000/health").ok: print("✅ vLLM prêt"); break
    except Exception: pass
    time.sleep(5)
else:
    print("⏳ Pas encore prêt : regardez vllm.log"); print(open("vllm.log").read()[-2000:])
```

**Lister les modèles servis** · *Notebook 04 · cellule 3*

```python
!curl -s localhost:8000/v1/models | python -m json.tool | grep '"id"'
```

**Appeler le modèle comme une API OpenAI** · *Notebook 04 · cellule 5*

```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:8000/v1", api_key="x")
SYSTEM = ("Tu es TicketBot. Tu lis un message client et tu réponds UNIQUEMENT par un objet JSON "
          "avec les clés : categorie, priorite, produit, resume, action.")
r = client.chat.completions.create(model="ticketbot", temperature=0, messages=[
    {"role": "system", "content": SYSTEM},
    {"role": "user", "content": "Mon colis TV+ est marqué livré mais je n'ai rien reçu."}])
print(r.choices[0].message.content)
```

![[Schema_vLLM_adaptateurs.png]]
*vLLM : un modèle de base, plusieurs adaptateurs, une API*

**À retenir**
- `--enable-lora --lora-modules nom=chemin` expose l’adaptateur comme un **modèle de plus**.
- `--dtype half` : le T4 ne gère pas `bfloat16`.
- `/v1/models` doit lister **deux** modèles : le modèle de base et `ticketbot`.
- Si le serveur ne démarre pas : `vllm.log`.

← [[13e Cheat sheet - Entraîner (notebooks 01 et 02)]] · [[13 Cheat sheet - Sommaire|Sommaire]] · [[13g Cheat sheet - Aide-mémoire]] →
