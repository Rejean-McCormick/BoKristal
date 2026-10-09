# Hardware — architecture de référence, variantes et interfaces

**Doctrine : BoKristal n'exige aucun achat de matériel.** Les supports physiques servent la portabilité, la disponibilité hors ligne ou la confidentialité, et non une accélération magique du CPU d'un appareil. Ne pas lancer une nouvelle carte mère propriétaire au départ : référencer des modules déjà supportés, qualifier logiciel et accessoires; concevoir le PCB personnalisé seulement après un volume pilote prouvé.

## Topologies proposées

| Profil | Calcul | RAM | Stockage | Connectivité | Sécurité | Usage |
|---|---|---|---|---|---|---|
| **D0 Digital** | CPU du PC/smartphone | existante | flash existant | sans réseau requis | OS local + signature | lecture légère |
| **D1 BookStick** | aucun | aucune | clé USB-C 64–512 Go ou SSD USB | USB-C; USB-A adaptateur | option signature/AEAD | livre physiquement transporté |
| **D2 BookDock Lite** | Raspberry Pi CM5 4/8 Go + carrier ou SBC ARM équivalent | 4–8 Go | NVMe 256 Go–1 To | GbE, Wi-Fi facultatif, USB-C | boot vérifié selon carte; gestion admin | école / bibliothèque familiale |
| **D3 BookDock Pro** | mini PC x86-64 N100/N150-class ou Ryzen basse conso | 16–32 Go | NVMe 1–4 To; sauvegarde externe | 2.5GbE si modèle, Wi-Fi facultatif | TPM 2.0 si certifié, full-disk encryption | PME/atelier |
| **D4 BookVault Enterprise** | serveur x86-64 gérable ou ARM serveur | 32–128 Go, ECC souhaitable | RAID/mirror + backup indépendant | 2x LAN, VPN mTLS | Secure Boot/TPM/KMS/HSM, PSU/UPS | bureaux/entrepôts |
| **D5 RVV BookNode** | Banana Pi BPI-F3, SpacemiT K1 | 8–16 Go LPDDR4 | NVMe via PCIe 2.1 | 2x Gigabit Ethernet | vérification secure boot à qualifier | index/shards expérimentaux |
| **D6 Mesh Node** | x86 mini server / ARM / RVV selon benchmark | 16–128 Go | NVMe/SSD à faible latence | 1/2.5/10GbE selon joints | mTLS + attestation nœud | Kristall distribué |

**Sources matérielles :** CM5 officiel (2/4/8/16 Go, eMMC optionnelle) https://www.raspberrypi.com/documentation/computers/compute-module.html ; Banana Pi BPI-F3 (K1 huit cœurs, 2/4/8/16 Go, deux GbE, M.2 via PCIe) https://wiki.banana-pi.org/Banana_Pi_BPI-F3 . La disponibilité de drivers, accélération RVV, TPM, secure boot ou NVMe en conditions de production **doit être qualifiée par SKU exact**.

## D2 BookDock Lite — modules et conception

- Carrier CM5 certifié et accessible, dissipateur passif ou ventilateur remplaçable, SSD M.2 avec alimentation dimensionnée.
- USB-C entrée alimentation séparée des ports de données; protection ESD, filtrage, connecteurs identifiés; bouton arrêt et voyant `data-safe` avant retrait de carte.
- Boîtier sans microphone/caméra par défaut dans les variantes scolaires neutres; privacy physique si capteurs facultatifs.
- Linux minimal rootfs read-only autant que possible; partition data chiffrable; journalisation et index sur SSD.
- Démarrage contrôlé : si hardware n'offre pas une vraie chaîne de boot vérifiable/secure element, ne pas annoncer `hardware-locked`.
- Objectif acoustique bas et ventilation nettoyable, temperature soak tests obligatoires.

## D3 BookDock Pro

CPU x86-64 4+ cœurs et 16–32 Go RAM pour requêtes de groupe, SSD NVMe 1 To+, 2.5GbE si besoin; virtualisation et containers optionnels, mais le cœur du lecteur ne doit pas embarquer Solr/Elasticsearch ou une pile IA résidente par défaut. Favoriser sauvegarde/restauration et remplacement à chaud logiciel plutôt que surdimensionner le CPU.

## D4 Enterprise

Matériel standard du marché, inventory et chaîne d'approvisionnement suivis, firmware signé, TPM 2.0 lorsque disponible, KMS/HSM pour contrôle de clés, chiffrement des disques et des métadonnées privées. Une architecture « device-bound » dépend des politiques du fournisseur de TPM et des attestations d'OS; aucun ID de série n'est un secret.

## D5 RISC-V RVV — vraie place dans l'écosystème

Le K1 BPI-F3 propose RVV 1.0, mais un vieux logiciel x86 optimisé AVX ne gagne pas automatiquement RVV. Évaluer recherche par colonne, intersection d'ensembles et calculs de similarité en C/Rust RVV uniquement après baseline scalaire et tests de justesse. Le réseau Gigabit peut dominer les requêtes traversant le graphe. D5 est un **nœud d'évaluation** et pas un SKU de masse prioritaire; qualifier Linux, pilotes, mises à jour de sécurité et chaîne de compilation RISC-V.

## Intégration Koali/kOA matérielle

L'archive Koali Gen1 définit des cartes SD/Kristal comme média physique de connaissance, avec composition multi-cartes. La spécification des événements `card.inserted`, `card.mounted`, `card.safe_to_remove`, `card.error` s'applique à toute intégration dans Koali; le compte exact de slots reste TBD dans son canon. Le BookDock autonome n'impose **ni forme Koali, ni caméra ni oreilles**, et ne doit pas modifier ce canon matériel par inadvertance.
