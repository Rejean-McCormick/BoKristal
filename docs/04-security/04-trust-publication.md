# Chaîne de confiance éditeur — objectif production

## Acteurs

`source rights authority → epistemic reviewer → release approver → signing service → CDN/store/drive → reader trust store → user policy`. Ces acteurs n'ont pas nécessairement le même droit; publisher et réviseur doivent être identifiables séparément.

## Signature

Recommandation : signatures déterministes Ed25519 de manifestes et de digests, paquet attesté et digest cryptographique par segment. Stocker clé de publication dans KMS/HSM ou machine offline, double contrôle de la signature commerciale. Lecture : vérifier clé publique contre trust anchor pré-établi (OS/publisher vérifié, registre éditorial utilisateur), non contre une clé arbitraire transportée dans le même archive. Chaîne de rotation et revocation épinglée à temps/édition. Journal de transparence facultatif à évaluer contre menaces et confidentialité des titres.

## Mode drive

Le drive ou stockage cloud peut livrer un fichier quelconque; il n'est pas l'autorité de vérité. Une URL HTTPS n'est pas une certification du contenu. Reader vérifie intégrité/signature et licence avant activation, puis peut conserver copie hors ligne. Si le fichier d'identité éditeur est absent, afficher `éditeur non authentifié`; permettre inspection sûre d'une démo publique locale uniquement après avertissement explicite et sans exécution de code.

## Défaillances de confiance

Clé révoquée, signature altérée, manifeste obsolète, droits expirés, perte de clé privée, compromission du compte fournisseur, lecteur hors ligne. Répondre par statuts distincts : `tampered`, `untrusted_publisher`, `revoked`, `expired_policy`, `unsupported_profile`, `unavailable_remote_proof` et ne pas conclure `factuellement faux` d'une défaillance de distribution.

## Traçabilité des corrections

Errata liés à des éditions immuables, `supersedes`, `withdrawal reason`, signature de publication et canaux de signalement. Les cache d'anciens états demeurent consultables pour recherche historique si la licence le permet, avec avertissement visible de retrait.
