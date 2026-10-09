# Spécification proposée — `bokristal.exchange/1`

**Statut : proposition — non norme Kristal adoptée.** Le code v0.1 implémente un sous-ensemble expérimental nommé `bokristal.exchange/demo-1` : manifeste + `records.jsonl`, de taille limitée, intégrité SHA-256. Le schéma production ci-dessous n'est PAS mis en œuvre par ce code.

## Structure d'un paquet production

```text
<book-id>-<edition>.bok/
  book.json                  # manifeste d'édition, UTF-8, inspectable
  provenance/
    sources.jsonl            # sources, droits, date d'accès, checksums
    reviews.jsonl            # décisions de validation signées
    issues.jsonl             # erreurs connues/corrections
  states/
    pins.json                # états Kristal exacts + références
  content/
    index.json               # segments + profils + checksums
    segments/000001.jsonl   # au moins une surface textuelle pour édition ouverte
    segments/000002.*       # autres profils physiques optionnels
  human/
    index.md                 # sommaire humain
    attribution.md           # droits et usages autorisés
  signatures/
    release.dsse.json       # signature de publication liée au manifeste
  optional-runtime/
    sqlite/*                # non canonique, jamais aveuglément trusted
```

## `book.json` — champs obligatoires de la cible

- `format_version`, `book_id` UUID/URI, `edition_id`, `title`, `languages`, `edition_published_at` et `publisher`.
- `classification`: `public|internal|confidential|restricted`.
- `license`: SPDX quand possible, plus `rights_url`, politiques dérivées, droits par segment si hétérogènes.
- `content_descriptors[]`: chemin relatif contrôlé, taille, type, profil de matérialisation, SHA-256, ordre logique et éventuel codec.
- `state_pins[]`: engagement logique Kristal exact fourni par l'implémentation de référence; version standard + contexte de validation.
- `review_attestations[]`: acteur, scope, méthode, date, qualification, échantillonnage, limites; jamais simple booléen `verified`.
- `coverage`: domaines couverts, périodes, langues, zones, lacunes connues, fraîcheur.
- `compatibility`: version de Reader, transformations, annexes natives, capacités requises.
- `safety`: niveau scientifique, avertissements d'usage, action interdite/insuffisance d'information.
- `security_profile`: `open|signed|private-device|managed|regulated`; contrôle de clés distinct de l'autorité.
- `derivation`: outils (incluant modèles IA), code, paramètres, snapshots sources, provenance de build.
- `distribution`: canaux, mises à jour, ressources et taille estimées, dépendances optionnelles.

## Enregistrements et incertitude

**Ne pas remplacer Kristal v6 par un `certainty: 0.92`.** Un record canonique doit conserver valuations typées, coordonnées, applicabilité, provenance et evidence, validation/reconnaissance et rôle/actionability. Les valeurs `unknown` / `not_applicable` sont des états sémantiques, pas des nombres. L'exemple `uncertainty: low` du prototype est une **annotation de démo**, non une représentation canonique v6 et ne peut pas être projetée automatiquement comme valuation.

## Transformations physiques

Autoriser segments JSONL en clair, CSV/Arrow/Parquet par profil, graphes natifs, AST, compression et dictionnaires locaux. Les ID locaux ne traversent jamais les frontières comme identités. Les descriptions de segment doivent permettre de reconstruire sans perte la représentation logique, ou déclarer explicitement un profil `lossy` inapte à servir le canon.

## Validation et lecture

- Parsing sécurisé : rejeter chemins absolus, `..`, symlinks, noms dupliqués, zip bombs, quotas dépassés, manifeste/segment mal typés.
- Vérifier digests, signatures indépendantes, chaîne de confiance hors bande, licences, restrictions de client et compatibilités **avant** activation.
- Détecter le remplacement de contenu en cache; un index ne saurait prouver à lui seul la validité du canon.
- Éditions ouvertes : les parties textuelles doivent être ouvrables dans éditeur ordinaire, avec README et licence claire. Pour privées, transparence après déchiffrement *autorisé*.
- Signature éditeur ≠ revue du domaine ≠ vérité ≠ droit d'exploiter.

## Appellation `.bkz`

Dans le prototype, `.bkz` est un ZIP déterministe à deux fichiers, **pas** un conteneur production. La production pourra choisir `.bok` comme répertoire ou un wrapper standardisé; ce choix reste ADR ouvert.
