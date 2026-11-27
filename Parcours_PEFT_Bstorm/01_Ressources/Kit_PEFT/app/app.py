"""Atelier Fine-tuning — interface unique pour tous les exercices.

Se connecte à n'importe quel serveur compatible OpenAI :
  - vLLM      : http://localhost:8000/v1   (modèle de base + adaptateur LoRA)
  - Ollama    : http://localhost:11434/v1  (modèle GGUF exporté)
  - LM Studio : http://localhost:1234/v1
Lancement :  python app.py            (ou  python app.py --share  sur Colab)
"""
import json, os, re, sys, time
from pathlib import Path

import gradio as gr
from openai import OpenAI

SYSTEM = ("Tu es TicketBot. Tu lis un message client et tu réponds UNIQUEMENT par un objet JSON "
          "avec les clés : categorie, priorite, produit, resume, action.")
CLES = ["categorie", "priorite", "produit", "resume", "action"]
TEST_PAR_DEFAUT = Path(__file__).resolve().parent.parent / "donnees" / "tickets_test.jsonl"
EXEMPLE = "Bonjour, ma Box Fibre ne fonctionne plus depuis ce matin. Je travaille de chez moi, c'est bloquant."

CFG = {"base_url": os.getenv("LLM_BASE_URL", "http://localhost:8000/v1"),
       "api_key": os.getenv("LLM_API_KEY", "pas-de-cle"),
       "modele_base": os.getenv("MODELE_BASE", "unsloth/Qwen2.5-1.5B-Instruct"),
       "modele_ft": os.getenv("MODELE_FT", "ticketbot")}


# ---------- appels au LLM ----------
def client():
    return OpenAI(base_url=CFG["base_url"], api_key=CFG["api_key"] or "x", timeout=120)


def appeler(modele, messages, temperature=0.0, max_tokens=300):
    t0 = time.time()
    r = client().chat.completions.create(model=modele, messages=messages,
                                         temperature=temperature, max_tokens=max_tokens)
    return r.choices[0].message.content or "", time.time() - t0


def extraire_json(texte):
    """Renvoie (dict | None). Accepte un JSON entouré de texte ou de ```json."""
    m = re.search(r"\{.*\}", texte or "", re.S)
    if not m:
        return None
    try:
        d = json.loads(m.group(0))
        return d if isinstance(d, dict) else None
    except json.JSONDecodeError:
        return None


# ---------- onglet Connexion ----------
def enregistrer(url, cle, base, ft):
    CFG.update(base_url=url.strip(), api_key=cle.strip(), modele_base=base.strip(), modele_ft=ft.strip())
    try:
        noms = [m.id for m in client().models.list().data]
        ok = [n for n in (CFG["modele_base"], CFG["modele_ft"]) if n and n not in noms]
        avert = f"\n\n⚠️ Introuvable(s) sur le serveur : {', '.join(ok)}" if ok else ""
        return f"✅ Connecté à `{CFG['base_url']}`\n\nModèles disponibles : " + ", ".join(f"`{n}`" for n in noms) + avert
    except Exception as e:
        return f"❌ Connexion impossible : {e}"


# ---------- onglet Chat ----------
def chat(message, historique, systeme, quel, temperature):
    modele = CFG["modele_ft"] if quel == "Fine-tuné" else CFG["modele_base"]
    msgs = [{"role": "system", "content": systeme}] if systeme.strip() else []
    msgs += [{"role": h["role"], "content": h["content"]} for h in historique]
    msgs.append({"role": "user", "content": message})
    try:
        rep, _ = appeler(modele, msgs, temperature, 512)
    except Exception as e:
        rep = f"❌ {e}"
    return rep


