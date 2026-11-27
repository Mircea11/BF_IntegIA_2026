# Cheat sheet · Entraîner

← [[13d Cheat sheet - LoRA et QLoRA]] · [[13 Cheat sheet - Sommaire|Sommaire]] · [[13f Cheat sheet - Évaluer et servir (notebooks 03 et 04)]] →

## Notebook 01 · charger et mesurer

**Vérifier le GPU (Colab)** · *Notebook 01 · cellule 1*

```python
# ⏱️ 2 à 3 minutes. Exécution > Modifier le type d'exécution > GPU T4
!pip install -q unsloth
import torch; print(torch.cuda.get_device_name(0), "·", round(torch.cuda.get_device_properties(0).total_memory/1e9, 1), "Go")
```

**Charger le modèle en 4 bits** · *Notebook 01 · cellule 2*

```python
from unsloth import FastLanguageModel
MODELE = "unsloth/Qwen2.5-1.5B-Instruct"   # 1,5 milliard de paramètres
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name=MODELE, max_seq_length=1024, load_in_4bit=True, dtype=None)   # dtype=None : auto (float16 sur T4)
print(f"Mémoire GPU utilisée : {torch.cuda.memory_allocated()/1e9:.2f} Go")
```

**Tokens et chat template** · *Notebook 01 · cellules 6 et 8*

```python
phrase = "Ma Box Fibre ne fonctionne plus depuis ce matin."
ids = tokenizer(phrase)["input_ids"]
print(len(ids), "tokens :", [tokenizer.decode([i]) for i in ids])

msgs = [{"role": "system", "content": "Tu es TicketBot."},
        {"role": "user", "content": "Ma Box Fibre ne marche plus."},
        {"role": "assistant", "content": '{"categorie": "technique"}'}]
print(tokenizer.apply_chat_template(msgs, tokenize=False))
```

**Les fonctions du kit : `charger`, `generer`, `extraire_json`, `evaluer`** · *Notebook 01 · cellule 11*

```python
import json, re, time
SYSTEM = ("Tu es TicketBot. Tu lis un message client et tu réponds UNIQUEMENT par un objet JSON "
          "avec les clés : categorie, priorite, produit, resume, action.")

def charger(chemin):
    lignes = [json.loads(l)["messages"] for l in open(chemin, encoding="utf-8") if l.strip()]
    return [(m[1]["content"], json.loads(m[2]["content"])) for m in lignes]

def generer(model, tokenizer, ticket, system=SYSTEM, max_new_tokens=150):
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": ticket}]
    texte = tokenizer.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    enc = tokenizer(texte, return_tensors="pt").to("cuda")
    out = model.generate(**enc, max_new_tokens=max_new_tokens, do_sample=False)
    return tokenizer.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True)

def extraire_json(t):
    m = re.search(r"\{.*\}", t or "", re.S)
    try: return json.loads(m.group(0)) if m else None
    except json.JSONDecodeError: return None

def evaluer(model, tokenizer, data, system=SYSTEM):
    sc = {"json": 0, "categorie": 0, "priorite": 0, "action": 0}
    for ticket, attendu in data:
        d = extraire_json(generer(model, tokenizer, ticket, system)) or {}
        sc["json"] += bool(d)
        for k in ("categorie", "priorite", "action"):
            sc[k] += str(d.get(k, "")).strip().lower() == attendu[k]
    return {k: f"{100*v/len(data):.0f} %" for k, v in sc.items()}
```

**Générer, puis mesurer la ligne de base** · *Notebook 01 · cellules 12 et 14*

```python
FastLanguageModel.for_inference(model)   # active le mode génération rapide d'Unsloth
ticket = "Bonjour, j'ai été prélevé deux fois ce mois-ci pour mon Forfait Mobile. C'est urgent !"
print(generer(model, tokenizer, ticket))

test = charger("tickets_test.jsonl")[:30]
t0 = time.time(); base = evaluer(model, tokenizer, test)
print(base, f"· {time.time()-t0:.0f} s")
```

## Notebook 02 · ajouter LoRA et préparer les données

**Les adaptateurs LoRA** · *Notebook 02 · cellule 4*

