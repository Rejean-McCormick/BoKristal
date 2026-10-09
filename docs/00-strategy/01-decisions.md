# Décisions directrices — BoKristal

Statut : **proposition à faire accepter**, aucun nouveau contrat de Kristal n'est déclaré adopté.

## Résolution des choix architecturaux

| ID | Décision | Raison | Condition de révision |
|---|---|---|---|
| D-01 | BoKristal = **produit sur** Kristal, pas fork du standard | Respecte le canon v6 et les extensions v9/v10 | Si comité Kristal approuve explicitement un profil |
| D-02 | Formats ouverts / contenus inspectables pour édition publique | Portabilité, audit, pérennité | Licence ou confidentialité incompatible |
| D-03 | Paquet logique + échanges + index dérivés | Éviter de figer le produit sur SQLite/RVV | Profil d'optimisation validé |
| D-04 | Tout lecteur doit distinguer absence de résultat et données absentes | Principe KQP : partial ≠ false | Jamais dans un contexte fédéré |
| D-05 | Lecture seule de l'édition publiée; annotations séparées | Intégrité et partage | Nouvelles éditions immuables |
| D-06 | École non chiffrée; entreprise chiffrée par politique | Éviter DRM, complexité et perte d'accès inutiles | Analyse de risque réelle |
| D-07 | Aucun verrou biométrique, géographique, TPM, GPS requis par format | Accessibilité et souveraineté | Offre spécifique d'entreprise |
| D-08 | Distribution drive/CDN/SD/USB interchangeable | Pas d'enfermement dans un cloud | Contrôles légaux de licence |
| D-09 | Requêtes locales d'abord; modèle IA facultatif | Fonctionnement hors ligne et sobriété | Activation explicite de calcul IA |
| D-10 | Services lourds sur x86/ARM; RVV expérimental sur nœuds | Coût/performance encore non prouvé | Benchmarks multi-plateformes |
| D-11 | Réviser et qualifier AVANT publication de référence | Génération ≠ preuve | Ne pas supprimer le gate |
| D-12 | Aucun résultat médical/entreprise ne déclenche directement des actions | Évite transfert de responsabilité et danger | Autorisation du système propriétaire distincte |

## Définition de succès à 24 mois (objectifs, non prévisions)

- Lancer un lecteur Windows/macOS/Linux, puis Android/iOS, avec compatibilité prouvée sur des appareils modestes.
- Vendre un catalogue de BoKristals spécialisés, combiner plusieurs livres et conserver provenance/conflits.
- Démontrer un temps de réponse hors ligne compétitif avec un corpus de référence et une connexion désactivée.
- Produire une première chaîne d'édition documentée avec signatures, traçabilité de licences et historique des corrections.
- Obtenir au moins deux pilotes payants B2B/B2E indépendants et évaluer leur cycle de vente réel.
- Mesurer l'énergie par requête, l'énergie de compilation amortie et le taux de non-redémarrage de calcul IA.

## Non-objectifs immédiats

Pas de moteur général de vérité, pas de diagnostic médical autonome, pas de DRM « incassable », pas de garantie que le produit rend un téléphone matériellement plus rapide, pas de certification universelle des connaissances, pas de dépendance au serveur kOA.

## Nomenclature proposée

- **BoKristal** : édition commercialisée et transportable d'un corpus.
- **BookPack** : représentation échange portable d'une édition.
- **Library** : combinaison locale de BookPacks épinglés.
- **Reader** : consultation/inspection de connaissance.
- **Publisher Studio** : préparation, vérification, publication.
- **BookVault** : stockage chiffré / gestion de clés (entreprise).
- **BookHub** : catalogue et distribution.
- **Kristall Mesh** : fédération à grande échelle, déjà distincte des BookPacks.

Les noms **BookPack / BookVault / BookHub** sont du vocabulaire produit proposé et ne sont pas des types du standard Kristal.