# ---------- onglet Duel ----------
def duel(texte, systeme, temperature):
    msgs = ([{"role": "system", "content": systeme}] if systeme.strip() else []) + [{"role": "user", "content": texte}]
    sorties = []
    for modele in (CFG["modele_base"], CFG["modele_ft"]):
        try:
            rep, dt = appeler(modele, msgs, temperature)
            d = extraire_json(rep)
            badge = "✅ JSON valide" if d else "⚠️ pas de JSON valide"
            rep = json.dumps(d, ensure_ascii=False, indent=2) if d else rep
            sorties.append(f"**`{modele}`** · {dt:.1f} s · {badge}\n\n```\n{rep}\n```")
        except Exception as e:
            sorties.append(f"**`{modele}`**\n\n❌ {e}")
    return sorties


# ---------- onglet TicketBot ----------
def ticketbot(texte):
    try:
        rep, dt = appeler(CFG["modele_ft"], [{"role": "system", "content": SYSTEM}, {"role": "user", "content": texte}])
    except Exception as e:
        return f"❌ {e}", None
    d = extraire_json(rep)
    if not d:
        return f"⚠️ Réponse non exploitable ({dt:.1f} s) :\n\n```\n{rep}\n```", None
    manq = [k for k in CLES if k not in d]
    entete = f"✅ JSON valide en {dt:.1f} s" + (f" · clés manquantes : {', '.join(manq)}" if manq else "")
    return entete, [[k, str(d.get(k, "—"))] for k in CLES]


# ---------- onglet Évaluation ----------
def charger_test(fichier):
    chemin = fichier if fichier else TEST_PAR_DEFAUT
    lignes = []
    with open(chemin, encoding="utf-8") as f:
        for l in f:
            if l.strip():
                m = json.loads(l)["messages"]
                lignes.append((next(x["content"] for x in m if x["role"] == "user"),
                               json.loads(next(x["content"] for x in m if x["role"] == "assistant"))))
    return lignes


def evaluer(fichier, n, qui, progress=gr.Progress()):
    try:
        data = charger_test(fichier)[: int(n)]
    except Exception as e:
        return f"❌ Fichier de test illisible : {e}", None
    modeles = {"Base": [CFG["modele_base"]], "Fine-tuné": [CFG["modele_ft"]],
               "Les deux": [CFG["modele_base"], CFG["modele_ft"]]}[qui]
    detail, resume = [], ["| Modèle | JSON valide | Catégorie | Priorité | Action | Temps moyen |", "|---|---|---|---|---|---|"]
    for modele in modeles:
        sc = {"json": 0, "categorie": 0, "priorite": 0, "action": 0, "t": 0.0}
        for i, (texte, attendu) in enumerate(progress.tqdm(data, desc=modele)):
            try:
                rep, dt = appeler(modele, [{"role": "system", "content": SYSTEM}, {"role": "user", "content": texte}])
            except Exception as e:
                return f"❌ {modele} : {e}", None
            d = extraire_json(rep) or {}
            sc["json"] += bool(d); sc["t"] += dt
            for k in ("categorie", "priorite", "action"):
                sc[k] += str(d.get(k, "")).strip().lower() == attendu[k]
            detail.append([modele, texte[:70], attendu["categorie"], d.get("categorie", "—"),
                           attendu["priorite"], d.get("priorite", "—"), "✅" if d else "❌"])
        p = lambda k: f"{100 * sc[k] / len(data):.0f} %"
        resume.append(f"| `{modele}` | {p('json')} | {p('categorie')} | {p('priorite')} | {p('action')} | {sc['t'] / len(data):.2f} s |")
    return f"**{len(data)} tickets évalués**\n\n" + "\n".join(resume), detail


# ---------- interface ----------
CSS = """
.gradio-container {max-width: 1100px !important; margin: auto}
#titre h1 {margin-bottom: 0} #titre p {color: #5b6b7a; margin-top: 4px}
"""
theme = gr.themes.Soft(primary_hue="teal", secondary_hue="slate", font=[gr.themes.GoogleFont("Inter"), "sans-serif"])

GR6 = int(gr.__version__.split(".")[0]) >= 6          # Gradio 6 : thème et CSS passent à launch()
STYLE = dict(theme=theme, css=CSS)

