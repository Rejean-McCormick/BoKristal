# BOM, industrialisation, tests physiques et coût total

## Hypothèses de BOM en CAD — enveloppes exploratoires, **PAS des devis**

| Variante | Modules | Total pièces hypothétique, avant main d'œuvre, taxes, shipping | Lancement |
|---|---|---:|---|
| BookStick | clé/SSD + étui, packaging, QR papier | 20–120 $ | distribution, aucune électronique propriétaire |
| BookDock Lite | SBC/CM5+carrier, 4–8 Go, SSD, PSU, boîtier, refroidissement, câble | 180–450 $ | assemblage local bas volume |
| BookDock Pro | mini PC 16–32 Go, SSD, UPS optionnelle, packaging | 350–900 $ | rebrand sans changer carte mère |
| BookVault | serveur professionnel, stockage redondant, UPS, TPM/KMS selon solution | 1 400–7 000 $+ | intégrateur |
| RVV BookNode | BPI-F3 8–16 Go, SSD, alimentation, dissipateur, boîte | 180–420 $ | laboratoire |

Ces fourchettes sont de **simples budgets internes** sans quote fournisseur. Vérifier disponibilité, certificats, marges et droits avant engagement; une carte vendue à 100 USD n'est pas un serveur prêt à déployer à 100 CAD.

## Objectif coût réel par appareil

`COGS = PCB/Compute + SSD + boîtier + alimentation + câbles + assemblage + test + retours + emballage + taxes d'importation applicables + support provisionné`. Ajouter R&D, certification, approvisionnement, logistique, conformité, stocks, garantie et coût de distribution logiciel. Calculer cash conversion cycle et frais de contenus séparément.

## Design for manufacturing / repair

- Étui vissé, accès SSD et batterie CMOS sans colle permanente; alimentation avec marge, conformités locales CSA/UL/CE selon marchés;
- Ventilation simple, filtre remplaçable, essais charges CPU/SSD en température ambiante élevée;
- LEDs non ambiguës : alimentation, lecture stockage, erreur, clé/accès éventuel; aucun faux voyant sécurité;
- Chaîne de provisioning de clé par appareil quand nécessaire, opérateur séparé, inventaire série et certificats;
- Paramètres d'usine reproductibles, secure boot attesté si annoncé; mises à jour A/B, reprise coupure électrique;
- Lecture en mode kiosque sans profil utilisateur facultative en école; verrou de service physique pas substitut au chiffrement.

## Critères hardware avant commercialisation

1. 72 h d'endurance lecture/index/requêtes sans corruption; coupure secteur répétée pendant import.
2. Démarrage, arrêt et récupération de version signée; test de restauration SSD de sauvegarde.
3. Température boîtier, vitesse ventilateur, poussière et bruit conformes aux exigences UX locales.
4. ESD/EMC/pré-conformité et certification du SKU final; sécurité électrique de PSU/câbles.
5. Clés privées non provisionnées dans le dépôt/firmware public; validation de perte/vol.
6. USB/SD : interruption au milieu d'un transfert, suppression à chaud, carte en lecture seule matérielle si supportée.
7. Tests réseau LAN sans internet, IPv4/IPv6, simultanéité et mode captive portal si retenu.
8. Documentation de réparabilité : remplacement SSD et alimentation, re-provisioning des clés.

## Mesures cibles non garanties

Définir P50/P95 latence d'ouverture et requêtes, watt idle/charge, débit de téléchargement, fan noise et durée de vie SSD, à mesurer par variante. Ne jamais promettre une autonomie de batterie sans mesure; BookDock Lite proposé est secteur sauf option batterie certifiée.
