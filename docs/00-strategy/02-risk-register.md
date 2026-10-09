# Risques prioritaires et arbitrages

| Rang | Risque | Gravité | Mesure d'atténuation / responsable |
|---|---|---|---|
| 1 | Confusion entre publication IA et vérité vérifiée | Critique | reviewer expert, attestation de portée; lead éditorial |
| 2 | Mutation canon v6 par simplification | Critique | adaptateur upstream, test de conservation; architecte Kristal |
| 3 | Violation licence, droit d'auteur, données privées | Critique | provenance, revue juridique, contrats; content ops |
| 4 | Chiffrement vendu comme DRM parfait | Critique | threat model + disclosures; lead sécurité |
| 5 | Requêtes partielles perçues comme « non » | Élevée | KQP coverage UI; lead SDK |
| 6 | Coûts de revue scientifique non viables | Élevée | domaines limités, revues hiérarchisées; produit |
| 7 | Duplication de caches et RAM sur mobile | Élevée | segmentation + quotas et streaming; équipe mobile |
| 8 | Lock matériel casse migration/récupération | Élevée | key escrow institutionnel et restore tests; sécurité |
| 9 | RISC-V trop immature pour stack prod | Moyenne | ARM/x86 fallback; responsable hardware |
| 10 | Contenu périmé dans domaines changeants | Élevée | expiration et stratégie d'errata; éditeur |
| 11 | Recommandations médicales indues | Critique | documentaire seulement, comité experts; safety lead |
| 12 | « Écologique » sans analyse lifecycle | Élevée | ACV comparative mesurée; product science |

## Ordre de décisions qui réduit l'irréversibilité

1. Prototype logiciel de conversion **sans** imposer hardware.
2. Contrats + test de corpus + revue contenu.
3. Pilote utilisateur et correction mobile.
4. Chaîne de signature/licences et commerce.
5. Matériel custom seulement lorsque volume justifie fabrication et support.
6. BPI-F3 RVV seulement avec profil d'optimisation vérifié et SLA envisageable.
