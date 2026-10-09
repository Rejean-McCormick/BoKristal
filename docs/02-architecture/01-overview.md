# Architecture logicielle de production — cible v1/v2

## Plans séparés

```text
  CONTENT / EPISTEMIC PLANE    Kristal state + attribution + valuations + contexts
           │ adapter qualifié (pas une conversion JSON libre)
           ▼
  PUBLICATION PLANE           Publisher Studio → Policy Gate → sign → BookPack
           │
           ▼
  DISTRIBUTION PLANE          Drive / CDN / media / BookHub / école / privé
           │
           ▼
  CONSUMPTION PLANE           Reader SDK → index local → recherches → UI/API
           │
           ├─ Personal overlays (annotations et mémoire, séparées)
           └─ Composition / Kristall Query Coordinator (optionnel)

  CONTROL / SECURITY PLANE    clés, identité, licences, conformité, journaux
```

La source de vérité n'est **jamais** un index SQLite ni un cache vectoriel. Les BookPacks sont des représentations d'échanges. Aucun composant BoKristal ne peut s'approprier l'autorité d'une source ou d'un autre service kOA.

## Blocs logiciels, responsabilités et langages de référence

| Module | Responsabilité | Pile suggérée | Exécution |
|---|---|---|---|
| `publisher-ingest` | Recevoir sources explicites / exports / licences | Python, connecteurs | Studio |
| `publisher-normalize` | Lexicalisation, mapping, identifiants, langues | Python + Da'at adapter | Studio |
| `review-workbench` | Approbation, contre-preuves, logs, édition | web TypeScript + backend | Studio |
| `validation-engine` | Schémas, liens, licences, contrôles épistémiques | Rust/Python | Build et CI |
| `release-compiler` | Snapshot exact, segments, dictionnaires, échanges | Rust; spécification testée | Build |
| `signing-gateway` | Signature, politique d'autorisation | KMS/HSM ou clé offline | Release |
| `bookhub-catalog` | Versions, contrôle d'accès, manifeste de téléchargement | API + PostgreSQL | Serveur |
| `book-distributor` | Téléchargements résumables, CDN, delta | Object storage HTTPS | Service |
| `reader-core` | Vérification, décodage, budget, requêtes | **Rust** bibliothèque commune | PC/mobile/ARM/RVV |
| `reader-index` | Index FTS, colonnes, graphes, vecteurs facultatifs | SQLite FTS5 + moteurs profilés | Appareil |
| `reader-desktop` | Interface desktop accessible | Tauri/Rust + WebView (proposé) | Win/macOS/Linux |
| `reader-android` | Application Android, import SAF, KeyStore | Kotlin + JNI/UniFFI | Android |
| `reader-ios` | Fichiers, Secure Enclave/Keychain | Swift + FFI | iOS/iPadOS |
| `reader-web` | Inspection de contenu public dans navigateur | WASM, pas de secrets locaux persistants | Web |
| `bok-vault` | Enveloppes chiffrées et politiques d'ouverture | Rust + KMS + plateform APIs | Privé |
| `bok-mesh` | Placement/replication, routage KQP fédéré | Rust/Go | Serveurs |
| `ai-adapter` | Résumés et explications, uniquement avec contexte cité | adaptateur optionnel | Sur demande |

**Pourquoi Rust pour le Reader Core ?** Portabilité, contrôle mémoire, coût idle réduit, FFI et possibilité de kernels CPU spécialisés. C'est une décision recommandée, non une contrainte du format. Un lecteur tiers peut être en C++, Java, Swift ou Python s'il respecte les invariants.

## Topologies

- **S0 — portable pur :** l'app lit `.bkz`, construit un index dans un cache local et ne contacte aucun serveur.
- **S1 — école :** un BookDock sur réseau local distribue et met en cache; smartphones et PC continuent hors ligne après téléchargement.
- **S2 — équipe :** serveur privé publie des éditions signées, journaux d'accès côté serveur, lecteur chiffré + SSO.
- **S3 — scientifique :** catalogue d'états épinglés + index sur fragments + requêtes avec couverture KQP.
- **S4 — entreprise fédérée :** répertoires v10, annuaires privés, clés par domaine, failover, gestion de versions et attestations.

## Trajets à interdire

- Appeler automatiquement un LLM distant avec des données privées; pas de consentement implicite.
- Laisser un index reconstituer des champs manquants par supposition.
- Laisser un lecteur BoKristal écrire dans une base d'autorité de l'entreprise.
- Traiter une signature d'éditeur comme un certificat de validité scientifique.
- Bloquer totalement l'usage hors ligne des éditions ouvertes à cause d'un système de licence.

## Capacité du produit

Le bénéfice smartphone doit être présenté comme **accès à des connaissances précompilées et consultables localement**, et non « davantage de RAM/CPU ». Les éditeurs peuvent distribuer de petits sous-ensembles pour ne pas saturer l'espace utilisateur.
