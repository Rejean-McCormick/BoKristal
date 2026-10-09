# Matrice d'exigences vérifiables / Definition of Done

Chaque exigence est datée et vérifiable; `demo` signifie testée par le prototype, `future` signifie spécification seulement.

| ID | Exigence | Test de qualification | Statut |
|---|---|---|---|
| BOK-F-001 | Build déterministe d'un même JSON source | deux bundles byte-identiques | **demo** |
| BOK-F-002 | Rejet d'archive altérée | hash mismatch → erreur | **demo** |
| BOK-F-003 | Inspection texte ouvrable sans app propriétaire | `records.jsonl` + lecteur ordinaire | **demo** |
| BOK-F-004 | Signature contre clé publique de confiance fournie | Ed25519 valide; altération refuse | **demo** |
| BOK-F-005 | Recherches multi-livres gardent provenance | deux packs → résultats attribués | **demo** (lexical seulement) |
| BOK-F-006 | Nœud manquant ne donne pas « faux » | `status=partial` | **demo** |
| BOK-F-007 | Matérialisation index reconstruisible | effacer/regénérer SQLite | **demo** |
| BOK-F-008 | Filtres valuation/applicabilité KQP | suite officielle v8 + source pins | **future** |
| BOK-F-009 | Validation canon v6/v9 sans perte | comparateur + conformance | **future** |
| BOK-F-010 | Signature avec PKI + revocation | qualification rollover/kill | **future** |
| BOK-F-011 | Chiffrement T2–T4 | pentest + perte appareil + accès non autorisé | **future** |
| BOK-F-012 | Android/iOS offline | tests avion, faible espace, background | **future** |
| BOK-F-013 | Reader respect ACL sur index | tests d'inférence et multi-tenant | **future** |
| BOK-F-014 | Update delta + rollback | corruption partielle, coupure pendant update | **future** |
| BOK-F-015 | Read-only canon et overlay séparé | permissions + hash invariant | **future** |
| BOK-F-016 | D5 RVV utile en production | comparatif RVV on/off & x86/ARM Wh/requête | **future** |
| BOK-F-017 | Réponse KQP complète inclut conflits/omissions | suite KQP officielle + réseau indispo | **future** |
| BOK-F-018 | School privacy/accessibility | WCAG et revue protection des mineurs | **future** |
| BOK-F-019 | Chaîne de licence prouvée | inventaire droits par assertion/segment | **future** |
| BOK-F-020 | Claims écologiques chiffrés | ACV ou protocole LCA documenté | **future** |

## Test corpus et performance

Préparer 10k, 1M, 100M relations, trois densités de graphe, cinq langues et segments chiffrés. Évaluer P50/P95/P99 par mode cold/warm, CPU-time, RAM peak, I/O, Wh requête, Wh build, taux de cache, vitesse import, taille index/source, exactitude, coverage + source pins. Les requêtes de santé doivent être encadrées par reviewers et doivent distinguer bibliographie et recommandation clinique.

## Gate avant production T3/T4

Audit crypto/PKI indépendant; exercices ransomware et restores; revue juridique licences/consentements; inventaire vulnérabilités; certificats et conformité device; droits de suppression, support des lecteurs isolés, incident response, documentation d'attaque résiduelle, accord client et responsabilité du contenu.
