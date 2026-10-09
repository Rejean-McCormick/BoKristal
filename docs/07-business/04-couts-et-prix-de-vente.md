# BoKristal — coûts, prix de vente et économie unitaire

**Date : 9 octobre 2026 · Devise : dollars canadiens (CAD) · Prix hors taxes**  
**Statut : hypothèses de tarification pour pilotes, non devis fournisseurs, non ventes vérifiées.**

## 1. Décision commerciale

La **connaissance éditée, qualifiée et maintenue** constitue le produit principal. Les applications de lecture doivent fonctionner sans matériel dédié, et les supports physiques sont facultatifs. La rentabilité dépend surtout des coûts de revue de contenu, des droits et de l'acquisition de clients, plutôt que du coût de stockage d'un fichier.

Les prix proposés sont des points de départ pour tests de demande et offres pilotes, pas des prix de marché établis. Ils supposent des catalogues dont les sources et redistributions sont autorisées, avec les réserves/nuances de certitude correctement conservées. Les contenus des démonstrations du repo ne sont pas validés commercialement.

## 2. Catalogue numérique — prix et coûts

| SKU / formule | Coût variable indicatif par vente ou période | Prix recommandé de départ | Facturation |
|---|---:|---:|---|
| BoKristal Open | 0,20–3 $ / téléchargement utile distribué (très dépendant de la taille/canal) | **0 $** | Gratuit, mécénat et support facultatif |
| School — petit livre thématique | 2–8 $ / vente, hors édition et acquisition | **39 $** | Achat unique, mises à jour limitées annoncées |
| School — licence établissement | 200–1 500 $ / site/an de service incrémental, variable selon le support | **1 490 $/site/an** | Catalogue, assistance et mises à jour |
| Scholar — spécialité | 6–25 $ / vente, hors édition, droits et acquisition | **149 $** | Achat unique; mises à jour majeures distinctes |
| Scholar — encyclopédie de spécialité | 15–60 $ / vente, hors édition, droits et acquisition | **299–799 $** | Édition scientifique versionnée |
| Creative | 1–10 $ / vente, hors droits créateur | **19–99 $** | Achat unique, partage de revenus selon contrat |
| Memories | 1–20 $ / premier import assisté (ordre de grandeur) | **49 $** | Logiciel local / import personnel; sauvegarde et sync optionnelles |
| Team | 30–150 $ / organisation/mois hors support personnalisé | **299 $/mois** + **2 000–12 000 $** d'implantation | Espace documentaire privé |
| Enterprise | livraison et support selon contrat (estimation ci-dessous) | **15 000–100 000 $/an** + implantation | Abonnement, SLA, administration, intégrations |
| Regulated / Mesh | devis basé sur complexité, licences et opérations | **Sur devis** | Logiciel, service, capacité, audit |

*Ces « coûts variables » ne sont pas tous strictement comptables : ils représentent une enveloppe d'exploitation par unité et varient selon le canal, la taille, la fréquence des mises à jour, l'assistance et les licences de tiers. Les frais de plateforme, CAC, taxes, royalties et amortissements éditoriaux sont à mesurer séparément.*

### Politique de mise à jour recommandée

- Open : corrections critiques et éditions communautaires gratuites, financement facultatif.
- School : achat unitaire avec corrections correctives incluses pendant un terme déclaré; licence site pour mises à jour de curriculum/support.
- Scholar : correctifs d'erreurs gratuits pour l'édition vendue; nouvelle édition payante ou abonnement de veille **19–99 $/an** selon domaine et fréquence.
- Team/Enterprise : tarifs récurrents pour l'hébergement optionnel, la gouvernance, les mises à jour, le support et l'intégration, pas pour revendre indéfiniment les mêmes données publiques.
- Enterprise : prix par organisation/corpus/SLA (pas uniquement par personne) ; exporter et récupérer les contenus restent régis par contrat et politique d'accès.

## 3. Boîtiers et supports — coût de revient complet ciblé

La fourchette inclut matériel, provision d'assemblage/test, emballage, logistique simple, SAV/retours, **mais exclut R&D, outillage, frais de distribution/marketing, droits de contenu et taxes de vente**. Les coûts constatés peuvent différer fortement des prix publics à l'unité.

