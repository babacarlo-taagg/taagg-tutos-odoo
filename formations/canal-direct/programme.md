# Bloc 7 — Canal direct : POS, E-commerce & Site Web (cours 236)

Parcours « Consultant fonctionnel Odoo » (programme 2), aussi présent dans le programme 9.
Refonte du cours **en ligne** : les nouvelles fiches sont créées en brouillon à côté des anciennes.
Au mot « publie » de Babacar : on publie les nouvelles fiches (sans prévenir les apprenants),
on archive celles qu'elles remplacent, et on remet de l'ordre dans les numéros. Chaque changement visible est d'abord montré à Babacar.

- Fil rouge : Les Délices de Maïmouna (base de démonstration, Odoo 19).
- Une fiche = un article : explication, exemple, exercice, « À retenir », 3 questions.
- Les réponses des quiz ne sont **pas** dans ce dépôt public.
- Générer le HTML : `python3 outils/generer.py s1_point_de_vente <dossier>` (ou `s2_ecommerce`…).

## Plan (26 leçons, environ 4 h 20)

| Section | Fiches | État |
|---|---|---|
| 1. Point de Vente | 1.1 à 1.11 | brouillons créés |
| 2. E-commerce | 2.1 à 2.7 | brouillons créés |
| 3. Site Web | 3.1 à 3.5 | brouillons créés |
| 4. Le canal direct vu par le consultant (nouvelle) | 4.1 à 4.3 | brouillons créés |
| 5. Synthèse | atelier, travail à rendre /20, quiz 20 questions | brouillons créés |

## Section 1 — brouillons dans le cours 236

| Code | Titre | Id | Remplace |
|---|---|---|---|
| 1.1 | Découvrir le Point de Vente d'Odoo | 2979 | 1886 |
| 1.2 | Créer et régler une caisse | 2980 | 1887 |
| 1.3 | Le mode restaurant | 2981 | 1888 |
| 1.4 | Le matériel de caisse | 2982 | 1889 |
| 1.5 | Ouvrir et fermer une session de caisse | 2983 | 2887 |
| 1.6 | Encaisser : paiements, remises et retours | 2984 | 2888 |
| 1.7 | Les rapports de caisse et le contrôle des écarts | 2985 | 2889 |
| 1.8 | Wave et Orange Money à la caisse | 2986 | 2890 |
| 1.9 | Clients, fidélité et promotions en caisse | 2987 | — (nouvelle) |
| 1.10 | Ce que la caisse fait dans le stock et la comptabilité | 2988 | — (nouvelle) |
| 1.11 | Rencontrer un commerçant : les bonnes questions | 2989 | — (nouvelle) |

## Section 2 — brouillons dans le cours 236

Placées après les vidéos EB (numéro d'ordre 8). Chaque fiche liée à une vidéo EB prévient que ces capsules
viennent de la formation E-Business. Paiement en ligne : journal « Wave Boutique » (un journal par compte marchand).

| Code | Titre | Id | Remplace |
|---|---|---|---|
| 2.1 | Lancer une boutique en ligne avec Odoo | 2990 | 1891 |
| 2.2 | Les réglages de la boutique | 2991 | 1892 |
| 2.3 | Le catalogue en ligne et les étapes de l'achat | 2992 | — (nouvelle) |
| 2.4 | Le paiement en ligne en Afrique de l'Ouest | 2993 | — (nouvelle) |
| 2.5 | La livraison : zones, retrait et paiement à la livraison | 2994 | — (nouvelle) |
| 2.6 | De la commande à la facture | 2995 | — (nouvelle) |
| 2.7 | Les chiffres de la boutique en ligne | 2996 | — (nouvelle) |

À vérifier sur une base Odoo 19 avant publication : nom exact du réglage « paiement à la livraison » (fiche 2.5).

## Section 3 — brouillons dans le cours 236

Placées après la fiche en ligne 1894 (numéro d'ordre 10). La fiche 3.1 renvoie à la vidéo EB-02, avec la même mise en garde.

| Code | Titre | Id | Remplace |
|---|---|---|---|
| 3.1 | Construire un site vitrine avec Odoo | 2997 | 1894 |
| 3.2 | Les pages qui donnent confiance | 2998 | — (nouvelle) |
| 3.3 | Être trouvé sur Google et avoir son nom de domaine | 2999 | — (nouvelle) |
| 3.4 | Du visiteur au client : formulaire, chat et CRM | 3000 | — (nouvelle) |
| 3.5 | Un site léger pour les téléphones | 3001 | — (nouvelle) |

## Section 4 — brouillons dans le cours 236

Nouveau titre de section 3002, placé pour l'instant **après** la Synthèse (numéro d'ordre 13), hors ligne.
Attention : à numéro d'ordre égal, Odoo met le titre de section avant les fiches. Un titre au même numéro que des fiches en ligne les « avale ».

| Code | Titre | Id | Remplace |
|---|---|---|---|
| — | 4. Le canal direct vu par le consultant (titre de section) | 3002 | — (nouveau) |
| 4.1 | Un seul catalogue pour la caisse, la boutique et le site | 3003 | — (nouvelle) |
| 4.2 | Ce qu'Odoo fait seul, et ce qui demande un module en plus | 3004 | — (nouvelle) |
| 4.3 | Les vérifications avant l'ouverture | 3005 | — (nouvelle) |

À la publication : remettre la section 4 avant la Synthèse, et renommer 2891 « 4. Synthèse » en « 5. Synthèse » (changement visible : accord de Babacar d'abord).

## Synthèse — brouillons dans le cours 236

Placés sous le titre en ligne 2891 (numéro d'ordre 12), après l'atelier et le quiz actuels. Textes : `fiches/s5_synthese.py` (`python3 fiches/s5_synthese.py <dossier>`). Le quiz final n'est pas dans le dépôt (il contient les réponses).

| Fiche | Id | Remplace |
|---|---|---|
| Atelier — Ouvrir la caisse et la boutique des Délices de Maïmouna (environ 1 journée) | 3006 | 2892 |
| Travail à rendre : le dossier de démarrage des Délices de Maïmouna (noté sur 20) | 3007 | — (nouveau) |
| Quiz final — Canal direct : caisse, boutique en ligne et site (20 questions) | 3008 | 2893 |

À archiver plus tard (après « publie ») : 1886, 1887, 1888, 1889, 2887, 2888, 2889, 2890, 1891, 1892, 1894, 2892, 2893.

## Journal

- 2026-12-10 : section 1 créée en brouillon (11 fiches, 33 questions). Rien de publié, rien d'annoncé.
- 2026-12-10 : section 2 créée en brouillon (7 fiches, 21 questions). Rien de publié, rien d'annoncé.
- 2026-12-10 : section 3 créée en brouillon (5 fiches, 15 questions). Rien de publié, rien d'annoncé.
- 2026-12-10 : section 4 créée en brouillon (titre 3002 + 3 fiches, 9 questions). Le titre 3002 s'était mis en ligne tout seul et avait pris sous lui la fiche en ligne 1894 pendant quelques minutes. Corrigé aussitôt : 3002 retiré du site, section 4 déplacée après la Synthèse. Rien d'annoncé.
- 2026-12-10 : Synthèse créée en brouillon (atelier 3006, travail à rendre 3007, quiz final 3008 de 20 questions). Rien de publié, rien d'annoncé.
- 2026-12-10 : section 2, ordre des réponses des 21 questions mélangé (accord de Babacar). La bonne réponse tombe 7 fois en 1re, 2e et 3e place. Fiches toujours en brouillon.
