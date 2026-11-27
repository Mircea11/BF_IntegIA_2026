# Cheat sheet · LCEL et JSON

← [[13 Cheat sheet - Sommaire]] · [[13b Cheat sheet - RAG]] →

## LCEL · la chaîne et le pas à pas

**Imports** · *Capsule 1 · cellule « Mise en place » (les lignes d’import)*

```python
import requests
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
```

**La chaîne `prompt | llm | parser`** · *Capsule 1 · cellule 5*

```python
llm = ChatOllama(model="gemma3:4b", temperature=0)
prompt = ChatPromptTemplate.from_messages([
    ("system", "Résume le message client en UNE phrase."),
    ("human", "{message}"),
])
parser = StrOutputParser()
chain = prompt | llm | parser
resultat = chain.invoke({"message": MESSAGES[0]})
print(type(resultat), resultat)
```

**Le même calcul, brique par brique** · *Capsule 1 · cellule 8*

```python
valeurs = {"message": MESSAGES[0]}

messages = prompt.invoke(valeurs)          # étape 1 : le prompt
print("prompt  →", type(messages).__name__)
print(messages.to_messages())

reponse = llm.invoke(messages)             # étape 2 : le modèle
print("\nmodèle →", type(reponse).__name__)
print(reponse.content)

texte = parser.invoke(reponse)             # étape 3 : le parser
print("\nparser  →", type(texte).__name__, "| est un str ?", isinstance(texte, str))
```

![[Capsule1_LCEL_JSON_carte_mentale.png]]
*Carte mentale · capsule 1*

**À retenir**
- Une chaîne = `prompt | llm | parser` : chaque brique prend la sortie de la précédente.
- `chain.invoke({"message": …})` : la **clé** du dictionnaire porte le nom de la variable du prompt.
- Le parser `StrOutputParser` transforme le message du modèle en simple `str`.

## LCEL · lots, flux, JSON

**Un appel, un lot, un flux** · *Capsule 1 · cellules 11 et 14*

```python
resultat2 = chain.invoke({"message": "Ma Box Fibre est arrivée abîmée."})
print(resultat2)
resumes = chain.batch([{"message": m} for m in MESSAGES[:3]])
for m, r in zip(MESSAGES[:3], resumes):
    print("-", m, "\n   →", r)

for morceau in chain.stream({"message": MESSAGES[3]}):
    print(morceau, end="", flush=True)
print()
```

**Le parser JSON et ses instructions** · *Capsule 1 · cellule 16*

```python
parser_json = JsonOutputParser()
print(repr(parser_json.get_format_instructions()))
```

**La chaîne JSON de TicketBot** · *Capsule 1 · cellule 20*

```python
prompt_json = ChatPromptTemplate.from_messages([
    ("system", "Tu es TicketBot. Réponds en JSON avec les clés : categorie, priorite, produit, resume, action.\n{format_instructions}"),
    ("human", "{message}"),
]).partial(format_instructions=parser_json.get_format_instructions())
chain_json = prompt_json | llm | parser_json
fiche = chain_json.invoke({"message": MESSAGES[0]})
print(type(fiche), fiche)
fiches = chain_json.batch([{"message": m} for m in MESSAGES])
```

**Les deux pièges les plus fréquents** · *Capsule 1 · cellule 18*

```python
# Piège 1 : l'ordre du pipe (le modèle reçoit un dict qu'il ne sait pas lire)
try:
    mauvaise = llm | prompt | parser
    mauvaise.invoke({"message": "test"})
except Exception as e:
    print("Piège 1 →", type(e).__name__, ":", str(e)[:150])

# Piège 2 : la clé ne porte pas le nom de la variable du prompt
try:
    chain.invoke({"question": "test"})
except Exception as e:
    print("Piège 2 →", type(e).__name__, ":", str(e)[:150])
```

| Piège | Symptôme | Remède |
|---|---|---|
| Ordre du pipe : `llm | prompt | parser` | Le modèle reçoit un dictionnaire qu’il ne sait pas lire | Toujours `prompt | llm | parser` |
| Clé du dictionnaire ≠ variable du prompt | Erreur sur une variable manquante | Même nom des deux côtés |
| `{format_instructions}` oublié ou mal rempli | JSON invalide ou clés inventées | `.partial(format_instructions=parser.get_format_instructions())` |

## LCEL · mesurer la ligne de base

**`evaluer()` et `ligne_de_base.json`** · *Capsule 1 · cellule 23*

```python
import json

# Étiquettes autorisées (mêmes listes que dans le projet PEFT)
CATEGORIES = ["technique", "facturation", "livraison", "commercial", "autre"]
PRIORITES = ["basse", "moyenne", "haute"]
ACTIONS = ["intervention_technicien", "redemarrer_box", "verifier_facture", "rembourser", "relancer_transporteur",
           "remplacer_materiel", "envoyer_guide", "escalader_niveau2", "proposer_offre", "repondre_client",
           "rappeler_client", "ouvrir_incident", "clore_ticket"]


def evaluer(chaine, messages=MESSAGES):
    """Renvoie le % de réussite sur 4 contrôles."""
    n = len(messages)
    s = dict(json_valide=0, cles_presentes=0, categorie_ok=0, action_ok=0)
    for m in messages:
        try:
            f = chaine.invoke({"message": m})
        except Exception:
            continue                       # JSON invalide : rien d'autre à contrôler
        if not isinstance(f, dict):
            continue
        s["json_valide"] += 1
        s["cles_presentes"] += set(CLES) <= set(f)
        s["categorie_ok"] += f.get("categorie") in CATEGORIES
        s["action_ok"] += f.get("action") in ACTIONS
    return {k: round(100 * v / n) for k, v in s.items()}


ligne_de_base = evaluer(chain_json)
print(ligne_de_base)
with open("ligne_de_base.json", "w", encoding="utf-8") as f:
    json.dump(ligne_de_base, f, ensure_ascii=False, indent=2)
print("Score sauvegardé dans ligne_de_base.json — garde-le : le fine-tuning devra le battre.")
```

**À retenir**
- Sans **ligne de base**, impossible de dire si on a progressé.
- `evaluer()` fait quatre contrôles : JSON valide, clés présentes, catégorie permise, action permise.
- Le score est enregistré dans `ligne_de_base.json` : le fine-tuning devra le battre.

> [!tip] À retenir
> Un JSON **valide** n’est pas forcément un JSON **juste** : c’est pourquoi on mesure aussi les valeurs, pas seulement la forme.

← [[13 Cheat sheet - Sommaire]] · [[13b Cheat sheet - RAG]] →
