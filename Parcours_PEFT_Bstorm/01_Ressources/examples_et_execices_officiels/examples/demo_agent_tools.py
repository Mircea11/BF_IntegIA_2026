"""
Démo LIVE — Agent avec tools : crée des tickets via langage naturel.

L'agent dispose de :
- creer_ticket : crée un ticket dans le système (simulé)
- chercher_kb  : cherche dans la base de connaissances support
- heure        : retourne l'heure actuelle

Usage :
    python demo_agent_tools.py
    python demo_agent_tools.py "Mon imprimante est en panne, crée un ticket"
"""
import os
import sys
from datetime import datetime

from langchain_ollama import ChatOllama
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool
from langchain.agents import AgentExecutor, create_tool_calling_agent

OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
PERSIST_DIR = "/workspace/data/chroma_db_demo"


# ============================================================
# Tools
# ============================================================
@tool
def creer_ticket(titre: str, categorie: str, priorite: str) -> str:
    """Crée un ticket dans le système de ticketing (simulé).
    Paramètres :
    - titre : résumé court du problème
    - categorie : 'materiel', 'logiciel', 'reseau', 'compte'
    - priorite : 'P1' (critique), 'P2' (haute), 'P3' (moyenne), 'P4' (basse)
    Retourne l'ID du ticket créé."""
    ticket_id = f"TICK-{datetime.now().strftime('%Y%m%d%H%M%S')}"
    print(f"\n  [TICKETING] {ticket_id} | {priorite} | {categorie} | {titre}\n")
    return f"Ticket {ticket_id} créé avec priorité {priorite}, catégorie {categorie}."


@tool
def chercher_kb(question: str) -> str:
    """Cherche dans la base de connaissances support et retourne les passages
    les plus pertinents. À utiliser pour répondre à des questions techniques."""
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
    vs = Chroma(
        collection_name="demo_kb",
        embedding_function=embeddings,
        persist_directory=PERSIST_DIR,
    )
    docs = vs.similarity_search(question, k=2)
    if not docs:
        return "Aucune information pertinente trouvée dans la KB."
    return "\n\n---\n\n".join(d.page_content for d in docs)


@tool
def heure() -> str:
    """Retourne la date et l'heure actuelles. Sans paramètre."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


TOOLS = [creer_ticket, chercher_kb, heure]


# ============================================================
# Agent
# ============================================================
def build_agent():
    llm = ChatOllama(model="gemma3:4b", base_url=OLLAMA_HOST, temperature=0)

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "Tu es l'assistant support technique de l'entreprise. Tu peux :\n"
         "- chercher dans la base de connaissances pour répondre à des questions techniques,\n"
         "- créer un ticket de support quand l'utilisateur le demande,\n"
         "- retourner l'heure actuelle.\n\n"
         "Sois concis. Quand tu crées un ticket, propose toujours une priorité justifiée."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    agent = create_tool_calling_agent(llm, TOOLS, prompt)
    return AgentExecutor(
        agent=agent,
        tools=TOOLS,
        verbose=True,
        max_iterations=5,
        handle_parsing_errors=True,
    )


def main(question: str) -> None:
    executor = build_agent()
    result = executor.invoke({"input": question})
    print("\n" + "=" * 60)
    print("RÉPONSE FINALE :")
    print(result["output"])
    print("=" * 60)


if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else (
        "Mon Outlook plante au démarrage avec un message de profil corrompu. "
        "Cherche d'abord dans la KB ce qu'il faut faire, puis crée un ticket P3 "
        "catégorie 'logiciel' si la solution ne fonctionne pas."
    )
    main(q)
