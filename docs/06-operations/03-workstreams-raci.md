# Organisation du programme et responsabilités

## Gouvernance proposée

| Travail | Responsable pratique | Consultés | Gate |
|---|---|---|---|
| sémantique et compatibilité | mainteneur Kristal / intégration Da'at | éditeurs, SDK | changement standard qualifié |
| publication et autorité des livres | éditeur BoKristal | juriste, expert domaine | validation et reconnaissance distinctes |
| service Publisher Studio | engineering lead publishing | archivistes | artefacts reproductibles |
| Reader mobile/desktop | SDK lead | UX, sécurité, accessibilité | suite d'équivalence |
| chiffrement / PKI | security lead et DSI client | juridique, fournisseur TPM | audit tiers |
| hardware / usine | responsable industrialisation | exploitation, sécurité | DVT/PVT + certificats |
| catalogue et licences | product/rights owner | commercial, finance | droits documentés |
| déploiement entreprise | client IT owner | Orgo/IK si intégration | acceptation IT + restore |

**R** exécute, **A** approuve dans son domaine, **C** conseille, **I** reçoit le résultat. Une approbation BoKristal de diffusion ne change pas la reconnaissance sémantique Kristal ni une autorisation d'exécution d'Orgo.

## Cadence

Spécification bimensuelle, revue bugs/sécurité hebdomadaire, release candidate mensuelle en phase pilote; revues domaine selon cadence de contenu, incidents critiques immédiatement. Registre ADR requis pour choix irréversibles. Aucun nouveau SKU hardware n'est annoncé sans tests d'endurance et contrat de support.