| Produit et configuration | Coût de revient indicatif | Prix public indicatif | Prix de validation / mise en garde |
|---|---:|---:|---|
| BookStick 128–256 Go, USB-A/C | **35–75 $** | **119 $** | Prix dépend des volumes et du débit/fiabilité du média |
| BookPocket SSD 1 To | **280–430 $** | **499–699 $** | Les SSD externes sont actuellement chers au détail; aucun avantage intrinsèque par rapport au téléchargement |
| BookDock Lite, ARM / CM5 4–8 Go, SSD | **420–700 $** | **1 099 $** | Coût cible ≤ 630 $ à ce prix; sinon réduire BOM ou augmenter prix |
| BookDock Pro, x86 16 Go / 512 Go–1 To | **520–950 $** | **1 299 $** | Coût cible ≤ 750 $ à ce prix |
| BookVault S, serveur d'entreprise et redondance | **2 700–3 800 $** | **5 990–8 990 $** | Hors intégration, licences et support annuel |
| BookVault L, capacité + protection avancées | **6 500–10 000 $** | **14 990–24 990 $** | Devis sur besoins de sécurité, SLA, garanties |
| RVV BookNode, BPI-F3 8–16 Go + SSD | **350–650 $** | **799–1 199 $** | Expérimental; éviter fabrication grand public avant benchmarks |

Ne pas vendre un niveau de protection par « hardware ID », GPS ou empreinte biométrique comme garantie absolue d'anti-copie. Le chiffrement, la sécurité de démarrage, les identités de machine et la révocation nécessitent leur propre qualification.

### Références observées au Canada, à la date d'étude

- Clés Kingston 128 Go, environ 21,99 $ CAD; 256 Go, environ 39,99 $ CAD (Canada Computers) : <https://www.canadacomputers.com/en/870/flash-drives?q=Capacity-32GB-128GB-512GB-256GB>
- Compute Module 5 8 Go, autour de 235,45 CAD (PiShop) et 269,80 CAD pour une variante eMMC chez Newark : <https://www.pishop.ca/raspberry-pi-foundation/?page=2&sort=pricedesc> et <https://canada.newark.com/raspberry-pi/cm5008016/system-on-mod-rpi-compute-mod/dp/20AM3761>
- Mini-PC N100 16 Go / 512 Go affiché à 409,99 CAD (Walmart Canada, offre de place de marché) : <https://www.walmart.ca/en/ip/YCTipc-Mini-PC-N100-16GB-RAM-512GB-SSD-Windows-11-Pro/7187DZAPY4KH>
- SSD externe 1 To : plusieurs offres observées à 255–390 $ CAD, selon marque et performance (Canada Computers) : <https://www.canadacomputers.com/en/search?s=1+tb+ssd+external>

Ces références au détail ne sont **ni des prix de gros ni des devis de fabrication**. Achats en petites séries, fluctuations de prix et disponibilité exigent des mises à jour de la BOM avant fixation de tarifs publics.

## 4. Combien coûte la production d'un BoKristal de qualité ?

**Le coût caché n'est pas l'IA ni le SSD : c'est la vérification humaine, les droits, les corrections et la maintenance des assertions.** Estimations préliminaires par **édition**, pas par copie :

| Typologie | Budget initial hypothétique d'édition, validation et packaging | Conditions qui changent l'ordre de grandeur |
|---|---:|---|
| School ciblé (domaine et niveau étroits) | **15 000–60 000 $** | Expertise pédagogique, licences d'illustrations, adaptation curriculum, révisions |
| Scholar spécialisé (corpus délimité) | **40 000–250 000 $** | Nombre d'assertions, intégrité des références, expertise disciplinaire, exigences de fraîcheur |
| Très grande encyclopédie sémantique scientifique | **250 000–3 000 000 $+** | Millions d'assertions, validation par échantillon ou intégrale, ontologies, publications, maintien à jour |
| Team à partir des sources internes | **2 000–30 000 $** d'import, nettoyage et validation initiale | Nombre de connecteurs, confidentialité, procédures, droits et responsable métier |
| Enterprise / sectoriel sensible | **15 000–150 000 $+** en implantation/projet | Gouvernance, SSO/KMS, revue juridique, audit, tests d'intrusion et intégrations |

Les budgets précédents sont des hypothèses de planification et **ne découlent pas de devis réels**; les gros corpus soumis à vérification assertion par assertion peuvent dépasser largement la fourchette. Générer un million d'assertions n'équivaut pas à en valider un million. Définir en priorité une unité de production mesurable : coût par assertion _acceptée, sourcée et contrôlée_, ventilation par classe de risque, coût de correction et taux de dérive.

### Coût logiciel commun (distinct du contenu)

