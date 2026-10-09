# Exploitation, SRE, maintenance et gestion de catalogue

## SLO initiaux à calibrer par pilotes

Lecture locale : 100 % offline du contenu déjà importé, hormis fonctionnalités explicitement cloud. Disponibilité BookHub publique : cible 99.9 % mensuelle après architecture HA; le produit offline demeure utile pendant interruption réseau. Défaut d'intégrité ou de signature = refuse ouverture de l'édition corrompue, avertit et garde un état intact si possible. Temps de restauration et perte de données sont fixés dans SLA selon profil, jamais inventés pour toutes variantes.

## Cycle de release

1. Publisher Studio produit manifestes, digest, droits, attestation de revue.
2. Release Manager indépendant vérifie l'identité de l'éditeur et l'état de validation; signature via clés isolées.
3. Distribution immuable avec CDN/drive; aucun écrasement du même identifiant d'édition.
4. Suivi d'adoption agrégé, si consentement; pas de télémétrie sur requêtes scolaires individuelles.
5. Erratum signé, classification de gravité, recommandation de mise à jour; édition critique peut afficher avis si connectée.
6. Rétention et retrait légaux séparés : effacer un lien du CDN ne détruit pas les copies hors ligne déjà légalement reçues.

## Sauvegardes & restauration

- Contenu public reconstructible depuis sources snapshots/licences + builds + signatures hors site.
- Métadonnées éditoriales non reconstructibles (attestations, décisions, contrat client, clés) : sauvegarde encryptée 3-2-1, restauration testée au moins par trimestre.
- Un BookDock stocke uniquement des caches si possible; sinon backups quotidiennes + export local administrateur.
- Éditions privées : restauration nécessitant clé institutionnelle et double contrôle. Plan pour perte de clé; récupération ne doit pas déverrouiller d'autres tenants.

## Observabilité sans espionnage

Mesurer erreurs d'import, corruption, empreintes, build latency, requêtes par statut, p50/p95, index temps, CPU/RAM/Wh, téléchargements, couverture, demande de support. Jamais logger en clair des questions privées ou résultats sur profils T2–T4 sauf nécessité déclarée/consentement. Log multi-tenant à séparer par classification; clés privées jamais dans logs.

## Support et SLA

Support 1er niveau : téléchargement/corruption/compatibilité. Niveau 2 : index, crash et vérification. Niveau 3 : provenance et corrections selon équipe éditoriale; experts domaine pour faits à enjeu. Les retours d'anomalies alimentent des errata, pas des corrections invisibles de `records.jsonl` après publication.

## Gouvernance des éditeurs tiers

Publisher policy, KYC vendeur si monétisation, licence des contenus vérifiée, espace de notification de takedown/contre-notification, mécanisme de retrait catalogue et conservation légale proportionnée, certification éditoriale publiée avec portée, droits d'audit et processus de litige.
