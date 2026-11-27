# Cheat sheet · LoRA et QLoRA

← [[13c Cheat sheet - Exemples, Pydantic, mesure]] · [[13 Cheat sheet - Sommaire|Sommaire]] · [[13e Cheat sheet - Entraîner (notebooks 01 et 02)]] →

## LoRA et QLoRA · configurer

**Imports de la capsule** · *Capsule 4 · cellule « Mise en place »*

```python
import os, tempfile
import torch
from transformers import AutoModelForCausalLM, Qwen2Config, BitsAndBytesConfig
from peft import LoraConfig, get_peft_model, PeftModel
```

**La configuration LoRA et ses paramètres entraînables** · *Capsule 4 · cellule 7 (`jouet()` : petit modèle de démonstration, défini plus haut)*

```python
def params_lora(entree, sortie, r):
    return r * (entree + sortie)

config = LoraConfig(
    r=8,
    lora_alpha=16,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    lora_dropout=0.0,
    bias="none",
    task_type="CAUSAL_LM",
)
modele = get_peft_model(jouet(), config)
entrainables = sum(p.numel() for p in modele.parameters() if p.requires_grad)
total = sum(p.numel() for p in modele.parameters())
print(params_lora(1536, 1536, 16))
print(f"{entrainables:,} entraînables sur {total:,} ({100 * entrainables / total:.2f} %)")
```

**La configuration 4 bits (QLoRA)** · *Capsule 4 · cellule 13*

```python
config_4bits = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.bfloat16,
)

def memoire_go(milliards, bits):
    return milliards * bits / 8

go_16 = memoire_go(1.5, 16)
go_4 = memoire_go(1.5, 4)
rapport = go_16 / go_4
print(go_16, "Go →", go_4, "Go : rapport", rapport)
```

![[Capsule4_LoRA_QLoRA_carte_mentale.png]]
*Carte mentale · capsule 4*

| Réglage | Ce qu’il contrôle |
|---|---|
| `r` | Le rang : la taille des petites matrices (capacité de l’adaptateur) |
| `lora_alpha` | L’intensité de la modification (effet proportionnel à `lora_alpha / r`) |
| `target_modules` | Les couches qui reçoivent un adaptateur |
| `lora_dropout` | Régularisation (0 pour commencer) |
| `load_in_4bit` | Le modèle de base est stocké sur 4 bits : QLoRA |

## LoRA et QLoRA · sauver, recharger, fusionner

**Sauver l’adaptateur, le recharger, le fusionner** · *Capsule 4 · cellule 18*

```python
dossier = tempfile.mkdtemp()
m_demo.save_pretrained(dossier)                                              # 1) sauver l'adaptateur seul
print("Fichiers sauvés :", sorted(os.listdir(dossier)))
poids_adaptateur = os.path.getsize(os.path.join(dossier, "adapter_model.safetensors"))
poids_base = sum(p.numel() for p in jouet().parameters()) * 4               # float32 : 4 octets par poids
print(f"Adaptateur : {poids_adaptateur:,} octets · modèle de base : {poids_base:,} octets ({100 * poids_adaptateur / poids_base:.1f} %)")

ids = torch.randint(0, 512, (1, 16), generator=torch.Generator().manual_seed(5))
with torch.no_grad():
    sortie_avant = m_demo(input_ids=ids).logits
    recharge = PeftModel.from_pretrained(jouet(), dossier)                  # 2) recharger : base + adaptateur
    sortie_recharge = recharge(input_ids=ids).logits
    fusionne = recharge.merge_and_unload()                                  # 3) fusionner (renvoie un NOUVEAU modèle : on le récupère)
    sortie_fusion = fusionne(input_ids=ids).logits

print("Rechargé = d'origine ?", torch.allclose(sortie_avant, sortie_recharge, atol=1e-5))
print("Fusionné = d'origine ?", torch.allclose(sortie_avant, sortie_fusion, atol=1e-4))
print("Type après fusion :", type(fusionne).__name__, "(un modèle ordinaire, plus d'adaptateur à gérer)")
```

**À retenir**
- On **sauve l’adaptateur seul** (quelques Mo), pas le modèle.
- `PeftModel.from_pretrained(base, dossier)` : base + adaptateur.
- `merge_and_unload()` **renvoie un nouveau modèle** : il faut récupérer le résultat.

| Format de livraison | Pour quoi faire |
|---|---|
| Adaptateur | Quelques Mo ; servi avec vLLM à côté du modèle de base |
| Modèle fusionné 16 bits | Modèle autonome (vLLM, Transformers) |
| GGUF | Ollama, LM Studio : un PC sans GPU |

## LoRA et QLoRA · la recette Unsloth

**La recette Unsloth complète** · *Capsule 4 · cellule 22 (`dataset_factice` : un jeu de données de démonstration)*

```python
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit",
    max_seq_length=2048,
    dtype=None,
    load_in_4bit=True,
)
model = FastLanguageModel.get_peft_model(
    model,
    r=16,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    lora_alpha=16,
    lora_dropout=0,
    bias="none",
    use_gradient_checkpointing="unsloth",
    random_state=3407,
)
args = SFTConfig(
    dataset_text_field="text",
    per_device_train_batch_size=2,
    gradient_accumulation_steps=4,
    warmup_steps=5,
    num_train_epochs=2,
    learning_rate=2e-4,
    logging_steps=1,
    optim="adamw_8bit",
    weight_decay=0.01,
    lr_scheduler_type="linear",
    seed=3407,
    output_dir="sorties",
    report_to="none",
)
trainer = SFTTrainer(model=model, processing_class=tokenizer, train_dataset=dataset_factice, args=args)
trainer = train_on_responses_only(trainer, instruction_part="<|im_start|>user\n", response_part="<|im_start|>assistant\n")
trainer.train()
FastLanguageModel.for_inference(model)
model.save_pretrained("adaptateur_ticketbot")
tokenizer.save_pretrained("adaptateur_ticketbot")
model.save_pretrained_merged("ticketbot_fusionne", tokenizer, save_method="merged_16bit")
```

**La recette, dans l’ordre**
1. **Charger** le modèle en 4 bits (`FastLanguageModel.from_pretrained`)
2. **Ajouter LoRA** (`get_peft_model` : `r`, `lora_alpha`, `target_modules`)
3. **Configurer** l’entraînement (`SFTConfig`)
4. **Entraîner** sur les réponses seulement (`train_on_responses_only`)
5. **Passer en inférence** (`for_inference`) et **sauver** (adaptateur, fusionné)

> [!tip] À retenir
> `train_on_responses_only` : le modèle apprend à **répondre**, pas à recopier la question.

## Les schémas à connaître

![[Schema_LoRA_W_plus_BA.png]]
*LoRA : on gèle W, on entraîne deux petites matrices*

![[Schema_quantification_4_bits.png]]
*Quantifier : 4 bits au lieu de 16*

![[Schema_fine_tuning_complet_16_octets.png]]
*Le fine-tuning complet : 16 octets par paramètre*

![[Schema_QLoRA_memoire.png]]
*QLoRA : la mémoire nécessaire*

← [[13c Cheat sheet - Exemples, Pydantic, mesure]] · [[13 Cheat sheet - Sommaire|Sommaire]] · [[13e Cheat sheet - Entraîner (notebooks 01 et 02)]] →
