# Modèle commercial — éditeur de connaissances compilées

## Hypothèse principale

BoKristal vend le **coût de transformation et de maintien** d'une connaissance exploitable : extraction IA + revue + traçabilité + index + accès local + intégration + mises à jour. Les données publiques sous licence permissive peuvent être gratuites, tandis que l'édition/revue/support/intégration apportent une valeur monétisable. Ne pas promettre de monopole sur un savoir commun.

## Segments et moteurs d'achat

| Segment | Acheteur | Pain | Offre la plus plausible | Objections |
|---|---|---|---|---|
| Écoles | direction/commission scolaire | matériel disparate, réseau fragile, adaptation niveaux | licence catalogue/support + BookDock facultatif | prix, exactitude, RGPD/lois mineurs, curriculum |
| Étudiants | individu | accès hors ligne, organisation | packs d'étude payables une fois | alternatives libres |
| Recherche | labo/université | données fragmentées, citations et versions | discipline pack + mises à jour + API | revue, licences, couverture |
| PME | direction/ops | docs internes désorganisés, procédures | intégration Team + coût par espace ou utilisateur | confidentialité, ROI, change mgmt |
| Grandes orgs | DSI/risque | souveraineté, conformité, reprise | Vault/SDK/SLAs | infosec, procurement, IT ops |
| Créateurs | auteurs/communautés | lore cohérent / valeur réutilisable | librairie de packs + partage revenus | propriété intellectuelle |
| Individuel | propriétaires de notes/chats | oublis et répétitions IA | app locale + sync privée optionnelle | vie privée, coût de setup |

## Hypothèses de prix à tester (CAD, NON prix marché)

- Open : 0 $, dons/sponsor option.
- Éducation catalogue : 5–30 $/élève/an **ou** site 500–5 000 $/an pour petites structures; tester sensibilité et budgets.
- Scholar : 20–300 $/pack thématique; mises à jour 10–30 % du prix/an selon valeur et droits.
- Creative : 5–100 $/pack, revenu partagé contractuellement.
- Team : 50–500 $/mois organisation petite + implantation 1 000–10 000 $ selon connecteurs.
- Enterprise : pilote payé 10–100 k$ puis contrat annuel basé valeur et SLA, **à valider en vente**.
- Boîtiers : marge matérielle modeste + support et remplacement; éviter d'adosser tout le modèle à la vente de SBC.

Aucune de ces bandes n'est un devis, un benchmark de prix concurrents ou une prévision financière fiable.

## Unit economics structurants

`Contribution / edition = prix net encaissé - frais canal - royalties/licences - support - bande passante - amortissement revue/maintenance - CAC amorti`.

`Coût par consultation utile = (construction IA + coûts révision + index/publish + stockage/maintenance) / nombre de consultations utiles`.

Le modèle écologique doit comparer un scénario fonctionnel identique (re-génération distante, recherche classique, consultation locale) avec énergie de fabrication du matériel, téléchargements, stockage, entretien et nombre réel d'usages. Possible économie, **non acquise**.

## Commercialisation par étapes

- Community edition et démo école pour prouver adoption/format.
- Pilote PME privé avec KPI mesurables : temps de recherche, erreurs corrigées, temps de préparation de procédures.
- Bibliothèques académiques ou fournisseurs de contenus comme partenaires d'édition, pas ingestion illégale « toute la littérature scientifique ».
- Store tiers seulement quand signature, licences, remboursements, report d'erreur et revue vendeur industrialisés.

## Concurrence et alternatives

PDF/ePub, Wikidata/Wikibase, bibliothèques numériques et encyclopédies, notes/PKM, RAG avec vector DB, outils d'entreprise, données scientifiques spécialisées, LLM on-device. Différenciation testable : pluralité de représentations, provenance/valeurs d'incertitude et reconnaissance, édition épinglée, lecture hors ligne et composition de sources sous droits distincts.
