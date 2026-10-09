# Desktop Reader (Windows, macOS, Linux) — cible

**Non implémenté.** Architecture proposée : Tauri 2.x ou frontend natif léger avec core Rust chargé d'importer un `.bok`, de vérifier la signature et la chaîne de confiance, de construire un index local et d'effectuer des requêtes typées. Aucune sortie réseau obligatoire. Attributs UX : écran librairie, info trust/coverage, explorateur de sources, conflits, état des segments, version pin, favoris dans couche séparée; export citations lisible en Markdown/JSON. Tester lecteur d'écran, sécurité WebView, CSP, signature installateur, Windows SmartScreen, notarisation macOS et Linux AppImage/Flatpak avec politique de mises à jour.

Le lecteur HTML local actuel est disponible par `bok serve`, sans application desktop séparée. Le passage à Rust doit conserver tests de corpus, signatures et import safe.
