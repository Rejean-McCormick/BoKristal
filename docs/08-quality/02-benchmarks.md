# Plan benchmark reproductible matériel + logiciel

## Corpus

B0 : 1 000 assertions éducatives revues, français. B1 : 1 M assertions artificielles avec distribution comparable à Wikipedia/Wikidata sélectionnée et droits compatibles. B2 : 10–100 M assertions synthétiques, propriétés Zipf, fanout variable et conflits. B3 : grandes relations scientifiques avec entiers locaux, valeurs numériques, coordonnées et preuves. B4 : graphes inter-books avec partitions peu/moyennement/fortement connectées. Déclarer si synthétique; ne pas utiliser une mesure B2 pour promettre une performance biologique réelle.

## Hardware comparaison

- x86-64 desktop 16 Go (référence coût ~500 $ selon disponibilité);
- ARM CM5 ou SBC équivalent 8 Go;
- BPI-F3 K1 8/16 Go, compilation scalaire vs RVV 1.0 lorsque noyaux prêts;
- smartphone 6 Go, réseau désactivé, mesures de batterie et thermal;
- triple-nœud (deux cartes + coordinateur) vs un gros nœud x86.

## Répétitions et statistiques

Warmup 3 fois, 30 runs chaque cas, rapport p50/p95, variance et confidence interval; redémarrage process pour cold; tailles et RAM max; wattmètre externe et CPU package power si fiable; inclure OS, version du noyau, flags compilation, build, CPU governor, ambient temp et disposition de SSD. Mesurer compression réelle, corruption et reconstruction.

## Test de correction

Égalité de l'ensemble des résultats et de leur source/édition, non seulement vitesse; flags `partial`, raisons d'omissions, ordre et continuation, conflits. Benchmark coût total doit ajouter boîtiers, PSU, switches, administration et électricité à l'achat de cartes.

## Critères de progression indicatifs

RVV doit apporter au moins un avantage mesurable de coût/Wh à correction égale sur deux workloads visés **sans dégrader** l'exploitation. Sinon ne pas le choisir en production. Les seuils finaux relèvent des besoins client, pas d'un nombre arbitraire de millions de requêtes.
