# Alignement avec les archives de l'utilisateur — registre de traçabilité

**Sources locales consultées** (snapshots fournis par l'utilisateur, non dépôts en ligne vérifiés) :

1. `znapshot_Kristal-Framework_10091237.zip`, notamment `docs/00_STATUS.md`, `docs/02_ARCHITECTURE.md`, `docs/03_CORE_INVARIANTS.md`, `docs/10_MATERIALIZATION.md`, `docs/13_FEDERATION_SHARDS_AND_REFERENCES.md`, `spec/v8/Query-Protocol.md`, `spec/v10/Architecture.md`, `spec/v10/Directories-and-Federation.md`.
2. `znapshot_kOA_Digital_Ecosystem_10091355.zip`, notamment `docs/1-Overview/Integration-Kristal-v6.md`, `docs/1-Overview/Components-Kristal-and-Daat.md`, `docs/1-Overview/Components-Orgo.md`.
3. `koa_linux_hardware_technical_foundation_v1_1(1).zip`, notamment `08_SD_KRISTAL_CARDS_AND_PHYSICAL_KNOWLEDGE.md`, `14_GEN1_VARIANTS_AND_CONFIGURATION_MATRIX.md`, `16_SOFTWARE_HARDWARE_CONTRACTS.md`.
4. Étude commerciale antérieure : `BoKristal_etude_commerciale/BoKristal_Potentiel_Commercial_2026-10-09.md`.
5. Plan distribué antérieur : `plan_koa_kristall_2026_10_09/` (hypothèses à qualifier, non standard normatif).

## Ce que ces sources supportent directement

| Source | Invariant ou décision réellement documentée | Application à BoKristal |
|---|---|---|
| Kristal v9 Architecture | état logique ≠ matérialisation; Exchange ≠ Runtime; repack ≠ révision logique | BookPack comme distribution, index reconstruisible |
| Kristal v9 Invariants | `INTEGRITY != AUTHENTICITY`, `AUTHORITY != FACTUAL CORRECTNESS`; `CACHE != AUTHORITY` | séparer hash, signature, revue, source |
| Kristal v9 Materialization | segments, facteur, dictionnaire, colonnes et AST natives possibles | optimiser stockage sans uniformiser tout en triplets |
| Kristal v9 Federation | shards sémantiques ≠ segments physiques; remote absence ≠ logical absence | construire cluster partiel sans faux négatif |
| Kristal KQP v8 | query budgets; `complete|partial|error`, continuation liée aux états | résultats hors ligne/fédérés avec couverture |
| Kristal v10 Status | `10.0.0-draft.3.1`, hôte/directory distincts des états | BookHub = infrastructure, pas autorité |
| kOA Digital Ecosystem v6 | baseline v6 épinglée `6.0.0`, `valuations[]`, coordonnées, applicabilité, séparation rôles | ne pas substituer `confidence` simpliste |
| kOA Components Orgo | Orgo propriétaire des workflows, non global control plane | Reader ne déclenche pas effets externes |
| kOA Components Kristal / Da'at | Da'at anti-corruption; EncyKlopedia acquisition, UCKK projections | Publisher Studio utilise adaptateurs |
| Koali Gen1 card spec | multi-cartes comme interface; SD pour transport pas SSD de travail | BookStick/BookDock et événements d'éjection |

## Ce qui vient des choix de conception NOUVEAUX de ce dépôt

- La gamme `BOK Open/School/Scholar/Memories/Team/Enterprise` et les tiers T0–T4.
- Les noms `BookPack`, `BookHub`, `BookVault`, les classes R0–R4.
- Le format expérimental `bokristal.exchange/demo-1`, son SHA256 sur JSONL, les commandes `bok`.
- Le découpage de productisation, les équipements D0–D6, les BOM, les calendriers et hypothèses prix.
- La future pile Rust/Swift/Kotlin, les endpoints BookHub, la politique d'activation et les profils de chiffrement.
- Les mécanismes opérationnels proposés de mise à jour delta, PKI, licences et DRM éventuels.

**Ces éléments ne sont pas attribués à la norme Kristal existante.** Leur adoption exige ses processus de changement et une qualification des adaptateurs.

## Contraintes de vocabulaire

Pas de `certainty_level`/`uncertainty` canonique v5 si projetant du v6; utiliser valuations et statuts typés. Ne pas dire « vérifié par IA » si simplement extrait. Pas d'appropriation d'une assertion d'une autorité externe par simple indexation, ni de métadonnées privées dans l'annuaire public.

## Références externes matérielles et sécurité vérifiées en octobre 2026

- Banana Pi F3 : https://wiki.banana-pi.org/Banana_Pi_BPI-F3
- Raspberry Pi CM5 : https://www.raspberrypi.com/documentation/computers/compute-module.html
- Android Keystore/StrongBox : https://developer.android.com/privacy-and-security/keystore
- Apple Secure Enclave : https://developer.apple.com/documentation/security/protecting-keys-with-the-secure-enclave
- OWASP MASVS : https://mas.owasp.org/MASVS/

Ces liens servent de base de conception; les SKU et tarifs réels seront figés au procurement. Les schémas `demo-1` sont volontairement un produit de ce projet et ne prouvent pas conformité aux formats officiels.
