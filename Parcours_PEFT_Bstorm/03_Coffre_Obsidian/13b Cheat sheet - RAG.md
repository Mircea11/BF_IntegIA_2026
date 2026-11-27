# Cheat sheet · RAG

← [[13a Cheat sheet - LCEL et JSON]] · [[13 Cheat sheet - Sommaire|Sommaire]] · [[13c Cheat sheet - Exemples, Pydantic, mesure]] →

## RAG · embeddings, index, retriever

**Imports de la capsule** · *Capsule 2 · cellule « Mise en place »*

```python
from langchain_ollama import ChatOllama
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

llm = ChatOllama(model="gemma3:4b", temperature=0)
```

**Un texte devient une liste de nombres** · *Capsule 2 · cellule 4*

```python
emb = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
v = emb.embed_query("Comment redémarrer ma Box ?")
print(len(v), "nombres · les 4 premiers :", [round(x, 3) for x in v[:4]])
```

**Indexer dans Chroma et chercher** · *Capsule 2 · cellule 7*

```python
question = "Comment redémarrer ma Box Fibre ?"
vs = Chroma.from_texts(
    texts=textes, metadatas=metas, ids=ids,
    embedding=emb,
    collection_name="box_fibre",
    persist_directory="chroma_box",
)
resultats = vs.similarity_search_with_score(question, k=3)
for doc, score in resultats:
    print(round(score, 3), doc.metadata["source"], "|", doc.page_content[:60])
```

**Le retriever et `format_docs`** · *Capsule 2 · cellule 12*

```python
retriever = vs.as_retriever(search_kwargs={"k": 3})


def format_docs(docs):
    return "\n\n".join(d.page_content for d in docs)


docs = retriever.invoke(QUESTIONS[0])
print(type(docs).__name__, "de", len(docs), type(docs[0]).__name__)
print("--- après format_docs ---")
print(format_docs(docs)[:300])
```

![[Capsule2_RAG_carte_mentale.png]]
*Carte mentale · capsule 2*

**À retenir**
- **Embedding** : deux textes proches ont des nombres proches.
- Le **score** de Chroma est une **distance** : plus il est petit, plus c’est proche.
- Le retriever renvoie des `Document`, pas du texte : il faut `format_docs`.
- Modèle d’embeddings : `all-MiniLM-L6-v2` (≈ 90 Mo, téléchargé une fois).

## RAG · prompt, chaîne, RAG à réparer

**Le prompt « uniquement à partir du contexte »** · *Capsule 2 · cellule 14*

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "Réponds UNIQUEMENT à partir du contexte.\n"
               "Sinon, réponds : « Je ne sais pas. »\n\n"
               "Contexte :\n{context}"),
    ("human", "{question}"),
])
print(prompt.input_variables)
```

**La chaîne RAG complète** · *Capsule 2 · cellule 16*

```python
rag = (
    {"context": retriever | format_docs,
     "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)
reponse = rag.invoke(QUESTIONS[0])
print(reponse)
```

**Vérifier ce que le retriever ramène** · *Capsule 2 · cellule 19*

```python
for q in QUESTIONS:
    sources = [d.metadata["source"] for d in retriever.invoke(q)]
    print("Q :", q)
    print("   sources ramenées :", sources)
    print("   réponse          :", rag.invoke(q), "\n")
```

**Le RAG cassé…** · *Capsule 2 · cellule 21*

```python
rag_cassee = ({"context": retriever, "question": RunnablePassthrough()} | prompt | llm)

print("Bug visible n°1 et n°2 :")
print(type(rag_cassee.invoke(QUESTIONS[0])).__name__)

print("\nBug n°3 :")
try:
    rag_cassee.invoke({"question": QUESTIONS[0]})
except Exception as e:
    print("   erreur →", type(e).__name__)
```

**…et réparé** · *Capsule 2 · cellule 23*

```python
rag_reparee = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt | llm | StrOutputParser()
)
reponses = [rag_reparee.invoke(q) for q in QUESTIONS]
for q, r in zip(QUESTIONS, reponses):
    print("Q :", q, "\n   →", r)
```

| Bug | Remède |
|---|---|
| Le contexte n’est pas transformé en texte | `retriever | format_docs` |
| Il manque la dernière brique | `| StrOutputParser()` |
| L’appel de test ne passe pas la question comme il faut | `rag.invoke(question)` avec une **chaîne**, pas un dictionnaire |

← [[13a Cheat sheet - LCEL et JSON]] · [[13 Cheat sheet - Sommaire|Sommaire]] · [[13c Cheat sheet - Exemples, Pydantic, mesure]] →
