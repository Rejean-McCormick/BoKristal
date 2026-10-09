# APIs, événements et compatibilité

## API locale de démonstration actuelle

`bok serve <path1.bkz> ...` écoute seulement `127.0.0.1:8765` avec `GET /health`, `GET /v1/query?term=&subject=&predicate=&limit=`. Pas d'authentification, TLS, reprise ou limites strictes de temps : **interdit sur réseau public**. Schéma de la réponse démo dans `schemas/demo-query-response.schema.json`.

## API cible lecteur (proposée)

```text
POST /v1/library/import           fichier ou référence locale; asynchrone
GET  /v1/library/books            livres et éditions activés
GET  /v1/library/books/{id}       manifeste, droits, couverture
POST /v1/query                    requête typée et budget global
GET  /v1/query/{id}/continuation  curseur opaque épinglé
GET  /v1/records/{id}             texte + provenance + contexte autorisé
POST /v1/library/activate         édition épinglée; action locale authentifiée
POST /v1/reports                  erreur éditoriale (consentement explicite)
```

### Réponses

- `200` complet; `206` requête partielle lorsque client supporte le statut, sinon `200` avec `status=partial` vérifiable.
- `400` schéma / contraintes invalides, `401/403` authentification/autorisations, `404` livre inaccessible, `409` conflit de versions / mismatch cursor, `412` signature/attestation invalide, `413` quota, `422` incompatibilité sémantique, `429` budget, `503` couverture service insuffisante.
- Ne jamais placer des secrets en paramètres URL, ne pas journaliser contenus sensibles sans permission.

## Événements internes proposées

`bok.release.built`, `bok.review.completed`, `bok.release.signed`, `bok.release.published`, `bok.release.revoked`, `bok.library.activated`, `bok.segment.missing`, `bok.query.partial`, `bok.cache.evicted`.

Chaque événement: `event_id`, `schema_version`, `publisher`, `book_id`, `edition_pin`, `occurred_at`, `idempotency_key`, `trace_id`, `classification`. Les récepteurs doivent rendre l'opération idempotente et ne pas assumer livraison exactly-once. Les événements n'attribuent pas à BoKristal l'autorité d'exécuter des actions dans Konnaxion, Orgo ou les applications métiers.

## Authz et multi-tenant

Identity provider/OIDC pour BookHub; authorization par rôle, groupe, attribut de classification et portée segment/article. Jamais faire confiance au client pour appliquer la seule politique de visibilité d'un serveur entreprise. Index dérivés doivent recevoir les mêmes ACL ou être cloisonnés pour prévenir inférence d'existence et fuites par suggestions.

## Bibliothèque tierce

Publier un SDK `reader-core` avec API de vérification pure et lecture streaming, ABI stable et conformance test suite. Les lecteurs indépendants doivent pouvoir fonctionner sans compte BoKristal ni abonnement.
