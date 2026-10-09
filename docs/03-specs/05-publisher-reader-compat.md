# Matrice de compatibilité et validation d'édition

| Échange | Reader demo | Reader v1 cible | kOA-Linux | Mobile | Kristall Mesh |
|---|---|---|---|---|---|
| `demo-1` UTF-8 JSONL | implémenté | migration, pas canon | outil CLI de test | non | non |
| `exchange/1` texte | à faire | obligatoire | runtime SDK | obligatoire | obligatoire |
| `exchange/1` segments | à faire | obligatoire | oui | streaming | oui |
| `exchange/1` colonnes | à faire | profil optionnel | optionnel | optionnel | recommandé |
| enveloppe chiffrée | à faire | option privée | OS policy | TEE/Keychain | KMS/TPM |
| `kristal-query/1.0` | **non** | adaptateur qualifié | qualification | option | requis |
| Kristal State v6 canon | **non** | via adaptateur conforme | baseline pin | via projection | via projection |
| V9 state pins / v10 directories | **non** | description/interop | progressivement | lecture | cible |

## Test du contrat

Pour chaque pack de production, archiver : source commit, version du compiler, toolchain, test corpus, politiques, fichiers de preuve des licences, sortie comparateur canon/projection, résultat des signatures et compatibilité mobile/desktop. Un consommateur qui ne comprend pas une propriété sémantique obligatoire doit refuser ou afficher une perte documentée, jamais la supprimer silencieusement.

## Plans de migration

- De `demo-1` vers production : rééditer depuis les sources/états Kristal approuvés; jamais assimiler des `uncertainty` demo à `valuations[]`.
- De v6 à v9/v10 : traiter migration comme projet propre du standard, et conserver l'intégration active kOA v6 tant qu'une nouvelle qualification n'est pas effectuée.
- Du « drive comme stockage » au catalogue : ajouter métadonnées de distribution, clés signées et versionning, pas de couplage du contenu au fournisseur de drive.
