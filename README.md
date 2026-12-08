<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](docs/MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

# BoKristal — Book-Kristal / dépôt de référence multifacette

**État : PROPOSITION DE PRODUIT + PROTOTYPE DE DISTRIBUTION (v0.1) — 2026-10-09**  
**Langue de conception : fr-CA.** Code et identifiants : anglais pour portabilité.

> **Vision :** compiler une bibliothèque de connaissances structurées, vérifiées et nuancées une fois; la conserver, l'inspecter, la consulter et la combiner sur PC, smartphone, clé USB, carte SD, boîtier autonome ou réseau Kristall, avec ou sans IA générative et sans imposer kOA-Linux.

## Architecture résumée

```mermaid
flowchart TB
  S[Sources autorisées / exports personnels] --> E[Atelier éditorial IA assistée]
  E --> V[Validations: droits, provenance, exactitude, incertitude]
  V --> K[État Kristal canonique publié, si adaptateur qualifié]
  K --> X[Éditeur d'échanges / BoKristal packager]
  X --> D[Drive / CDN / cartes / USB / NAS]
  D --> P[Lecteur PC & kOA-Linux]
  D --> M[Lecteur mobile Android/iOS]
  D --> B[Boîtier Edge / bibliothèque scolaire]
  D --> N[Kristall: shards + nœuds interrogeables]
  P --> C[Composition de livres, résultats avec couverture]
  M --> C
  B --> C
  N --> C
```

**Ne pas confondre :** un BoKristal est un produit de distribution/consultation; Kristal conserve les identités, les contrats épistémiques et les engagements logiques; Kristall organise les mémoires et requêtes fédérées. La projection de démonstration fournie ici **n'implémente pas** la canonisation v6 ni les engagements v9; son `records_sha256` ne constitue PAS un engagement logique Kristal.

## Livrables

| Domaine | Emplacement | Statut |
|---|---|---|
| Vision, produits et variantes | `docs/00-strategy`, `docs/01-product` | Spécification proposée |
| Architecture hardware / software / cloud / mobile | `docs/02-architecture`, `docs/05-hardware` | Référence à qualifier |
| Contrats de paquets, publication, requêtes, API, composition | `docs/03-specs`, `schemas/` | Contrats proposés + démo limitée |
| Confidentialité, cryptographie, conformité | `docs/04-security` | Threat model + exigences; PAS certifié |
| Opérations, QA, résilience, coûts, commercial | `docs/06-operations` à `docs/08-quality` | Plan de livraison |
| Alignement Kristal/kOA & ADR | `docs/09-ecosystem`, `docs/adr` | Distinctions explicites |
| `bokristal/` | Build, inspect, verify, lexical search, SQLite FTS, signature Ed25519, HTTP local | **Code exécutable de démonstration** |
| `tests/`, `.github/workflows` | Tests CI | Exécutables |
| `examples/` | Livres école et science **non validés** | Démonstration uniquement |
| `deployment/` | Conteneur CLI désactivé réseau | Démo, pas serveur production |

## Démarrage rapide, sans installation de dépendances

```bash
cd BoKristal_Full_Repository_2026-10-09
PYTHONPATH=. python -m bokristal.cli build examples/education/primary-plants.json /tmp/plantes.bkz
PYTHONPATH=. python -m bokristal.cli build examples/science/molecules.json /tmp/molecules.bkz
PYTHONPATH=. python -m bokristal.cli verify /tmp/plantes.bkz
PYTHONPATH=. python -m bokristal.cli search /tmp/plantes.bkz /tmp/molecules.bkz --subject concept:photosynthesis
PYTHONPATH=. python -m bokristal.cli index /tmp/plantes.bkz /tmp/plantes.sqlite
PYTHONPATH=. python -m pytest -q
```

`pip install -e '.[test]'` peut installer la commande `bok`, si le gestionnaire de paquets dispose de ses dépendances. La signature nécessite `cryptography` :

```bash
PYTHONPATH=. python -m bokristal.cli keygen /tmp/editor-private.pem /tmp/editor-trusted.pub.pem
PYTHONPATH=. python -m bokristal.cli sign /tmp/plantes.bkz /tmp/editor-private.pem /tmp/plantes.sig.json
PYTHONPATH=. python -m bokristal.cli verify-signature /tmp/plantes.bkz /tmp/plantes.sig.json /tmp/editor-trusted.pub.pem
```

**Attention :** le lecteur fourni ne fait pas de requêtes de graphe multi-saut, de jointures sémantiques, d'enveloppes chiffrées, d'identification biométrique, de licence à distance, de chiffrement matériel, de validation épistémique ni de synchronisation. Les normes et interfaces de ces capacités sont décrites comme cibles. La démo comprend une interface HTML locale sur `http://127.0.0.1:8765/` après `PYTHONPATH=. python -m bokristal.cli serve /tmp/plantes.bkz /tmp/molecules.bkz`. `serve` n'écoute que localhost, sans TLS/authentification : ne pas exposer sur Internet.

## Ordre de lecture recommandé

1. [Décisions exécutives](docs/00-strategy/01-decisions.md) et [portefeuille de produits](docs/01-product/01-variants.md)
2. [Architecture intégrale](docs/02-architecture/01-overview.md) et [matériel](docs/05-hardware/01-reference-designs.md)
3. [Spec du paquet](docs/03-specs/01-package-format.md), [cycle de publication](docs/03-specs/02-publisher-pipeline.md), [requêtes](docs/03-specs/03-query-and-composition.md)
4. [Sécurité](docs/04-security/01-security-tiers.md) et [threat model](docs/04-security/02-threat-model.md)
5. [Livraison](docs/06-operations/01-roadmap.md) et [critères d'acceptation](docs/08-quality/01-acceptance.md)
6. [Alignement des sources](docs/09-ecosystem/01-source-alignment.md)

## Priorités de construction

**P0** : lecteur local desktop + format inspectable et signé + contenu école de petit périmètre.  
**P1** : édition et chaîne de revue + mises à jour delta + application mobile + démonstrateur de composition.  
**P2** : édition entreprise chiffrée avec attestation de périphérique + administration + conformité.  
**P3** : graphes scientifiques massifs, boutiques et réseau Kristall distribué.

Voir aussi [coûts et prix de vente — version chiffrée](docs/07-business/04-couts-et-prix-de-vente.md).

Tous les prix et performances dans les documents sont des **hypothèses de conception** jusqu'à BOM sourcée, prototype et mesures.
