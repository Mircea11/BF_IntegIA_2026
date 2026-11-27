"""
Démo LIVE — RAG complet en moins de 80 lignes.

Charge les Markdown du dossier data/support_kb/, les indexe dans Chroma,
et répond à une question via une chaîne LCEL classique.

Usage :
    python demo_rag_quickstart.py
    python demo_rag_quickstart.py "Comment configurer le VPN ?"
"""
import os
import sys
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import (
    DirectoryLoader,
    UnstructuredMarkdownLoader,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
DATA_DIR = "/workspace/data/support_kb"
PERSIST_DIR = "/workspace/data/chroma_db_demo"


def build_index() -> Chroma:
    """Charge les docs, chunk, embed et indexe — idempotent grâce à la persistance."""
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )

    # Si l'index existe déjà, on le recharge
    if Path(PERSIST_DIR).exists() and any(Path(PERSIST_DIR).iterdir()):
        print(f"[INDEX] Rechargement depuis {PERSIST_DIR}")
        return Chroma(
            collection_name="demo_kb",
            embedding_function=embeddings,
            persist_directory=PERSIST_DIR,
        )

    # Sinon, on construit
    print(f"[INDEX] Construction depuis {DATA_DIR}")
    loader = DirectoryLoader(DATA_DIR, glob="**/*.md", loader_cls=UnstructuredMarkdownLoader)
    docs = loader.load()
    print(f"[INDEX] {len(docs)} docs chargés")

    splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=80)
    chunks = splitter.split_documents(docs)
    print(f"[INDEX] {len(chunks)} chunks à indexer")

    return Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="demo_kb",
        persist_directory=PERSIST_DIR,
    )


def build_chain(vectorstore: Chroma):
    """Assemble la chaîne RAG complète en LCEL pur."""
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    llm = ChatOllama(model="gemma3:4b", base_url=OLLAMA_HOST, temperature=0)

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "Tu es l'assistant support technique. Réponds en t'appuyant uniquement "
         "sur le contexte fourni. Si la réponse n'est pas dedans, dis-le honnêtement.\n\n"
         "Contexte :\n{context}"),
        ("human", "{question}"),
    ])

    def fmt(docs):
        return "\n\n---\n\n".join(
            f"[{d.metadata.get('source', '?')}]\n{d.page_content}" for d in docs
        )

    return (
        {
            "context": (lambda x: x["question"]) | retriever | fmt,
            "question": (lambda x: x["question"]),
        }
        | prompt
        | llm
        | StrOutputParser()
    )


def main(question: str) -> None:
    vs = build_index()
    chain = build_chain(vs)

    print(f"\n>>> Question : {question}\n>>> Réponse  :\n")
    for chunk in chain.stream({"question": question}):
        print(chunk, end="", flush=True)
    print("\n")


if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "Comment réinitialiser mon mot de passe ?"
    main(q)
