# Projet final · Cahier des charges

> [!abstract] Pourquoi ce projet
> Vous avez fait tout le parcours : voici la **mise en situation**, comme en entreprise. Un client, un chef de projet, un cahier des charges, une recette. Vous ne rendez pas « un notebook qui marche » : vous **prouvez** que votre service répond au besoin. C’est la dernière visite guidée avant le TFF.

Version PDF : `01_Ressources/Projet_final/Cahier_des_charges_Projet_final.pdf` · notebook : `01_Ressources/Projet_final/projet_final.ipynb` · suivi : [[15 Projet final - Kanban]]

## Le mail de Camille Durand, cheffe de projet

> **Objet : prototype de service d’assistance pour Lumio Télécom**
>
> Bonjour à toutes et à tous,
> Notre client, **Lumio Télécom**, reçoit environ 2 000 tickets de support par jour (Box Fibre, Forfait Mobile, TV+, Application). Aujourd’hui, des conseillers les lisent un par un, les classent à la main et cherchent les réponses dans des fiches pratiques. C’est lent, et deux conseillers ne classent pas toujours de la même façon.
> Le client nous demande un **prototype de service d’assistance** : un modèle de langage hébergé chez lui (pas d’envoi de données vers un service externe), qui **trie** automatiquement les tickets, **répond** aux questions simples à partir de la base de connaissances, et qui **sait s’arrêter** quand il n’est pas sûr.
> Vous avez tous les ingrédients : TicketBot est entraîné, vLLM peut le servir, LangChain vous permet de construire les chaînes. Ce qui m’intéresse, c’est que vous **prouviez** que ça marche : des chiffres, des cas limites, une recette. Le client signera sur la base de la recette, pas sur de bonnes intentions.
> Vous avez une demi-journée. Une note de décision d’une page à la fin : ce que vous avez choisi, pourquoi, et ce qui reste fragile.
> Camille, cheffe de projet

## Contexte

Lumio Télécom est un opérateur fictif. Les données (tickets, fiches de la base de connaissances) sont celles que vous manipulez depuis le début du parcours : le projet réutilise votre travail. Seule l’exigence facultative B6 (Streamlit) vous fait découvrir un outil nouveau.

## Les exigences

| N° | Priorité | Besoin | Critère de recette |
|---|---|---|---|
| **B1** | Must | **Tri automatique des tickets** : Un ticket (texte libre) entre ; une **fiche JSON validée** sort, avec les clés `categorie`, `priorite`, `produit`, `resume`, `action`. La chaîne est écrite avec **LangChain** (`prompt | llm | parser`), le schéma est un modèle **Pydantic**, et le modèle est **servi par vLLM** (`ChatOpenAI` + `base_url`). | Sur les 60 tickets de test : au moins 90 % de fiches valides, et le modèle fine-tuné au moins aussi bon que le modèle de base sur la catégorie et sur l’action. |
| **B2** | Must | **Assistant à base de connaissances (RAG)** : Une question de client entre ; une réponse **appuyée sur les 8 fiches** de la base de connaissances sort, avec l’identifiant de la fiche utilisée. Quand la réponse n’est pas dans la base, l’assistant répond **« Je ne sais pas. »** au lieu d’inventer. | Sur 10 questions : la bonne fiche est retrouvée pour au moins 7 des 8 questions de la base, et « Je ne sais pas » pour les 2 questions hors base. |
| **B3** | Must | **Contrôle et garde-fous** : Rien ne sort sans contrôle : toute fiche est **validée par le schéma**. Un ticket vide, illisible ou hors sujet ne fait **jamais planter** le service : il est renvoyé avec le statut `humain` (à traiter par un conseiller) et une raison. | Sur 10 tickets pièges : aucun plantage, et tout ticket dont la fiche est invalide a le statut `humain`. |
| **B4** | Should | **Mesure et robustesse** : Un **tableau de scores** reproductible : modèle de base contre modèle fine-tuné, sur le jeu de test, avec la même chaîne. Une liste des **erreurs systématiques** (pas seulement le score global). | Le tableau existe, il est enregistré dans un fichier, et vous pouvez commenter deux erreurs récurrentes. |
| **B5** | Could | **Démonstration et livraison** : De quoi **montrer** le service au client : l’application Gradio du kit branchée sur votre serveur, ou le modèle livré au format GGUF avec son `Modelfile` pour Ollama. | Une capture ou un lien de démonstration, ou les fichiers GGUF et `Modelfile` rangés dans les livrables. |
| **B6** | Could | **Interface web (Streamlit)** : Une **page web Streamlit** qui se lance avec une seule commande (`streamlit run app_streamlit.py`) : un onglet **« Trier un ticket »** (la fiche, ou le statut `humain` avec sa raison) et un onglet **« Poser une question »** (la réponse et les sources), branchés sur votre service. Streamlit est un outil à prendre en main avec sa documentation officielle : c’est l’occasion d’appliquer la chasse à la documentation. | La page démarre, trie un ticket et répond à une question ; une capture d’écran de la page est rangée dans les livrables. |

*Priorités (méthode MoSCoW) : **Must** = indispensable, **Should** = important, **Could** = si le temps le permet.*

## Contraintes

