# Threat model STRIDE — BoKristal

## Actifs

(a) connaissances et leurs nuances; (b) identités/versions/autorités, signatures et provenance; (c) données privées d'entreprise/mémoire; (d) clés de signature et de lecture; (e) intégrité des requêtes et de leur couverture; (f) données et historiques personnels; (g) disponibilité de bibliothèque.

## Acteurs / frontières

Éditeur, reviewer, propriétaire des sources, consommateur, service de distribution, administrateur, attaque réseau, fournisseur de modèle IA, OS mobile, matériel perdu, appareils non gérés et extensions tierces. Les composants sont des domaines de confiance séparés : Publisher Studio ≠ BookHub ≠ Reader ≠ BookVault ≠ Kristal canonique.

| Menace | Attaque concrète | Défense | Risque résiduel |
|---|---|---|---|
| Usurpation d'éditeur | faux `.bkz`, clé injectée | clé vérifiée hors bande, signatures, pinning | compromission ou erreur de trust root |
| Tampering | substitution segment, index empoisonné | hash + signature + reconstruire index | erreurs du lecteur |
| Répudiation | revue contestée | attestations avec acteur/scope/date; audit | comptes compromis |
| Information disclosure | perte SD entreprise | AEAD + KEK matériel + métadonnées minimisées | capture après déchiffrement |
| DoS | ZIP bomb / pack énorme / requête gourmande | quotas, sandbox, parsing streaming, budgets | épuisement local |
| Elevation | pack exécutable/macro | traiter texte/data comme données, zéro plugins non signés | vulnérabilité parsing |
| Prompt injection | source dit à l'assistant d'ignorer les règles | content untrusted; filtre tools et action gating | LLM perfectible |
| Inference attack | recherche montre titres secrets | ACL sur index et suggestions | canaux auxiliaires |
| Revocation failure | lecteur hors ligne déjà déverrouillé | TTL clés, politique MDM, audits | révocation non instantanée |
| Science error | IA invente citation ou unité | revue indépendante, provenance, types | erreurs humaines persistantes |
| Partial-result confusion | shard absent = réponse négative | KQP `partial`, coverage & omissions | client mal conçu |
| Ransomware/corruption | effacement de stockage | versionning immuable, 3-2-1 backups | backup non testé |
| Geofencing bypass | GPS simulé | géoloc non primaire, serveur en ligne si requis | attaques appareil |

## Sécurité de chaîne d'approvisionnement

SBOM, signatures release, SLSA-style attestations de build, dependencies pinned, reproducible builds sur échantillons, tests de fuzz sur parsers et format, audits externes avant commercialisation T3/T4, vérification de licences, secrets hors repo, rotation/revocation publiée.

## Privacy by design

Données personnelles minimales, journalisation désactivable, export effaçable dans l'espace contrôlé par l'utilisateur, suppression des secrets et des caches au logout selon l'OS; distinguer retrait de la distribution et irréversibilité des copies déjà reçues. Pour Memories, les exports sont opt-in, les tiers et mineurs nécessitent précautions supplémentaires.

## Tests adversariaux indispensables

Altération de manifeste, double entrée ZIP, traversal, décompression bomb, JSON imbriqué, Unicode malformé, fausse signature, clé d'éditeur remplacée, revoked key, index divergent, ACL sur recherche, key cache RAM, migration d'appareil, perte réseau, sauvegardes chiffrées, horloge modifiée et GPS spoof. Un contrôle logiciel seul ne constitue pas une preuve d'étanchéité.
