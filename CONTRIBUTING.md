# Contribuer

Les `docs/` sont des propositions; ne pas renommer les champs du standard Kristal dans le code de démonstration comme s'ils étaient canoniques. Chaque changement format exige un identifiant de profil/version et test de migration. Les règles: 1) licence & provenance de tout exemple; 2) pas de secrets ni données personnelles; 3) tests offline de lecture et altération; 4) pas de publication réelle d'un domaine médical/chimique sans revue; 5) ajouter une note de risque pour toute dépendance cryptographique ou verrou d'accès. Les images et binaires ne sont pas inclus.

Pour le prototype : `PYTHONPATH=. python -m pytest -q`. Les changements doivent réussir également sous Linux/macOS/Windows en CI. Les issues portant sur une non-conformité canonique doivent être signalées à la bonne autorité upstream, pas corrigées discrètement dans BoKristal.
