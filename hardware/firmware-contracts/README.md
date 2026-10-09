# Contrats firmware BookDock/Koali (proposés)

Pour un BookDock, événements matériels `storage.inserted`, `storage.read_only`, `storage.safe_to_remove`, `storage.error`, `storage.capacity_low`, `power.thermal_throttle`, `secure_element.available`, `secure_boot.valid` seulement si matériel supporte une preuve réelle. Aucun état logiciel seul ne peut prétendre que le module secure boot est en place.

Pour Koali Gen1, **réutiliser** les événements `card.inserted`, `card.identified`, `card.mounting`, `card.mounted`, `card.busy`, `card.safe_to_remove`, `card.removed`, `card.error` de `16_SOFTWARE_HARDWARE_CONTRACTS.md`. Les slots physiques restent TBD; BoKristal n'impose pas de boîtier animal ni de nombre de lecteurs cartes. Importer un nouveau livre en sandbox, scanner/verifier puis activer; retarder `safe_to_remove` tant que les écritures/syncs ne sont pas terminées.
