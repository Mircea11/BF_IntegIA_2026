# Cheat sheet · Exemples, Pydantic, mesure

← [[13b Cheat sheet - RAG]] · [[13 Cheat sheet - Sommaire|Sommaire]] · [[13d Cheat sheet - LoRA et QLoRA]] →

## Exemples dans le prompt (few-shot)

**Le prompt système et les exemples** · *Capsule 3 · cellule 4*

```python
SYSTEME = ("Tu es TicketBot. Réponds uniquement en JSON avec les clés : categorie, priorite, produit, resume, action.\n"
           "Catégories : " + ", ".join(CATEGORIES) + ".\n"
           "Priorités : " + ", ".join(PRIORITES) + ".\n"
           "Actions : " + ", ".join(ACTIONS) + ".")

EXEMPLES = [
    {"message": "Ma facture est trop élevée ce mois-ci.",
     "fiche": '{"categorie": "facturation", "priorite": "moyenne", "produit": "Abonnement", "resume": "Facture jugée trop élevée", "action": "verifier_facture"}'},
    {"message": "Plus de connexion depuis hier, je ne peux plus travailler.",
     "fiche": '{"categorie": "technique", "priorite": "haute", "produit": "Box Fibre", "resume": "Perte de connexion bloquante", "action": "intervention_technicien"}'},
    {"message": "Mon colis n'est toujours pas arrivé.",
     "fiche": '{"categorie": "livraison", "priorite": "moyenne", "produit": "Box Fibre", "resume": "Colis en retard", "action": "relancer_transporteur"}'},
]
print(len(EXEMPLES), "exemples ·", len(SYSTEME), "caractères de consigne")
```

**Le prompt few-shot** · *Capsule 3 · cellule 6 (`evaluer`, `tableau` et `score_simple` sont définis plus haut)*

```python
exemple_prompt = ChatPromptTemplate.from_messages([("human", "{message}"), ("ai", "{fiche}")])
few_shot = FewShotChatMessagePromptTemplate(examples=EXEMPLES, example_prompt=exemple_prompt)
prompt_fs = ChatPromptTemplate.from_messages([("system", SYSTEME), few_shot, ("human", "{message}")])
chain_fs = prompt_fs | llm | parser_json
score_fs = evaluer(chain_fs)
tableau({"prompt simple": score_simple, "+ few-shot": score_fs})
```

![[Capsule3_FewShot_Pydantic_carte_mentale.png]]
*Carte mentale · capsule 3*

**À retenir**
- **Few-shot** : quelques exemples dans le prompt montrent le format et le comportement.
- `FewShotChatMessagePromptTemplate` insère les exemples entre le message système et la question.
- On compare toujours dans un **tableau de scores** : prompt simple, + few-shot, + Pydantic.

## Schéma Pydantic, scores et moteur interchangeable

**Le schéma Pydantic** · *Capsule 3 · cellule 10*

```python
class Fiche(BaseModel):
    categorie: Literal["technique", "facturation", "livraison", "commercial", "autre"]
    priorite: Literal["basse", "moyenne", "haute"]
    produit: str
    resume: str = Field(max_length=120)
    action: Literal[tuple(ACTIONS)]          # écrit les 13 valeurs de la liste ACTIONS

parser_pyd = PydanticOutputParser(pydantic_object=Fiche)
prompt_pyd = ChatPromptTemplate.from_messages([
    ("system", SYSTEME + "\n{format_instructions}"),
    ("human", "{message}"),
]).partial(format_instructions=parser_pyd.get_format_instructions())
chain_pyd = prompt_pyd | llm | parser_pyd
fiche_p = chain_pyd.invoke({"message": MESSAGES_EVAL[0]})
print(type(fiche_p).__name__, fiche_p)

try:
    Fiche(categorie="panne", priorite="haute", produit="Box", resume="x", action="rembourser")
except ValidationError as e:
    print("ValidationError :", e.errors()[0]["loc"], "→", e.errors()[0]["msg"][:70])
```

**Tableau de scores sauvegardé** · *Capsule 3 · cellule 15*

```python
score_pyd = evaluer(chain_pyd)
scores = {"prompt simple": score_simple, "+ few-shot": score_fs, "+ pydantic": score_pyd}
tableau(scores)
with open("scores_capsule3.json", "w", encoding="utf-8") as f:
    json.dump(scores, f, ensure_ascii=False, indent=2)
print("\nSauvegardé dans scores_capsule3.json")
```

**À retenir**
- **Pydantic** décrit les champs et **refuse** ce qui n’est pas permis (`ValidationError`).
- `Literal[...]` limite un champ à une liste de valeurs.

**`ChatOpenAI` sur Ollama (même chaîne, autre moteur)** · *Capsule 3 · cellule 18*

```python
from langchain_openai import ChatOpenAI

llm_openai = ChatOpenAI(
    model="gemma3:4b",
    base_url="http://localhost:11434/v1",
    api_key="ollama",
    temperature=0,
)
chain_openai = prompt_fs | llm_openai | parser_json
fiche_o = chain_openai.invoke({"message": MESSAGES_EVAL[0]})
score_openai = evaluer(chain_openai)
print(fiche_o)
print("ChatOllama :", score_fs)
print("ChatOpenAI :", score_openai)
```

| Moteur | `base_url` |
|---|---|
| Ollama | `http://localhost:11434/v1` |
| vLLM | `http://localhost:8000/v1` |
| LM Studio | `http://localhost:1234/v1` |

> [!tip] À retenir
> Changer de moteur, c’est changer **trois lignes** (`model`, `base_url`, `api_key`) : toute la chaîne reste identique.

## Les quatre pièges de `ChatOpenAI`

**Les voir de ses yeux** · *Capsule 3 · cellule 21*

```python
from langchain_openai import ChatOpenAI

BASE = "http://localhost:11434"
pieges = {
    "1 · /v1 oublié":        dict(model="gemma3:4b", base_url=BASE, api_key="ollama"),
    "2 · api_key vide":      dict(model="gemma3:4b", base_url=BASE + "/v1", api_key=""),
    "3 · mauvais modèle":    dict(model="gemma", base_url=BASE + "/v1", api_key="ollama"),
    "4 · mauvais port":      dict(model="gemma3:4b", base_url="http://localhost:8000/v1", api_key="ollama"),
}
for nom, kw in pieges.items():
    try:
        ChatOpenAI(**kw, temperature=0, max_retries=0, timeout=5).invoke("Dis juste OK")
        print(nom, "→ aucune erreur")
    except Exception as e:
        print(nom, "→", type(e).__name__)
```

| Piège | Ce qui se passe | Remède |
|---|---|---|
| 1 · `/v1` oublié | Le serveur ne trouve pas la page | `base_url` se termine par `/v1` |
| 2 · `api_key` vide | Le client refuse de démarrer | Une valeur quelconque suffit (`"ollama"`, `"x"`) |
| 3 · mauvais nom de modèle | Modèle introuvable | Le nom exact de `ollama list` ou de `/v1/models` |
| 4 · mauvais port | Connexion impossible | Ollama : 11434 · vLLM : 8000 |

> [!tip] À retenir
> Devant une erreur de connexion, vérifiez dans l’ordre : le **serveur tourne**, le **port**, le **/v1**, le **nom du modèle**, la **clé**.

← [[13b Cheat sheet - RAG]] · [[13 Cheat sheet - Sommaire|Sommaire]] · [[13d Cheat sheet - LoRA et QLoRA]] →
