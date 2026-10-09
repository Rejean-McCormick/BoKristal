# Contrats kOA / Kristal / Kristall — interfaces, non transfert d'autorité

## Positionnement

BoKristal vit au-dessus de Kristal. BoKristal n'est ni moteur de gouvernance, ni base canonique, ni collecteur autonome de données privées. Il peut être distribué et lu sans installer kOA; lorsqu'il est intégré, il respecte les propriétaires de domaines existants.

| Système | Propriétaire de | Interaction BoKristal proposée |
|---|---|---|
| **EncyKlopedia** | découverte, acquisition, captures de sources | Publisher Studio consomme handoff de corpus |
| **Da'at** | mapping/ACL/anti-corruption vers Kristal | adapter source vers contrat canonique |
| **Kristal** | états épistémiques, identités, validation/recognition | publie état exact / Exchange |
| **Kristall** | composition/fédération de références épinglées | livre/ensemble comme point d'accès aux états |
| **UCKK** | projections de consommation/présentation | lecteur peut consommer projections autorisées |
| **Orgo** | workflow / tâches / outbox | orchestrer job de publication, sans écrire état Kristal |
| **Konnaxion** | décisions/gouvernance relevant de son domaine | contrôle d'approbation par IK si applicable |
| **kOA-Linux** | activation des services et ressources locales | quota cache, sandbox, démarrage à la demande |
| **Ariane** | interface et aide, selon son runtime | recherche BoKristal comme outil en lecture seule |

## Flux minimal compatible avec le pin v6 actuel

`source → EncyKlopedia → Da'at → Kristal State v6 reconnu/publie selon policy → projection de distribution BookPack → lecteur`.

Le code Python de ce dépôt **ne contient pas cet adaptateur**. C'est une voie future et il faut éviter de promettre que `examples/*.json` représentent des états `kristal_state` conformes.

## Alignement des contrats KQP / v9/v10

- `kristal-query/1.0` : résultat partiel, budget global, continuation liée à état, conflits et évidence; le prototype implémente une simple idée de couverture, pas KQP.
- v9: les segments d'un BookPack n'altèrent pas le state snapshot et peuvent être distribués, sans fusion de propriétaires.
- v10: les annuaires de BookHub servent à trouver lieux d'hébergement; ils ne définissent pas la composition exacte, qui reste épinglée à des états v9.
- IK: les messages de publication sont des événements/instructions filtrés par autorité; aucune mutation directe des bases internes d'Orgo, Konnaxion, Kristal.

## Exigences pour un futur ADR d'intégration

1. Contrat d'entrée de Publisher Studio depuis Da'at.
2. Contrat de sortie du générateur Exchange v6 vers BookPack (sans perte de valuations, coordinates, applicability, actionability).
3. Validation des hashes canoniques JCS-RFC8785 du standard v6 avec suite upstream.
4. Contrat exact des références v9/v10 si utilisé.
5. Interop Reader UCKK et événements Koali `card.safe_to_remove`.
6. Revue de compatibilité de chaque pin en cas de nouvelle release du standard.