Un lecteur local fiable et un studio éditorial simple peuvent être obtenus via une petite équipe, mais un écosystème industrialisé multiplateforme, sécurisé, administrable et certifiable représente un investissement important. **Enveloppe d'exploration uniquement : 120 000–400 000 $** pour un MVP concentré sur desktop + pipeline + un ou deux catalogues; **500 000–2 000 000 $+** pour une plateforme sécurisée mobile/entreprise avec opérations et maintenance initiales. À chiffrer par équipe, lots et contrats réels; le prototype du dépôt n'est pas une preuve de coût industriel.

## 5. Modèles de rentabilité chiffrés

### Exemple A : School à 39 $

- Coût initial de validation d'un livre : **30 000 $**.
- Prix encaissé par vente : **39 $** hors taxes.
- Coûts variables, distribution, frais et acquisition : **5 + 4 + 10 = 19 $** par vente (hypothèse).
- Contribution avant coûts fixes communs : **20 $ / vente**.
- Seuil pour récupérer les 30 000 $ initiaux : **1 500 ventes**.

**Important :** cela ne couvre pas les frais généraux, la R&D de la plateforme ni l'actualisation du livre. Une licence établissement peut être meilleure qu'une vente individuelle lorsque le support centralisé apporte une vraie valeur.

### Exemple B : Scholar à 149 $

- Édition et revue initiales : **60 000 $**.
- Coûts variables par vente : **18 $**.
- Distribution, paiements et support additionnels : **15 $**.
- Acquisition client attribuée : **15 $**.
- Contribution : **149 - 18 - 15 - 15 = 101 $ / vente**.
- Seuil d'amortissement initial : `ceil(60000 / 101)` = **595 ventes**.

Si les coûts de droits, de revue ou de marketing augmentent, ce seuil se dégrade. Si une bibliothèque vendue une seule fois doit être rééditée chaque trimestre, le prix de 149 $ ne suffira pas nécessairement.

### Exemple C : BookDock Lite à 1 099 $

- Coût de revient cible par unité **630 $**.
- Marge brute sur appareil avant marketing et frais généraux : `1 - 630/1099` = **42,7 %**.
- Contribution en valeur : **469 $** avant acquisition, certification, plateforme et frais fixes.

À **700 $** de COGS, la marge chute à **36,3 %**. Vendre le boîtier n'est donc pas le moteur économique principal; préférer livres/licences/support renouvelables.

### Exemple D : Team à 299 $/mois

- Coût mensuel direct supposé **75 $** (support standard, mises à jour, stockage local ou infrastructure limitée).
- Marge brute provisoire : **74,9 %**, soit **224 $**/mois avant coûts commerciaux et frais fixes.
- Projet initial facturé séparément : par exemple **6 000 $** d'implantation, à couvrir par un budget de services mesuré.

Ne pas confondre cette marge de support standard avec celle d'un service impliquant une revue humaine continue ou une exploitation réglementée.

## 6. Prix et canaux commerciaux à tester

- **Particuliers :** formats numériques à 39–149 $; essai gratuit de consultation, pas de dépendance matérielle.
- **Écoles :** pilote 1 490 $/an/site avec un catalogue adapté; les clés et boîtiers sont des options payées séparément.
- **Laboratoires :** éditions spécialisées à 149–799 $, accords institutionnels si plusieurs utilisateurs et besoins API.
- **PME :** 299 $/mois + implantation ; éviter les promesses de valeur sans démonstration sur leurs procédures.
- **Grandes entreprises :** contrats annuels, confidentialité, support SLA, services et boîtiers séparés.
- **Partenaires créateurs :** commission contractuelle et transparence des royalties; ne pas supposer gratuitement les droits d'un ouvrage source.

**Taxes :** afficher `taxes en sus` pour les prix publics canadiens lorsque pertinent; la TPS/TVH/TVQ dépend de la juridiction. <https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate.html>

## 7. Décision de lancement (priorité)

1. Faire 1 livre scolaire de périmètre réduit et 1 livre scientifique spécialisé, avec suivi des heures humaines / assertions acceptées.
2. Commercialiser d'abord **les fichiers téléchargés**, sans acheter de stock de boîtiers.
3. Chercher 3–5 pilotes payants école/PME avant industrialisation matérielle; mesurer prix acceptable et support.
4. Proposer ensuite BookStick et BookDock par précommande/assemblage à la demande.
5. Ne lancer BookVault et RVV BookNode qu'après vérification des contrats de sécurité, de la nécessité terrain et du coût réel.

**Conclusion :** un bon tarif indicatif de départ est **39 $** pour School, **149 $** pour Scholar, **299 $/mois** pour Team et **1 099 $** pour le premier BookDock. Mais la vraie métrique de viabilité est la marge **après création et entretien de la connaissance** sur le nombre réaliste de clients payants.
