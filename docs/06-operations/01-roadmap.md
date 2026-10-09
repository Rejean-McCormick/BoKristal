# Feuille de route de livraison, dépendances et portes de validation

**Dates = durées relatives à T0 d'approbation de la proposition, pas engagements calendaires.** Les jalons P0–P4 sont conditions d'entrée; ne pas confondre démonstrateur fourni avec produit livré.

| Phase | Horizon cible | Résultat | Exit gate mesurable |
|---|---|---|---|
| **0 / Fondation** | M0–M2 | Contrats BookPack v1, matrice d'autorité, licences, prototype Reader CLI | tests schémas + vérif offline + revue qualité |
| **1 / Reader public** | M2–M5 | Rust Reader SDK + Desktop Reader, 2 livres ouverts revus | P95 local, crash rate, batterie, conformité accessibilité |
| **2 / Publisher Studio** | M4–M8 | ingestion, revue, signature, publication, correction | zéro assertion publiée sans source/règle validée |
| **3 / école et mobile** | M6–M10 | Android/iOS de lecture hors ligne, BookDock Lite pilote | au moins 2 pilotes; offline, reprise, droits mineurs |
| **4 / Team/Enterprise** | M8–M14 | SSO, chiffrement client, ACL, BookVault, audit | pentest indépendants, tests clés/revocation/restore |
| **5 / Scholar/Science** | M10–M18 | taxonomy/chem/math native profiles et composition | vérif experte + licences + métriques recherches |
| **6 / Mesh et RVV** | M14–M24 | fragmentation Kristall et comparaison RVV/x86/ARM | correction fédération + business case + RTO/RPO |

## Lots de développement proposés (équipes/périmètres)

- **Normes & contrats** : 1 architecte Kristal, 1 développeur schema/test; obtient validation des frontières v6/v9/v10.
- **Lecteur Core** : 2 Rust, 1 UX, 1 QA; indépendance réseau et streaming.
- **Editorial** : 1 pipeline IA, 2 domain reviewers partenaires, 1 ops licences, 1 data QA.
- **Produit mobile** : 1 Android, 1 iOS, 1 accessibilité; SDK partagé.
- **Security & enterprise** : 1 sécurité/KMS, 1 backend SaaS, audits externes.
- **Hardware** : intégrateur 1, test/réparation 1; pas d'ingénierie de silicium.
- **Commercial** : partenariats contenus, écoles et pilotes B2B, produit et support.

Ce sont des profils d'équipe hypothétiques pouvant être mutualisés, pas une estimation de devis RH.

## Dépendances bloquantes

Publisher validé avant boîtier commercial; format d'échange stabilisé avant apps mobiles; processus de clés et révocation avant Enterprise; benchmark CPU/mémoire et graph joins avant achat en nombre de nœuds RVV; licences avant vente de gros corpus scientifiques; preuve conformité avant communication « garanti expert ».

## Backlog P0 (prochaine itération concrète)

1. Définir avec les mainteneurs de Kristal un adaptateur officiel projection/exchange pour v6.
2. Remplacer démo par streaming Reader Core Rust, JSON schema strict et signatures production.
3. Produire un BoKristal école de 100–1 000 assertions avec revue de sources et comparateur.
4. Concevoir UX explorer provenance/incertitude/contradictions et audit de langue.
5. Industrialiser builds déterministes et SBOM; test security sur zip/bundles.
6. Installer une carte BookDock de référence pour mesurer watt/latence, sans design PCB personnalisé.
