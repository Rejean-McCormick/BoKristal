# Infra production — non déployée

Architecture cible BookHub: Postgres pour catalogues/licences, blob storage immutable (S3-compatible ou drive vérifiable), CDN facultatif, KMS institutionnel, worker signature séparé, artefacts conteneurs signés, observabilité à données minimisées, sauvegardes chiffrées. BookDock Lite est indépendant de ce service. Aucune configuration production n'est activée dans ce dépôt; seul `deployment/compose.demo.yml` réalise une génération locale CLI sans réseau.

Ne pas confondre un drive fournisseur et un annuaire Kristal v10 : le drive conserve des octets; un répertoire découvre des nœuds; un snapshot Kristal épingle des états sémantiques exacts.