```python
model = FastLanguageModel.get_peft_model(
    model, r=16, lora_alpha=16, lora_dropout=0, bias="none",
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    use_gradient_checkpointing="unsloth", random_state=3407)
model.print_trainable_parameters()   # ≈ 18 M sur 1,5 Md : environ 1 %
```

**Les données au format chat** · *Notebook 02 · cellule 7*

```python
from datasets import load_dataset
ds = load_dataset("json", data_files="tickets_train.jsonl", split="train")
ds = ds.map(lambda b: {"text": [tokenizer.apply_chat_template(m, tokenize=False) for m in b["messages"]]}, batched=True)
print(len(ds), "exemples\n"); print(ds[0]["text"])
```

**Le trainer** · *Notebook 02 · cellule 9*

```python
from trl import SFTTrainer, SFTConfig
from unsloth.chat_templates import train_on_responses_only

trainer = SFTTrainer(
    model=model, processing_class=tokenizer, train_dataset=ds,
    args=SFTConfig(
        dataset_text_field="text",
        per_device_train_batch_size=2, gradient_accumulation_steps=4,
        num_train_epochs=2, learning_rate=2e-4, warmup_steps=5,
        lr_scheduler_type="linear", optim="adamw_8bit", weight_decay=0.01,
        logging_steps=5, seed=3407, output_dir="outputs", report_to="none"))
trainer = train_on_responses_only(trainer,
    instruction_part="<|im_start|>user\n", response_part="<|im_start|>assistant\n")
```

**À retenir**
- Les fichiers d’entraînement sont au format **conversation** : système, utilisateur, assistant.
- `apply_chat_template` met chaque conversation au **format exact** attendu par le modèle.
- `train_on_responses_only` : la perte ne porte que sur la réponse de l’assistant.
- `model.print_trainable_parameters()` doit afficher **environ 1 %** des paramètres.

> [!tip] À retenir
> Le **jeu de test reste séparé** : ne l’utilisez jamais pour entraîner.

## Notebook 02 · entraîner, lire, sauver

**Entraîner** · *Notebook 02 · cellule 10*

```python
# ⏱️ 3 à 6 minutes sur T4
stats = trainer.train()
print(f"{stats.metrics['train_runtime']:.0f} s · pic mémoire {torch.cuda.max_memory_reserved()/1e9:.1f} Go")
```

**La courbe de perte** · *Notebook 02 · cellule 12*

```python
import matplotlib.pyplot as plt
h = [x for x in trainer.state.log_history if "loss" in x]
plt.plot([x["step"] for x in h], [x["loss"] for x in h], marker="o"); plt.xlabel("pas"); plt.ylabel("perte"); plt.title("Perte d'entraînement"); plt.show()
```

**Avant / après sur un même ticket** · *Notebook 02 · cellule 15*

```python
FastLanguageModel.for_inference(model)
ticket = "Bonjour, mon compte Application a été bloqué. Je suis indépendant, je perds de l'argent."
with model.disable_adapter():
    print("BASE      :", generer(model, tokenizer, ticket))
print("FINE-TUNÉ :", generer(model, tokenizer, ticket))
```

**Sauver l’adaptateur et le télécharger** · *Notebook 02 · cellule 18*

```python
model.save_pretrained("lora_ticketbot"); tokenizer.save_pretrained("lora_ticketbot")
!du -sh lora_ticketbot && zip -qr lora_ticketbot.zip lora_ticketbot
from google.colab import files; files.download("lora_ticketbot.zip")
```

**À retenir**
- Entraînement : 3 à 6 minutes sur un T4.
- La perte doit **baisser** ; si elle remonte ou reste plate, regardez les données et le learning rate.
- `with model.disable_adapter():` donne la réponse du **modèle de base**, pour comparer.
- **Téléchargez `lora_ticketbot.zip`** : la session Colab ne garde rien.

> [!warning] Attention
> Un seul réglage à la fois (`r`, learning rate, époques…), et une ligne dans le tableau d’expériences à chaque essai.

← [[13d Cheat sheet - LoRA et QLoRA]] · [[13 Cheat sheet - Sommaire|Sommaire]] · [[13f Cheat sheet - Évaluer et servir (notebooks 03 et 04)]] →
