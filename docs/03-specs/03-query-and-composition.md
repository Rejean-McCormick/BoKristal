# Requêtes, composition et réponses — KQP-aware

## Le modèle de réponse

Une question produit au minimum : résultats sourcés, collection d'états épinglés, statut `complete|partial|error`, couverture des nœuds/segments/versions, omissions, conflits, budget utilisé, avertissement de fraîcheur. **Aucune absence de réponse ne signifie « faux » lorsque le périmètre n'est pas couvert.**

## Types de requêtes

| Type | Lecteur démo v0.1 | Cible production |
|---|---|---|
| Mot-clé, sous-chaîne | Oui, naïf | FTS5/analyse langues, index |
| Filtres exacts subject/predicate | Oui | dictionnaires et colonnes |
| Filtres valuation, source, applicabilité | Non | KQP v8 natif via adaptateur qualifié |
| Relations 1–N saut, contraintes de graphe | Non | adjacency + join planner |
| Fusions multi-BoKristal | Résultats concaténés attribués | fédération avec plans et conflits |
| Similarité vectorielle | Non | index facultatif; provenance primaire toujours affichée |
| Résumé IA avec citations | Non | opt-in, hallucination contrôlée et sources affichées |
| Requêtes partielles distantes | Simule indisponibilité locale | KQP budget, deadlines, continuations liées aux états |

## Exemple de contrat de requête **proposé**

```json
{
  "profile": "bokristal.query/1-proposed",
  "query_id": "q-123",
  "books": [{"id":"botany.fr","edition":"2026.10","state_pin":"<engagement canonique à résoudre>"}],
  "mode": "typed_graph",
  "filters": {"subject":"taxon:123", "predicate":"has_molecule", "source_required":true},
  "budget": {"deadline_ms":1000,"max_items":50,"max_bytes":1000000,"max_nodes":10000},
  "evidence_policy": "include_provenance_and_conflicts"
}
```

La projection produit ne remplace pas les paramètres KQP v8; elle les mappe via adaptateur, sans réinterpréter librement les filtres typés.

## Fusion et contradictions

Conserver un tuple résultat `(assertion_id, book_id, edition, authority, source, coordinates, applicability, validation)`; ne pas coalescer deux affirmations différentes en une nouvelle autorité. Un alignement entre ID externes (Wikidata/Q, DOI, InChIKey) peut aider à associer des sujets, mais **ID externe ≠ preuve d'équivalence**. Identifier les ambiguïtés, règles de résolution, conflits et versions.

## Planificateur et matériel

- Pour une requête sur livre local : index local et filtres poussés au plus tôt.
- Pour plusieurs livres : comparer cardinalités, utiliser semi-join / bloom filter pour réduire transferts; partitions par sujet ou domaine non exclusives.
- Pour nœuds : protéger budget global; les requêtes enfants **partagent** le budget parent, pas de reset.
- Lire des segments immuables et pivots de dictionnaires; les noyaux RVV facultatifs accélèrent filtres contigus si benchmark favorable.
- Préférer compléter localement plutôt que traverser constamment le réseau pour les graphes fortement connexes.

## Devis de correction

Rejouer les mêmes requêtes sur une implémentation simple et une optimisée. Vérifier égalité des identités, multisets, ordre contractuel, valuations, coordonnées, sources, conflits, couverture et statuts. Les résultats par une IA doivent être **surcouches explicatives**, pas nouveaux états canoniques silencieux.

## Limits v0.1

Le prototype `bokristal.core.query` scanne chaque BookPack en mémoire et effectue de simples correspondances sous-chaîne; il ne sert pas le KQP officiel. `partial` correspond à packs manquants ou résultat tronqué, pas à une recherche exhaustive hors ligne ou sémantique. L'index FTS créé sert de preuve de matérialisation, pas encore de backend de recherche CLI.
