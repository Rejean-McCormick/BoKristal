# PC, Android, iOS — lecture hors ligne et ressources

## Budget de ressources, hypothèses à vérifier

| Cible | RAM physique utilisateur | Pack local recommandé au lancement | Cache d'index indicatif | Mode |
|---|---:|---:|---:|---|
| Mobile modeste | 4 Go | 10 Mo–1 Go | 10–30 % de la taille texte | lecture + recherche simple |
| Mobile courant | 6–12 Go | 100 Mo–5 Go selon espace | segmentaire | recherche multi-livres |
| PC 500 $ | 16 Go | 1–100 Go selon SSD | index persistants | composition et FTS |
| BookDock | 8–16 Go | SSD 256 Go–2 To | contrôle de quotas | serveur réseau classe |
| Entreprise | 32–128 Go+ | selon corpus et SLA | shardé/replicated | clients multiples |

Ces chiffres sont des **enveloppes de conception**, pas des performances garanties. Taille sur disque, latence cold-start et taux de compression varient par domaine.

## Mobile

1. Import via le sélecteur de fichiers du système; aucun accès global au disque requis.
2. Vérification de l'intégrité, signature et compatibilité **avant** activation.
3. Atomicité : écrire nouveau pack dans un espace temporaire, fsync lorsque possible, activer via pointeur atomique; conserver version précédente.
4. Cache local exclusivement dérivé; quota configurable; purge par LRU hors packs épinglés.
5. Chunking pour télécharger une seule discipline ou période, avec liste de segments et Merkle proofs si approuvées.
6. Interfaces vocales et IA strictement opt-in; pas de génération au premier plan si la batterie est faible.
7. Restrictions : iOS sandbox, Android SAF, espaces réservés, chiffrement système, tâches de fond limitées; aucun montage brut d'une carte comme système de fichiers privé sur tous les téléphones.
8. Synchronisation personnelle chiffrée et sélective; mode « jamais de réseau » réellement vérifiable en tests.

## Desktop

Bundle Reader en application native; SQLite FTS pour texte, index de prédicats/sujets et graphes pour domaines spécialisés, aperçus et provenance. Recherche locale instantanée sur ensembles raisonnables. Pour les très grandes bibliothèques, passer à un BookDock plutôt que tout télécharger.

## Environnement mixte

Livre public copié sur clé: fonctionne tel quel. Livre d'entreprise: téléchargement et clé d'accès suivent une politique contrôlée; un lecteur ne peut pas rendre l'accès garanti hors ligne pendant une révocation immédiate. Les exigences de révocation sont incompatibles avec une durée hors ligne infinie sur un appareil non géré.

## Énergie

Mesurer le coût du téléchargement, de la construction d'index, de la mise à jour, de la lecture et, surtout, des appels IA évités; décompter les coûts de compilation et de validation, amortis sur le nombre d'utilisations. Ne pas affirmer « écologique » sans comparaison fonctionnelle et hypothèses publiées.
