# BookVault Appliance — plan concret de protections graduées

## Profils de sécurité produits

**Mode libre** : BookStick/BookDock avec pack en clair signé, lecteur read-only et mise à jour signée; aucun compte, biométrie, géofence ni licence distante.

**Mode privé individuel** : SSD/BoKristal chiffré et clé protégée par secret utilisateur et/ou Keychain/Keystore, récupération par procédure documentée. Biométrie comme mécanisme de déblocage OS et non comme « clé biométrique » reproductible. Clé de sauvegarde chiffrée hors du même appareil.

**Mode entreprise** : Boot signé/attesté, TPM ou enclave de sécurité gérant la clé non exportable quand disponible, gestion de clé maître par KMS institutionnel, clé de livre enveloppée par machine et groupe d'utilisateurs, OIDC/SSO et journaux d'accès au niveau service. Une politique offline exige explicitement une durée de validité, éventuellement un renouvellement périodique; une révocation réseau immédiate ne peut pas bloquer les copies déjà ouvertes hors ligne.

## Verrous sollicités — garanties réelles

| Mécanisme | Possible | Promesse interdite |
|---|---|---|
| PIN | déverrouiller app/KEK avec throttling OS | PIN court inviolable |
| biométrie | contrôle d'accès à clé protégée par OS | empreinte intégrée au fichier |
| host device binding | enveloppe pour clé non exportable TEE/TPM | numéro série comme chiffrement |
| localisation | politique de contexte lors accès en ligne | GPS inviolable/offline incontestable |
| hardware security module | protection clés serveur / signature | impossibilité de divulgation après lecture |
| chiffrement par contenu | confidentialité disque volé | non-copiabilité d'un document visible |
| read-only/immutabilité | interdiction de mutation in-place | secret ou droit exclusif |

## Chaîne de boot et mises à jour

ROM/UEFI vérifié → chargeur signé → kernel signé → rootfs vérifié (dm-verity/équivalent) → service Reader attesté → clés déverrouillées par politique → index reconstruits dans domaine protégé. Si carte choisie n'offre pas ce chemin, descendre d'une classe de sécurité; aucun fallback silencieux. Écrire mises à jour sur slot inactif puis activation atomique avec rollback signé.

## Préserver le secret des index

Ne pas générer une base SQLite en clair qui révèle tous les termes d'un livre chiffré. Indexer dans un volume lui-même chiffré, effacer le cache sur déconnexion selon politique, cloisonner tenants et faire tests de fuites via suggestions, statuts HTTP et journaux. Les fichiers temporaires de compilation sont classifiés au niveau le plus haut de leurs sources.

## Fabrication et UX de sécurité

Clé de signature éditeur reste hors appareil en production; chacun a une identité/clé de lecteur différente; affichage du statut du certificat et de la dernière validation; restauration via certificat de reprovisionnement; arrêt des fonctionnalités « sensible » sans appareil reconnu, avec erreur explicite et support utilisateur. Éviter la biométrie obligatoire pour raisons d'accessibilité et de support légal.