with gr.Blocks(title="Atelier Fine-tuning", **({} if GR6 else STYLE)) as demo:
    gr.Markdown("# 🧪 Atelier Fine-tuning · LoRA / QLoRA\nComparez le modèle de base et votre modèle fine-tuné, puis mesurez le gain.",
                elem_id="titre")

    with gr.Tab("⚙️ Connexion"):
        gr.Markdown("Renseignez votre serveur compatible OpenAI. Avec vLLM, le nom du modèle fine-tuné est celui donné à `--lora-modules`.")
        with gr.Row():
            url = gr.Textbox(CFG["base_url"], label="URL du serveur (…/v1)")
            cle = gr.Textbox(CFG["api_key"], label="Clé API (souvent inutile en local)", type="password")
        with gr.Row():
            mb = gr.Textbox(CFG["modele_base"], label="Nom du modèle de base")
            mf = gr.Textbox(CFG["modele_ft"], label="Nom du modèle fine-tuné")
        etat = gr.Markdown()
        gr.Button("Enregistrer et tester", variant="primary").click(enregistrer, [url, cle, mb, mf], etat)

    with gr.Tab("💬 Chat"):
        with gr.Row():
            quel = gr.Radio(["Base", "Fine-tuné"], value="Fine-tuné", label="Modèle")
            temp_c = gr.Slider(0, 1.5, 0.7, step=0.1, label="Température")
        sys_c = gr.Textbox("", label="Prompt système (facultatif)", lines=2)
        gr.ChatInterface(chat, additional_inputs=[sys_c, quel, temp_c], **({} if GR6 else {"type": "messages"}))

    with gr.Tab("⚔️ Duel"):
        gr.Markdown("Le même message, envoyé aux deux modèles. Observez le format, la justesse et le temps.")
        txt_d = gr.Textbox(EXEMPLE, label="Message client", lines=3)
        with gr.Accordion("Options", open=False):
            sys_d = gr.Textbox(SYSTEM, label="Prompt système", lines=3)
            temp_d = gr.Slider(0, 1.5, 0.0, step=0.1, label="Température")
        b = gr.Button("Lancer le duel", variant="primary")
        with gr.Row():
            g, d = gr.Markdown(), gr.Markdown()
        b.click(duel, [txt_d, sys_d, temp_d], [g, d])

    with gr.Tab("🎫 TicketBot"):
        gr.Markdown("L'application métier : un message client entre, une fiche structurée sort.")
        txt_t = gr.Textbox(EXEMPLE, label="Message client", lines=4)
        bt = gr.Button("Analyser le ticket", variant="primary")
        info = gr.Markdown()
        fiche = gr.Dataframe(headers=["Champ", "Valeur"], interactive=False)
        bt.click(ticketbot, txt_t, [info, fiche])

    with gr.Tab("📊 Évaluation"):
        gr.Markdown("Évalue un modèle sur le jeu de test (par défaut `donnees/tickets_test.jsonl`), même format que l'entraînement.")
        with gr.Row():
            f_test = gr.File(label="Autre fichier de test .jsonl (facultatif)", file_types=[".jsonl"], type="filepath")
            with gr.Column():
                n_ev = gr.Slider(5, 200, 30, step=5, label="Nombre de tickets")
                qui = gr.Radio(["Base", "Fine-tuné", "Les deux"], value="Les deux", label="Modèle(s)")
        be = gr.Button("Lancer l'évaluation", variant="primary")
        res = gr.Markdown()
        det = gr.Dataframe(headers=["Modèle", "Ticket", "Cat. attendue", "Cat. obtenue", "Prio. attendue", "Prio. obtenue", "JSON"],
                           interactive=False, wrap=True)
        be.click(evaluer, [f_test, n_ev, qui], [res, det])

if __name__ == "__main__":
    demo.queue().launch(share="--share" in sys.argv, server_name="0.0.0.0", **(STYLE if GR6 else {}))
