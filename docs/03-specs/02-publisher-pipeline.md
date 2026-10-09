# Publisher Studio — chaîne industrielle de connaissance

```mermaid
flowchart LR
 A[Acquisition sous licence] --> B[Captures immuables]
 B --> C[Extraction assistée IA]
 C --> D[Mapping Da'at / Kristal]
 D --> E[Contrôles automatiques]
 E --> F[Review humaine / experte]
 F --> G[Validation scientifique / éditoriale]
 G --> H[Reconnaissance selon autorité]
 H --> I[Publication échange + signature]
 I --> J[Distribution BookHub]
 J --> K[Retrait/errata et nouvelle édition]
```

## Étapes avec entrées, preuves et sorties

| Étape | Entrée | Sortie requise | Politique de qualité |
|---|---|---|---|
| P0 discovery | APIs, bases, fichiers, textes | source registry + droits | licence documentée |
| P1 capture | bytes originaux | checksums + date/source | preuves conservées |
| P2 extraction | corpus et outil IA | propositions structurées, extraits source | jamais « vérifié » |
| P3 mapping | propositions | artefacts Kristal via Da'at | types et identités approuvés |
| P4 validation auto | état de travail | rapport de schéma, doubles, contradictions | blocage des erreurs graves |
| P5 revue | lots de records | attestations signées et motifs | reviewers indépendants selon risque |
| P6 publication | snapshot exact | BookPack + signature + SBOM + droits | séparation build/release |
| P7 livraison | édition immuable | URL/drive/CDN/SD | clé vérifiée par lecteur |
| P8 surveillance | signalements, nouvelles sources | issues, retraits, corrections | jamais réécriture silencieuse |

## L'IA est un compilateur d'hypothèses

Enregistrer modèle, version, prompt/outil de récupération si exportable, extraction, citation d'entrée, responsable et date. Pas d'assertion forte sans source contrôlable. Aucune validation du modèle par le même modèle ne remplace une révision appropriée. Toutes les citations vers des sources réellement consultées doivent être traçables. Distinguer conformité de schéma, concordance de source, suffisance de preuve, expertise de domaine et reconnaissance institutionnelle.

## Gradations de revue proposées

- `R0` contenu importé, pas de revue;
- `R1` conformité automatique structurelle;
- `R2` contrôle humain éditorial par échantillon;
- `R3` revue systématique de faits prioritaires avec références vérifiées;
- `R4` contrôle spécialisé indépendant pour domaines à forts impacts.

Les `R0–R4` sont **des classes produit proposées**, non des `valuations[]` normatives. Exprimer la portée (une propriété, un article, un corpus ou 3 % d'échantillon), la période de validité et les réserves; ne pas afficher une qualité générale R4 après quelques vérifications locales.

## Publication et responsabilité

Les éditions publiées sont en lecture seule logique. Le Publisher Studio conserve la possibilité de créer une **nouvelle édition** avec errata, tombstones, reclassements et comparateur. Même des éditions signées peuvent avoir des erreurs. Un système de rapports d'incidents éditoriaux doit publier délai de correction et communication; champs responsables, coûts par record vérifié, taux de correction, sources obsolètes.

## Données scientifiques/éducation

Math : équations vérifiées symboliquement où possible; éléments controversés explicités. Botanique : taxonomie versionnée, zone/géographie, saison et ambiguïtés. Chimie : InChIKey/SMILES, unités, état, température, réaction et danger; provenance primaire. Médecine : séparations strictes des preuves, mécanismes, hypothèses, études et recommandations de pratique clinique; revue et actualité spécifiques, jamais « toutes les maladies » en une édition non bornée.