- **Souveraineté** : aucun appel à un service externe de modèle de langage. Tout tourne sur votre serveur vLLM (ou sur Ollama en plan B).
- **Reproductibilité** : le notebook doit s’exécuter **de haut en bas** sur une session neuve. Pas de cellule à exécuter « dans le désordre ».
- **Honnêteté des chiffres** : un critère raté reste raté dans la recette. Vous l’expliquez dans la note de décision, vous ne le truquez pas.
- **Même prompt système** que celui de l’entraînement pour le modèle fine-tuné : sinon vous mesurez autre chose que ce que vous avez entraîné.
- **Temps** : 110 minutes de réalisation, 30 minutes de recette et de livraison. Mieux vaut un Must propre qu’un Could à moitié fait.

## Planning conseillé (110 min de réalisation, partie E facultative en plus)

| Partie | Durée | Contenu | Exigences |
|---|---|---|---|
| Partie A · Serveur vLLM | 15 min | Démarrer le serveur avec l’adaptateur ; vérifier que `/v1/models` liste le modèle de base et `ticketbot`. | Cellules fournies : à exécuter et à comprendre. |
| Partie B · Tri et garde-fous | 35 min | Schéma Pydantic, chaîne LangChain branchée sur vLLM, fonction `traiter_ticket` qui ne plante jamais. | B1 et B3 |
| Partie C · Assistant RAG | 30 min | Index Chroma des 8 fiches, retriever, réponse avec source, refus propre hors base. | B2 |
| Partie D · Mesure et robustesse | 30 min | Tableau base contre fine-tuné, erreurs systématiques, tickets pièges. | B4 |
| Partie E · facultatif · Interface Streamlit | + 25 min | Une page web à deux onglets (tri, assistant) branchée sur votre service : le module `service_lumio.py` est fourni, la page est à vous. | B6 |

## Livrables

- [ ] `projet_final.ipynb` complété (téléchargé depuis Colab) et exécutable de haut en bas
- [ ] `scores_projet.json` : le tableau base / fine-tuné (produit par le notebook)
- [ ] `note_de_decision.md` : une page (modèle ci-dessous)
- [ ] Facultatif (B5) : capture de l’application, ou dossier GGUF + `Modelfile`
- [ ] Facultatif (B6) : `app_streamlit.py` et une capture d’écran de la page

## La note de décision (une page)
Modèle : [[Modèle - Note de décision]]

## Les indices (dans l’ordre, seulement si vous êtes bloqués)

> [!question]- Indices B1
> 1. La classe `Fiche` utilise `Literal[...]` pour chaque champ à valeurs limitées (voir cheat sheet 13c).
> 2. Le modèle fine-tuné a été entraîné avec un prompt système précis : reprenez-le mot pour mot.
> 3. Le parser : `PydanticOutputParser(pydantic_object=Fiche)`. Le prompt n’a pas besoin des instructions de format pour le modèle fine-tuné.

> [!question]- Indices B2
> 1. Reprenez l’index de la capsule 2 : `Chroma.from_texts`, `as_retriever`, `format_docs`.
> 2. Mettez l’identifiant de la fiche devant chaque passage dans `format_docs` pour que le modèle puisse le citer.
> 3. Pour « Je ne sais pas » : regardez les scores de `similarity_search_with_score` pour les 10 questions. Les deux questions hors base ont-elles des scores nettement plus élevés (distances plus grandes) ? Un seuil entre les deux groupes est un garde-fou à ajouter **avant** d’appeler le modèle.

> [!question]- Indices B3
> 1. Une fonction qui attrape les exceptions et renvoie toujours un dictionnaire de même forme.
> 2. Pensez au ticket vide : inutile d’appeler le modèle.
> 3. Un statut `humain` n’est pas un échec : c’est le comportement attendu quand le modèle n’est pas fiable.

> [!question]- Indices B4
> 1. La mesure existe déjà dans le notebook 01 (`evaluer`) : adaptez-la à votre chaîne.
> 2. Pour le modèle de base, changez seulement le nom du modèle dans `ChatOpenAI`.
> 3. `df.groupby(["champ", "attendu", "obtenu"]).size()` du notebook 03 révèle les erreurs systématiques.

> [!question]- Indices B6
> 1. Cherchez dans la documentation Streamlit (docs.streamlit.io, rubrique API reference) : `st.text_area`, `st.button`, `st.tabs`, `st.json`. Chaque page de référence contient un petit exemple.
> 2. Un script Streamlit se relance de haut en bas à chaque clic : le code placé sous `if st.button(...):` ne s’exécute que lorsqu’on clique.
> 3. Le module `service_lumio` est déjà écrit par la cellule fournie : votre page n’a qu’à l’importer (`from service_lumio import trier, repondre`) et à afficher les résultats.

## Auto-évaluation

- [ ] Mon notebook s’exécute de haut en bas, sur une session neuve, sans erreur.
- [ ] Chaque ligne de la recette est ✅, ou ❌ avec une explication écrite.
- [ ] Je peux dire, sans regarder, pourquoi le RAG n’utilise pas le modèle fine-tuné.
- [ ] Je peux citer deux erreurs récurrentes de mon modèle et une piste pour les réduire.
- [ ] Ma note de décision tient sur une page et dit ce qui est fragile.
- [ ] Je saurais refaire le service demain sur un autre jeu de données.

Corrigé (**après avoir essayé**) : `02_Corriges_a_ouvrir_apres_avoir_essaye/Projet_final_corrige.ipynb`
