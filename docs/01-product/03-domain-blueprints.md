# Éditions thématiques spécialisées — cahiers des charges

## Mathématiques, sciences formelles

MathBook: concepts, définitions, lemmes, théorèmes, preuves versionnées et dépendances, symboles et notations, AST/LaTeX/MathML et licence. Le moteur doit distinguer formule symbolique, convention, conjecture, démonstration et résultat calculé. Attestations de vérification formelle si outils adaptés; ne pas forcer tous les théorèmes en triplets sans structure native.

## Botanique / biodiversité

PlantBook: taxons et synonymes, autorités taxonomiques, régions, habitats, propriétés, traits, photos sous licences, propriétés saisonnières et connaissances traditionnelles avec attribution. Les noms populaires varient selon contexte, lieu et langue; alignement avec taxonomie de version identifiée. Risque: plantes toxiques; avertissements et examen spécialisé.

## Chimie moléculaire

MoleculeBook: identités InChI/InChIKey, SMILES, formules, isotopes, stéréochimie, état, charge, réactions balancées, conditions, unités, méthodes expérimentales, sources, limites et classes de risques. Un InChIKey est utile comme index mais ne résout pas toutes les collisions/conventions/tautomères. Conformité aux licences de bases et aux politiques de biosécurité; pas de génération automatisée de procédures dangereuses.

## Biologie et maladies

HealthResearchBook: distinctions gène/protéine/maladie/syndrome/molécule/intervention, force de preuve, type d'étude, population, date, certitude, contre-indications, mises à jour rapides et recommandations provenant de leur organisme source. **Produit de recherche documentaire**, pas moteur de diagnostic ni dispositif médical autorisé. Tout parcours clinique nécessite périmètre réglementaire et clinique séparé.

## Éducation générale

SchoolBook: cycles, niveau de lecture, objectifs pédagogiques alignés au programme local, vocabulaire, illustrations sous droits, objectifs de cours, activités auto-corrigées distinctes du corpus de faits, corrections éditoriales et tableau d'enseignant optionnel. Aucune télémétrie des enfants par défaut.

## Création

StoryBook: lore, personnages, chronologies, lieux fictifs, règles de monde, arcs, bibliographie d'inspiration, licences et droits d'images. Une assertion fictionnelle doit être identifiée comme fiction; la revue vérifie cohérence interne plutôt que vérité empirique.

## Conversations & mémoire

MemoryBook: l'utilisateur sélectionne passages et contexte, demande d'effacement, rôle des participants, consentement, résumé, points d'action et provenance vers segments locaux, sans publier automatiquement un tiers. Séparer « ce que l'utilisateur voulait » des faits validés sur le monde. Chiffrement et suppression demandés par l'utilisateur, avec politique claire de sauvegardes.

## Entreprise

CompanyBook: organigramme, processus, propriétaire, date effective, SLA, décisions, documents en vigueur, versions, exceptions et droits d'accès. Les données sources restent dans les systèmes d'autorité; BoKristal édite un snapshot consultable et des références contrôlées. Les changements opérationnels passent par Orgo/autorités métiers et pas par la lecture d'un livre.

## Composition

Un utilisateur peut assembler PlantBook + MoleculeBook + HealthResearchBook pour explorer un lien documentaire, mais l'alignement d'identités et les qualifications sont visibles et un pont inférentiel doit être étiqueté comme hypothèse et non comme conclusion médicale. En mode offline, le Reader doit afficher les books absents et versions épinglées.
