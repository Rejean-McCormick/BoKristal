# BoKristal reference — 0.1.0 (2026-10-09)

## Livré et exécuté

- Spécification produit multifacette (hardware, logiciel, application, édition, confidentialité, commercial, conformité, tests, intégration kOA/Kristal).
- Prototype CLI pour builder, inspecter, vérifier l'intégrité, rechercher des termes dans plusieurs livres, générer un index SQLite FTS5, signer/vérifier digest de bundles Ed25519 contre clé fournie.
- Interface HTML minimale de lecture locale `http://127.0.0.1:8765/` après `bok serve`.
- Deux livres de démonstration, 8 tests automatisés passés, CI GitHub Actions fournie, Docker CLI offline.
- Séparation explicite des standards Kristal existants et propositions BoKristal.

## Non livré / écarts majeurs

- Aucun moteur canonique Kristal v6/v9, aucune conformance KQP v8, aucune validation humaine réelle des exemples.
- Aucun chiffrement de production, KMS, TPM/StrongBox, geolock fiable, licence enterprise, PKI/revocation ou segmentation streaming.
- Aucun lecteur natif iOS, Android, desktop ni SDK Rust, seulement des cahiers des charges; aucun appareil fabriqué.
- Pas de vrai service cloud marchand, de déploiement cluster Kristall, ni moteur de jointures de graphe.
- Prototype Python charge les archives JSONL en mémoire; ne pas exploiter sur gros corpus ou données sensibles.

## Règle de compatibilité

`bokristal.exchange/demo-1` est un format d'exploration NON STABLE et indépendant des engagements logiques du standard. Migration doit repartir des états canoniques qualifiés et des sources approuvées.

## Addendum commercial — 2026-10-09

- Ajout d'une grille indicative chiffrée des coûts et prix de vente (`docs/07-business/04-couts-et-prix-de-vente.md`), avec contribution, points morts et références matérielles. Les chiffres restent des hypothèses, pas des devis ni des tarifs commercialisés.
