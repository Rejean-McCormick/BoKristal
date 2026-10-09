# Stockage, versionnement, mise à jour et durabilité

## Couches et volume

1. **Canon Kristal** : état logique/version épinglée, externe au projet BoKristal et vérifié par l'adaptateur qualifié.
2. **Échange BoKristal** : segments immuables, textes inspectables, manifeste, liens de provenance, attestation et licence.
3. **Indexes locaux** : SQLite FTS5, filtres de colonnes, dictionnaires, index de graphe, vecteurs facultatifs. Reconstructibles, jamais source d'autorité.
4. **Overlays utilisateur** : notes, sélections, favoris, historique local; ne modifient pas le canon.
5. **Caches** : transitoires, quotés, reconstruits à partir de segments vérifiés.

## Organisation cible

```text
store/
  packages/<book-id>/<edition>/exchange/...
  immutable-blobs/sha256/<prefix>/<hash>
  signed-releases/<book-id>/<edition>.json
  activated/<library-id>.json
  indexes/<runtime-profile>/<book-id>/<edition>/...
  user-overlays/<profile-id>/... (autre trust domain)
```

Jamais remplacer des segments en place : nouvelle édition via manifeste immuable et activation atomique. L'index reconstruit en fond et publie son lien exact au `state_commitment` validé, pas seulement au nom du livre.

## Updates delta (cible)

- Des segments adressés par contenu permettent la réutilisation de blobs identiques.
- Téléchargement par listes de segments signés; hashes calculés sur octets exacts.
- Préserver l'ancienne édition jusqu'au succès de la migration; gérer l'espace temporaire maximal.
- Les liens externes ne sont pas automatiquement « suivis » : la composition doit épingler explicitement les éditions.
- Rollback = réactiver un ancien snapshot; ne pas réécrire l'historique.
- Corrections urgentes : avertissement/notice de sécurité indexé dans le catalogue et visible côté lecteur si connecté, avec politique pour hors ligne.

## Supports

SSD interne pour accès aléatoires et bases d'index; SD/USB comme surface de distribution ou lecture séquentielle. Pour de grandes bibliothèques, adapter les index au SSD, considérer NVMe plutôt que stockage de carte; utiliser snapshots et sauvegardes 3-2-1 pour contenu non reconstructible. Ne pas stocker clé privée éditeur sur clé de distribution.

## Compression & stabilité

Le choix zstd/deflate/LZ4 ou colonne n'affecte pas l'identité logique; les digests des blobs physiques changent. Les algorithmes physiques sont négociés par profils versionnés, avec fallback de consultation textuelle inspectable quand autorisé. Les fichiers très volumineux se décodent en streaming, jamais en RAM en entier sur smartphone.
