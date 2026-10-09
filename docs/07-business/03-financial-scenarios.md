# Finance, trois scénarios et seuils économiques — hypothèses

Aucun chiffre ci-dessous n'est une donnée commerciale vérifiée. Les objectifs servent à établir les tests de sensibilité et un pré-budget, pas à présenter une valorisation ou des prévisions.

## Variables à suivre

- `N_b` : nombre de clients acheteurs; `P_b` : prix net annuel; `C_lic` : droits contenus/an; `C_r` : revue/maintenance par édition; `C_cl` : infrastructure/Wh; `C_s` : support; `CAC` : acquisition; `Ret` : taux rétention; `GM` : marge brute.
- `MRR = sum(abonnements nets mensuels)`, hors ventes one-off.
- `GM = 1 - COGS/revenu_net`; sur hardware tenir compte retours, garantie, logistique, certification.
- Point mort par édition `N_min = coûts fixes édition / (prix net par client - coûts variables par client)` si dénominateur positif.

## Exemples illustratifs de calcul (CAD)

**Pack spécialisé annuel :** coût d'édition/revue 18 000 $, prix net 75 $, distribution/support par client 12 $ → contribution marginale 63 $ → point mort ~286 acheteurs; sans inclure CAC ni overhead. Si acquisition 30 $/acheteur, la contribution devient 33 $ et le seuil monte à ~546.

**Projet entreprise :** implantation 18 000 $, service annuel 24 000 $, coût delivery première année 21 000 $ + support 6 000 $ → contribution opérationnelle indicative 15 000 $ avant coûts communs. Un seul gros client peut être moins rentable qu'une bibliothèque publique bien éditée si intégration/personnalisation excessive.

**BookDock Lite :** BOM 300 $, assemblage/QA 60 $, logistique/garantie provision 60 $ = COGS indicatif 420 $. À prix 549 $, marge brute indicative ~23,5 %, avant support, marketing, certification et taxes pertinentes; insuffisant si tickets/support fréquents. Ne pas baser le modèle économique sur la marge du boîtier.

## Table scénarios pour les 18 premiers mois

| Cas | Hypothèse client | Incertitude principale | Dépense irréversible à retarder |
|---|---|---|---|
| Conservateur | 2 écoles en pilote, 1 PME | faibles budgets et longue validation | outillage de boîtier custom |
| Référence exploratoire | 10 sites écoles, 3 PME, 1 bibliothèque science | coût revue contenu et churn | catalogue massif |
| Ambitieux | partenaires de contenu + distributeurs institutionnels | licences / chaîne de distribution | marketplace multi-vendeur |

**Ne pas additionner ces scénarios comme des revenus prévus.** Prioriser pilotes payés et coûts effectivement constatés.

## KPI investisseur et opérateur

Marge par édition, taux d'erreurs corrigées par 1 000 assertions, réutilisation d'une assertion dans N produits, coût marginal de distribution, churn, coût Wh par consultation utile, nombre de citations correctes et résultats complets, nombre de clients sans internet, taux incident sécurité et coût support/appliance.
