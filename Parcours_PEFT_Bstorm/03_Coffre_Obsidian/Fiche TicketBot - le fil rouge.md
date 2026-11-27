# Fiche · TicketBot, le fil rouge

TicketBot lit le ticket d’un client (opérateur télécom fictif) et renvoie une fiche JSON exploitable. C’est le même exemple du début à la fin du parcours : la capsule 1 le construit, la 2 lui donne des connaissances, la 3 le rend fiable, le jour 3 l’entraîne.

## Les étiquettes du jeu de données
| Champ | Valeurs |
|---|---|
| `categorie` | `compte`, `facturation`, `livraison`, `resiliation`, `technique` |
| `priorite` | `basse`, `moyenne`, `haute` |
| `produit` | `Application`, `Box Fibre`, `Forfait Mobile`, `TV+` |
| `action` | `appel_retention`, `deblocage_compte`, `diagnostic_distance`, `enquete_transporteur`, `envoyer_facture`, `envoyer_guide`, `envoyer_procedure`, `intervention_technicien`, `reinitialisation_acces`, `remboursement`, `renvoi_materiel`, `suivi_colis`, `verification_facture` |

Les fichiers : `01_Ressources/Kit_PEFT/donnees/tickets_train.jsonl` et `tickets_test.jsonl`.

> [!warning] Deux jeux d’étiquettes
> Les **capsules 1 à 3** utilisent des étiquettes **simplifiées** pour apprendre (catégories : technique, facturation, livraison, commercial, autre ; 13 actions comme `redemarrer_box`, `rembourser`…). Le **kit PEFT (notebooks 01 à 04) et le projet final** utilisent les **étiquettes réelles** du tableau ci-dessus. Ne les mélangez pas : un score mesuré avec l’un n’est pas comparable à un score mesuré avec l’autre.

## À compléter
- Les quatre étapes du parcours de TicketBot, avec vos mots :
  1. Capsule 1 :
  2. Capsule 2 :
  3. Capsule 3 :
  4. Jour 3 :
- Ma ligne de base (capsule 1, puis kit) : 
- Mon meilleur score après entraînement : 
