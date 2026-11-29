# Formation Comptabilité Odoo — programme

Base de tournage : « Les Délices de Maïmouna » — Odoo 19 Enterprise, plan comptable SYSCOHADA Sénégal,
francs CFA, TVA 18 % / 10 %, exercice 2025 clôturé et verrouillé.
Capsules d'environ 10 minutes, structure commune décrite dans la compétence `formation-odoo`.

> ⚠ Cette base est en **Enterprise**. Plusieurs capsules (rapprochement bancaire avancé, rapports
> SYSCOHADA, immobilisations, budgets, relances, emprunts, révision) n'existent pas dans Odoo Community
> (la version de la base TAAGG) : elles sont marquées **[E]**.

Avancement : ☐ à écrire · ✎ brouillon OK · 🎙 voix OK · ✅ publiée

## Parcours 1 — Mettre en place la comptabilité (paramétrage)

| Code | Capsule | Ce qu'on apprend | Écrans | État |
|---|---|---|---|---|
| CPT-01 | Tour d’horizon de la Comptabilité | le tableau de bord, les journaux, les 6 menus et à quoi ils servent | Tableau de bord | ✅ 8:19 |
| CPT-02 | Les paramètres généraux | société, devise XOF, arrondis, présentation des factures, fonctions à activer | Configuration › Paramètres | ✅ 6:46 |
| CPT-03 | Le plan comptable SYSCOHADA | classes 1 à 9, lire un compte, créer un compte, groupes et étiquettes | Plan comptable (panneau des classes) | ✅ 6:10 |
| CPT-04 | Les journaux | ventes, achats, banque, caisse, opérations diverses ; créer un journal de caisse | Journaux | ✅ 5:58 |
| CPT-05 | Les taxes : la TVA au Sénégal | TVA 18 %, 10 %, exonérée ; créer une taxe, taxes par défaut, groupes de taxes | Taxes | ✅ 5:49 |
| CPT-06 | Positions fiscales | clients locaux / étrangers : remplacer automatiquement taxes et comptes | Positions fiscales | ✅ 6:00 |
| CPT-07 | Conditions de paiement et exercice fiscal | « 30 % à la commande, solde à 60 jours », escompte ; exercices fiscaux | Conditions de paiement, Exercices fiscaux | ✅ 6:00 |
| CPT-08 | Banque, caisse et moyens de paiement | relier un compte bancaire, modes de paiement, arrondi des paiements en espèces | Journaux, Modes de paiement | ✅ 5:57 |
| CPT-09 | Produits et catégories : où va l'argent | comptes de produits et de charges par catégorie et par article | Catégories de produits, Produits | ✅ 5:28 |

## Parcours 2 — Ventes et clients

| Code | Capsule | Ce qu'on apprend | Écrans | État |
|---|---|---|---|---|
| CPT-10 | Créer et valider une facture client | lignes, taxes, échéance, validation, envoi, l'écriture générée | Clients › Factures clients | ✅ 5:34 |
| CPT-11 | Avoirs et annulation | rectifier une erreur : avoir total ou partiel, remettre en brouillon | Clients › Avoirs | ✅ 4:48 |
| CPT-12 | Encaisser un paiement client | paiement total, partiel, plusieurs factures, escompte | Clients › Paiements | ✅ 5:09 |
| CPT-13 | Relancer les clients **[E]** | niveaux de relance, lettre et e-mail automatiques, échéancier clients | Niveaux de relance, Échéancier clients | ✅ 4:32 |

## Parcours 3 — Achats et fournisseurs

| Code | Capsule | Ce qu'on apprend | Écrans | État |
|---|---|---|---|---|
| CPT-14 | Saisir une facture fournisseur | saisie manuelle, numérisation d'une facture PDF, contrôle des taxes | Fournisseurs › Factures fournisseurs | ✅ 4:36 |
| CPT-15 | Notes de crédit et payer les fournisseurs | avoir fournisseur, paiement unique et groupé, échéancier fournisseurs | Fournisseurs › Paiements | ✅ 4:16 |
| CPT-16 | Notes de frais des employés | de la dépense à son remboursement et à l'écriture | Dépenses de l'employé | ✅ 3:28 |

## Parcours 4 — Trésorerie

| Code | Capsule | Ce qu'on apprend | Écrans | État |
|---|---|---|---|---|
| CPT-17 | Importer un relevé bancaire | import CSV / OFX / CAMT, saisie manuelle d'une ligne | Tableau de bord › Banque | ✅ 3:14 |
| CPT-18 | Le rapprochement bancaire **[E]** | relier chaque ligne du relevé à une facture ou un paiement | Rapprochement | ✅ 3:09 |
| CPT-19 | Modèles de rapprochement **[E]** | automatiser les frais bancaires, agios, commissions | Modèles de rapprochement | ✅ 2:46 |
| CPT-20 | La caisse | encaissements et décaissements en espèces, contrôle de caisse | Journal de caisse | ✅ 3:39 |
| CPT-21 | Les emprunts **[E]** | créer un emprunt, échéancier, écritures automatiques | Actif & passif › Emprunts | ✅ 3:08 |

## Parcours 5 — Opérations comptables

| Code | Capsule | Ce qu'on apprend | Écrans | État |
|---|---|---|---|---|
| CPT-22 | Écritures d'opérations diverses | saisir une OD, extourner, dupliquer | Pièces comptables | ✅ 3:21 |
| CPT-23 | Le lettrage | relier factures et paiements, lettrage manuel, comptes non lettrés | Clôture › Lettrer | ✅ 3:04 |
| CPT-24 | Immobilisations et amortissements **[E]** | modèles d'immobilisations, créer une immobilisation, tableau d'amortissement, cession | Immobilisations, Modèles d'immobilisations | ✅ 3:28 |
| CPT-25 | Charges et produits constatés d'avance **[E]** | étaler une charge ou un produit sur plusieurs mois | Écritures de régularisation | ✅ 3:24 |
| CPT-26 | Factures à recevoir et à émettre **[E]** | régularisations de fin de période liées aux achats et ventes | Révision › Achats / Ventes | ✅ 3:25 |
| CPT-27 | Comptabilité analytique | dimensions, comptes analytiques, modèles de répartition | Comptabilité analytique | ✅ 4:14 |
| CPT-28 | Les budgets **[E]** | créer un budget, suivre le réalisé, rapport de budget | Budget analytique, Rapport de budget | ✅ 3:01 |

## Parcours 6 — Fiscalité, clôture et rapports

| Code | Capsule | Ce qu'on apprend | Écrans | État |
|---|---|---|---|---|
| CPT-29 | La déclaration de TVA **[E]** | rapport de taxes, clôture de la période de TVA, écriture de TVA à payer | Déclarations fiscales | ✅ 3:17 |
| CPT-30 | Balance et grands livres **[E]** | lire la balance, le grand livre général et partenaires, filtrer, exporter | Grands livres | ✅ 2:47 |
| CPT-31 | Les états financiers SYSCOHADA **[E]** | bilan, compte de résultat, flux de trésorerie, rapport Syscohada | Analyse › Syscohada, Comptes annuels | ✅ 3:20 |
| CPT-32 | Contrôles et révision **[E]** | audit du journal, contrôles, dossiers de travail, piste d'audit | Révision | ✅ 3:03 |
| CPT-33 | Clôturer l'exercice | dates de verrouillage, sécuriser les écritures, report à nouveau | Clôture | ✅ 3:23 |

**33 capsules ≈ 5 h 30 de formation.**

## Journal de production

- **CPT-01** (28 octobre 2026) : version finale avec la voix de Babacar LO (clone ElevenLabs
  « Babacar LO (naturel) », vitesse 1,0), 8 min 19 s, 44 étapes, ≈ 7 700 caractères de voix.
  Contrôle qualité fait (images clés, synchro voix et image, son à −16 LUFS). À publier.
- **CPT-02** (28 octobre 2026) : version finale, 6 min 46 s, 40 étapes, ≈ 5 800 caractères de voix.
  Change la base (on garde ces réglages pour la suite) : adresse « Rue 22, Médina, Dakar », mise en page
  des documents « Bold », montant des factures en toutes lettres. Retourner : `python3 formations/comptabilite/etat-depart.py CPT-02` d'abord.
  Contrôle qualité fait (images clés, synchro, −16 LUFS, prononciation NINEA / XOF / SYSCOHADA vérifiée). À publier.
- **CPT-03** (28 octobre 2026) : version finale, 6 min 10 s, 40 étapes, ≈ 5 500 caractères de voix.
  Crée le compte 702110 « Ventes de pâtisseries » (gardé). Le menu « Groupes de comptes » n'existe qu'en mode
  développeur dans cette base : les classes sont montrées avec le panneau de gauche du plan comptable.
  Contrôle qualité fait. À publier.
- **CPT-04** (29 octobre 2026) : version finale, 5 min 58 s, 36 étapes, ≈ 5 300 caractères de voix.
  Crée le journal « Caisse boutique » (Espèces, préfixe CAI) et son compte 571001, créé par Odoo : un journal
  Espèces n'accepte que des comptes « Banque et espèces », et le 571100 du plan est en « Actifs circulants ».
  Gardés pour CPT-08 et CPT-20. Contrôle qualité fait. À publier.
- **CPT-05** (31 octobre 2026) : version finale, 5 min 49 s, 35 étapes, ≈ 5 000 caractères de voix.
  Crée la taxe de vente « 18% TTC » par duplication de « 18% » (gardée). Une phrase (étape 20) a été
  régénérée : la voix clonée avait ajouté un « euh » (repéré par la transcription de contrôle).
- **Mise en ligne** (31 octobre 2026) : CPT-01 à CPT-05 déposées sur Drive et ajoutées en brouillon dans le cours
  taagg-school.com « Bloc 4 — Finance & RH », section « Module comptabilité » (une leçon vidéo + une fiche
  article par capsule). Les liens Drive des vidéos se collent à la main (le connecteur n'a pas le droit).
- **CPT-06** (31 octobre 2026) : version finale, 6 min 00 s, 39 étapes, ≈ 5 000 caractères de voix.
  Odoo 19 : la règle de remplacement est portée par la taxe (champs Position fiscale et Remplace).
  Démonstration avec le client « Pâtisserie de Banjul » (Gambie), retiré par etat-depart.py. CPT-01 à CPT-05 publiées.
- **CPT-07** (31 octobre 2026) : version finale, 6 min 00 s, 36 étapes, ≈ 5 200 caractères de voix.
  Crée la condition « 50 % à la commande, solde à 30 jours », la pose sur la Boutique Les Almadies et montre
  une facture brouillon coupée en deux versements de 59 000 F ; tout est remis à zéro par etat-depart.py.
- **CPT-08** (1er novembre 2026) : version finale, 5 min 57 s, 36 étapes, ≈ 5 000 caractères de voix.
  Numéro de compte fictif sur le journal Banque, journal Wave (compte 521005), option et arrondi au 5 F
  (758800 / 658800), démonstration 2 398 F → 2 400 F. Tout est défait par etat-depart.py ; piège : Odoo archive
  un numéro de compte supprimé (et refuse de le renommer tant qu'il est « approuvé »).
- **CPT-09** (1er novembre 2026) : version finale, 5 min 28 s, 29 étapes, ≈ 4 700 caractères de voix.
  Catégories « Pâtisseries Individuelles » → 702110 et « Intrants » → 602100 ; facture millefeuille (702110) +
  croissant (701100). Remis à zéro par etat-depart.py. **Parcours 1 terminé** (CPT-01 à CPT-09).
- Base de tournage : le 1er novembre 2026, la société a été renommée « © Les Délices de Maïmouna » (hors tournage).
  Les scénarios CPT-01, 02 et 07 surlignent l'ancien nom : à adapter avant de les retourner.
  (2 novembre : le nom d'origine « correction les délices de maimouna » est revenu.)
- **CPT-10** (2 novembre 2026) : version finale, 5 min 34 s, 34 étapes, ≈ 4 800 caractères de voix.
  Client « Traiteur Saveurs du Plateau » préparé par l'API (Odoo 19 n'a pas de création en un clic depuis la facture),
  facture INV/2026/00002 (59 000 F) validée à l'écran puis remise en brouillon et supprimée par etat-depart.py.
  Une phrase (étape 22) régénérée : la voix clonée avait dit « sont qui sont ».
- **CPT-11** (2 novembre 2026) : version finale, 4 min 48 s, 30 étapes, ≈ 4 150 caractères de voix.
  Avoir partiel RINV/2026/00001 (10 macarons, 4 720 F) sur INV/2026/00002 ; Odoo 19 le lettre tout seul
  (« Extourné », montant dû 54 280 F, bandeau Partiel). etat-depart.py supprime l'avoir et refait la facture à neuf
  (historique propre, même numéro). Nouveau réglage `sous_titres: haut` pour ne pas cacher les totaux.
  Une phrase (étape 25) régénérée : la voix clonée avait commencé par « euh ».
- **CPT-12** (4 novembre 2026) : version finale, 5 min 09 s, 34 étapes, ≈ 4 450 caractères de voix.
  Odoo 19 : sans « Compte de paiements entrants en suspens » sur le mode de paiement, un paiement n'écrit rien
  et la facture garde son montant dû → réglé à l'écran (Caisse → 571001, Wave → 521003 en suspens).
  Paiement total Wave (Traiteur 54 280), partiel caisse (Almadies 50 000, « Laisser ouvert »), groupé Wave
  (Almadies 91 600), escompte « 2/7 Net 30 » (INV/2026/00004, 118 000 → 115 640). INV/2026/00003 et 00004
  créées par etat-depart.py, qui défait paiements et réglages et nettoie l'historique des factures.
- **CPT-13** (5 novembre 2026) : version finale, 4 min 32 s, 31 étapes, ≈ 3 800 caractères de voix.
  Odoo 19 : pas de menu Relances ; on passe par le filtre « Nécessite un suivi », le bouton « Dû » (rapport de relance)
  et l'onglet Comptabilité (cadre Suivi des factures). Crée le niveau « 60 jours — Dernier rappel » (activité Appeler).
  INV/2026/00005 (Almadies, 20 j de retard) et 00006 (Traiteur, 35 j) créées par etat-depart.py, adresses .example.
  Après « Imprimer et envoyer », la page du rapport ne répond plus aux clics : la fiche est rouverte par son adresse.
  Deux phrases régénérées (« euh » ; « Imprimer et » prononcé « imprimeur » → virgule).
- **CPT-14** (5 novembre 2026) : version finale, 4 min 36 s, 30 étapes, ≈ 4 100 caractères de voix. Parcours 3 commencé.
  BILL/2026/11/0001 Grands Moulins de Dakar, réf. GMD-2026-1187, 10 sacs de farine T55 à 18 000 F → 212 400 F, compte 602100.
  Odoo 19 : colonne Produit cachée sur les lignes de facture fournisseur (affichée à l'écran) ; Odoo propose 900 000 F le sac
  (prix de la fiche au kilo × 50 kg) → on saisit le prix de la facture. Numérisation (bouton Charger) montrée sans être lancée.
  Trois phrases régénérées (« cent quatre-vingt mille » mal dit, un « euh », un mot parasite en tête de phrase).
- **CPT-15** (6 novembre 2026) : version finale, 4 min 16 s, 28 étapes, ≈ 3 700 caractères de voix.
  Avoir fournisseur RBILL/2026/11/0001 (1 sac déchiré, 21 240 F) → dû 191 160 F ; réglage Banque › Paiements sortants
  → 521004 ; échéancier fournisseurs ; paiement Grands Moulins 191 160 F ; paiement groupé Épicerie 35 400 F
  (BILL/2026/09/0001 + BILL/2026/10/0001 « EPI-1015 », créée par etat-depart.py). Cinq phrases régénérées.
  À noter : la carte Achats du tableau de bord affiche « Séquences irrégulières » (factures recréées par l'API à des dates
  antérieures) ; sans conséquence pour les capsules, à ne pas commenter.
- **CPT-16** (6 novembre 2026) : version finale, 3 min 28 s, 22 étapes, ≈ 2 900 caractères de voix. **Parcours 3 terminé.**
  Odoo 19 : plus de rapport de dépenses ; Soumettre → Approuvé (validation automatique) → « Enregistrer les pièces
  comptables » (fenêtre journal Achats) → ticket BILL/2026/11/0002 au nom d'Amy BA → Payer (Banque). Compte corrigé à l'écran :
  638300 Réceptions au lieu de 601100. Prononciation « Amy Ba » ajoutée ; deux phrases régénérées.
- **CPT-17** (7 novembre 2026) : version finale, 3 min 14 s, 19 étapes, ≈ 2 600 caractères de voix. Parcours 4 commencé.
  Import du CSV `fichiers/releve-banque-novembre.csv` (UTF-8 avec BOM, colonnes auto-reconnues) par « Charger » de la
  réconciliation bancaire ; Odoo relie seul les 3 virements aux paiements de CPT-15/16 ; ligne manuelle « frais de tenue
  de compte » (−2 500 F). Nouveau geste `televerser` dans tuto.mjs. Prononciation Charger/Tester/Importer → Chargé/Testé/Importé
  (la voix disait « chargeur »). Crédit ElevenLabs presque épuisé (≈ 3 300 caractères jusqu'au 17 novembre).
- Base de tournage partagée : le 6 novembre, une autre session y a créé des paiements « Fatou Ba » (Banque, Wave) ;
  les états de départ n'y touchent pas.
- **CPT-18** (7 novembre 2026) : brouillon muet validé techniquement, 3 min 16 s, 21 étapes, ≈ 2 750 caractères de voix.
  **Voix à générer après la remise à zéro du crédit ElevenLabs (17 novembre).** Part de la fin de CPT-17 (etat-depart.py
  s'arrête si le relevé manque) ; ajoute le virement du traiteur (127 440 F) lettré avec INV/2026/00006 ; frais → 631800 ;
  versement d'espèces → 585001 (la sortie de caisse de CPT-20 utilisera le même compte).
- **CPT-19** (8 novembre 2026) : brouillon muet, 2 min 54 s, 19 étapes, ≈ 2 600 caractères. **Voix après le 17 novembre.**
  Odoo 19 : modèles accessibles par le menu « ⋮ » de la carte Banque › Modèles. Le modèle livré « Frais bancaires »
  (Bank Fees, 601100, manuel) est corrigé (FRAIS, Banque, 631800) et automatisé ; import de `releve-banque-novembre-2.csv`
  (2 frais) rapprochés seuls. etat-depart.py range les lignes sans relevé dans le relevé de CPT-17 (sinon « relevé invalide »).
- **CPT-20** (14 novembre 2026) : brouillon muet, 3 min 50 s, 21 étapes. **Voix après le 17 novembre.**
  Caisse boutique : recette de départ « Ventes comptoir » 300 000 F (créée par l'API, rangée en 701100, dans un relevé, sinon
  pas de « Solde actuel ») ; encaissement en espèces de INV/2026/00005 relié seul par Odoo ; gaz −6 000 F → 605300 ;
  versement à la banque −300 000 F → 585001 ; écart de caisse −500 F → 658800. Solde : 29 400 F puis 28 900 F.
- **CPT-21** (14 novembre 2026) : brouillon muet, 3 min 05 s, 19 étapes. **Voix après le 17 novembre.** Parcours 4 complet en brouillon.
- **CPT-22** (17 novembre 2026) : brouillon muet, 3 min 10 s, 17 étapes. Odoo 19 : le bouton s'appelle « Écriture d'extourne » et la fenêtre ne demande plus de motif (journal + date seulement). Une extourne datée dans le futur reste en brouillon (« comptabilisée automatiquement à la date ») : la capsule saisit donc les salaires d'octobre (31/10) et garde la date du jour proposée pour l'extourne. Voix à faire.
  « Prêt four — Banque », 3 000 000 F, 9 %, 2 ans, début 1er décembre : 24 échéances de 137 054 F. Odoo 19 : la date de début
  de la fenêtre Calculer est un bouton (clic avant de taper) ; le champ « Intérêt » doit égaler la somme arrondie des intérêts
  (288 293,98 → 288 294), sinon « Opération invalide ». Comptes 162000 (×2), 671200, journal Opérations diverses.

## Ordre de tournage proposé

1. CPT-01 (pilote : valide le ton, la voix et la durée de 10 min).
2. Parcours 1 dans l'ordre (le paramétrage conditionne tout le reste).
3. Parcours 2 et 3, puis 4, 5, 6.
- **CPT-18 à CPT-22** (17 novembre 2026) : voix générées et contrôlées (≈ −16 LUFS, transcription de chaque piste). Corrections : « Lettrer » → prononciation « Lettré » (CPT-18) ; « carte Banque » lue « carte bancaire » → « la carte de la banque » (CPT-19) ; « euh » parasites régénérés (CPT-21 étape 5, CPT-22 étape 12) ; « Odoo date » entendu « au dos date » → reformulé (CPT-22).
- Leçons taagg-school.com (brouillon, cours 238) : vidéos 2877 (CPT-18), 2879 (19), 2881 (20), 2883 (21), 2885 (22), 3 questions chacune ; fiches 2878, 2880, 2882, 2884, 2886. Vidéos en attente des liens Drive.
- **CPT-23** (21 novembre 2026) : brouillon muet, 3 min 15 s, 16 étapes. Menu Comptabilité › Lettrer (/odoo/reconcile), bouton « Lettrer » quand on coche des lignes. Cas filmés : paiement Wave du traiteur saisi avant la facture (40 120 F, compte 411100) et les deux lignes du compte 585001 (banque CPT-18 / caisse CPT-20). La facture passe « En cours de paiement » (l'argent attend le relevé Wave, compte 521003). Le groupe « Fatou Ba » vient d'une autre session : on n'y touche pas, et on ne clique jamais « Lettrage automatique ». Liste des factures : pas de colonne Référence, on cherche le traiteur et on ouvre la ligne « 40 120 ».
- CPT-18 : fiche publiée le 21 novembre ; la leçon vidéo 2877 porte le lien Drive de CPT-19 (à corriger par Babacar, le robot ne peut pas changer un lien Drive) ; le bon fichier : CPT-18-rapprochement-bancaire.mp4 (1LadPVmg9VD3iJz9WGDEbEX8avp37Th6G).
- **CPT-24** (21 novembre 2026) : brouillon muet, 3 min 29 s, 18 étapes. Facture du four préparée par l'API (Cuisines Pro Dakar, CPD-2026-077, 3 000 000 F HT sur 241100, datée du 01/11/2026 pour des montants ronds : 100 000 F en 2026, 600 000 F/an, 500 000 F en 2031). Le formulaire du modèle n'a pas de compte d'immobilisation (il vient de la ligne de facture reliée dans l'onglet « Factures fournisseurs »). Odoo 19 : pas de bouton « Vendre ou mettre au rebut » ; la cession passe par « Modifier l'amortissement » (Céder / Vendre / Réévaluez / Mettre en attente). Ne pas surligner la barre de statut après confirmation (une bulle d'aide s'ouvre au survol).
- Voix CPT-23 et suivantes bloquées le 21 novembre : ElevenLabs signale un paiement d'abonnement échoué.
- **CPT-25** (22 novembre 2026) : brouillon muet, 3 min 22 s, 17 étapes. La base livrait des comptes faux pour les constatés d'avance (311100 Biens A1 et 151000) : corrigés à l'écran en 476000 / 477000 (Paramètres, recherche « constat »), remis faux par etat-depart.py. Facture d'Assurances du Plateau (AP-2026-1145, 1 200 000 F sur 625100, sans TVA, datée et comptée au 01/11) en brouillon ; colonne optionnelle « Date de report » (deux cases début → fin). tuto.mjs : `champ: deferred_end_date` vise la 2e case par son data-field. Ne pas appuyer sur Entrée dans la ligne (Odoo ajoute une ligne vide) ni sur Échap (annule la saisie) : on clique sur le titre. Bouton « Écritures de report » en haut de la facture : 1 écriture vers 476000 puis 12 × 100 000 F.
- **CPT-26** (23 novembre 2026) : brouillon muet, 3 min 28 s, 18 étapes. Révision › « Facture à recevoir » / « Factures à émettre » (lignes groupées par partenaire, pas de recherche texte), bouton « Créer des écritures de régularisation ». Odoo n'accepte que des comptes « passif courant » (achats) / « actif courant » (ventes) : 408100 et 418100 sont typés fournisseur / client, d'où les sous-comptes 408800 et 418800 ajoutés par etat-depart.py. Commandes P00010 (Laiterie Ndiaye & Fils, beurre 180 000 F) et S00092 (Traiteur, 6 fraisiers 91 524 F) créées une fois et gardées. Écritures nommées « Entrée cumulée Charge / Revenus au 30/11/2026 », extournes au 01/12 ; en brouillon programmé tant que la date est à venir (retirer le filtre « Comptabilisé » dans Pièces comptables).
- 23 novembre : nouvelle clé ElevenLabs (compte Creator actif, renouvellement le 8 décembre) et nouvelle voix « Babacar LO (naturel) » de ce compte (ELEVENLABS_VOICE_ID changé dans .env). L'ancien compte est bloqué (paiement en retard).
- **CPT-23 à CPT-26** (26 novembre 2026) : voix générées avec le nouveau compte ElevenLabs. Piège : l'environnement cloud « Tutoriel ODOO » définit ELEVENLABS_API_KEY (ancienne clé, compte bloqué) et tuto.mjs préfère les variables d'environnement au .env → lancer `env -u ELEVENLABS_API_KEY node tuto.mjs …` tant que la variable n'est pas mise à jour. Le nouveau clone ajoute des « euh » en début de phrase : 9 pistes régénérées ; « Lettrer » se dit « lettrer » (minuscule) dans CPT-23 ; CPT-25 étape 7 reformulée.
- **CPT-27** (26 novembre 2026) : brouillon muet, 4 min 19 s, 19 étapes. Dimension « Activités » (Boutique, Traiteur) créée à l'écran ; loyer de SCI Corniche Ouest (450 000 F, 622200) réparti 70 / 30 dans la fenêtre de répartition (.analytic_distribution_popup : colonne de la nouvelle dimension = x_planN_id, N change à chaque création → nouvelle action tuto.mjs `taper_dans`) ; modèle de répartition (liste éditable, enregistrée en cliquant à côté) partenaire Traiteur → 100 % Traiteur ; facture de 2 fraisiers au traiteur ; Analyse › Rapport Analytique (tableau croisé : clic sur « Total » puis « Activités »). etat-depart.py supprime dimension, comptes, modèle et pièces liées.
- **CPT-27** (27 novembre 2026) : version finale avec voix, 4 min 14 s, −16 LUFS ; « euh » régénérés (étapes 3, 11, 15). Conteneur renouvelé ce jour : le .env (non versionné) est à recréer à chaque nouvelle machine (ODOO_BASE, ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID, CHROMIUM_CHEMIN=/opt/pw-browsers/chromium car le Playwright du dépôt ne trouve pas le navigateur du conteneur) ; tant que la variable d'environnement cloud garde l'ancienne clé, lancer avec `env -u ELEVENLABS_API_KEY`.
- **CPT-28** (27 novembre 2026) : brouillon muet, environ 3 min, 15 étapes. Odoo 19 : budget analytique (une ligne par compte analytique, colonne de la dimension = x_planN_id), bouton « Ouvrir » (action_budget_confirm). État de départ : dimension Activités et loyer de novembre réparti 70 / 30 comptabilisé → réalisé Boutique 315 000 F (au-dessus des 300 000 F budgétés), Traiteur 135 000 F (sous les 150 000 F). Colonne « Théorique » dépendante du jour : non citée. Analyse › Rapport de budget (tableau croisé budget / engagé / réalisé).
- **CPT-28** (28 novembre 2026) : version finale avec voix, 3 min 01 s, −16 LUFS, aucune piste à refaire. Parcours 5 terminé.
- Leçons taagg-school.com CPT-23 à 28 (28 novembre 2026, brouillon, cours 238) : vidéos 2921 à 2926 (3 questions chacune, sans lien : vidéos pas encore sur le Drive), fiches 2927 à 2932. État du cours : CPT-01 à 12 en ligne ; vidéos CPT-13 à 22 en brouillon (attendent « publie » ; CPT-18 porte le lien de CPT-19) ; fiches CPT-19 à 22 en brouillon.
- 28 novembre 2026 : publiés (sans prévenir les apprenants) les vidéos CPT-13 à 17 et 19 à 22 et les fiches CPT-19 à 22, liens Drive vérifiés. Restent en brouillon : vidéo CPT-18 (lien à corriger par Babacar) et toutes les leçons CPT-23 à 28 (vidéos pas encore sur le Drive).
- **CPT-29** (28 novembre 2026) : brouillon muet, 3 min 22 s, 19 étapes. Odoo 19 : Comptabilité › Déclarations fiscales (account.return), étapes Examiner / Soumettre / Paiement, contrôles automatiques (Revu / Anomalie), bouton « Déclaration TVA (SN) » pour le rapport. Périodes configurées une fois le 28/11 (ouverture 01/11/2026, mensuel) : Odoo refuse de supprimer les déclarations qu'il crée, donc ce réglage reste et la capsule l'explique sans le refaire. Choix de Babacar : on montre sans valider ni soumettre (base partagée). etat-depart.py remet les deux anomalies d'octobre et nettoie l'historique de la déclaration ; montants d'octobre non cités (en partie issus d'une autre session).
- **CPT-29** (28 novembre 2026) : version finale avec voix, 3 min 17 s, −16 LUFS ; « euh » régénérés (étapes 6, 7, 14, 18). Le tableau de bord montre maintenant deux journaux ajoutés par une autre session (« Orange Money Comptoir », « Wave Comptoir »).
- **CPT-30 et CPT-31** (28 novembre 2026) : brouillons muets (2 min 59 s, 3 min 16 s), capsules en lecture seule (etat-depart.py n'a rien à remettre). Balance, grand livre général (caisse 571001 de CPT-20), grand livre partenaires (traiteur, colonne Lettrage) ; bilan et compte de résultat en version « (SYSCOHADA) » via le bouton « Rapport: » (codes AD…DZ, TA…XI), flux de trésorerie mis sur l'année (par défaut octobre, vide). Aucun total cité (base partagée) sauf le four (AM, 3 000 000 F).
- **CPT-30 et CPT-31** (28 novembre 2026) : versions finales avec voix (2 min 47 s, 3 min 20 s), −16 LUFS ; 6 pistes avec « euh » régénérées ; CPT-30 : partie « Exporter » rattachée au grand livre des partenaires (chapitre YouTube < 10 s refusé).
- **CPT-32 et CPT-33** (28 novembre 2026) : brouillons muets. CPT-32 : Révision › Audit du journal, Dossiers de travail (fenêtre « Commencer un audit » : dates en boutons data-field date_from / date_to, à cliquer avant de taper ; « Générer l'audit » → ~50 contrôles ; un contrôle passé Revu), Piste d'audit ; etat-depart.py supprime l'audit. CPT-33 : déclaration « Clôture annuelle : impôt des sociétés 2026 » (retirer le filtre « À faire »), fenêtre Dates de verrouillage montrée puis « Ignorer » (choix de Babacar, comme CPT-29 : rien de validé ni verrouillé), bilan SYSCOHADA lignes CJ / CH ; etat-depart.py vérifie qu'aucun verrou n'a été posé (exercice 2025 déjà verrouillé au 31/12/2025).
- **CPT-32 et CPT-33** (28 novembre 2026) : versions finales avec voix (3 min 03 s, 3 min 23 s), −16 LUFS, 3 pistes « euh » régénérées. **Les 33 capsules de la formation sont produites avec voix.** Reste : dépôt Drive et leçons/publication de CPT-23 à 33, lien de la vidéo CPT-18.
- 28 novembre 2026 : leçons CPT-29 à 33 créées en brouillon (vidéos 2958 à 2962 avec 3 questions chacune, fiches 2963 à 2967). Liens Drive : CPT-23 à 28 posés par Babacar et vérifiés (noms ; tailles identiques pour 27-28) ; CPT-29 à 33 à coller par Babacar (le robot ne peut pas écrire un lien Drive). CPT-18 : lien corrigé par Babacar.
- 29 novembre 2026 : publiés (sans prévenir les apprenants) la vidéo CPT-18, les vidéos CPT-23 à 28 et les fiches CPT-23 à 33. Restent en brouillon : vidéos CPT-29 à 33 (2958 à 2962), en attente des liens Drive (à coller par Babacar ; fichiers 1kR4-…, 1FE_1…, 1MBBw…, 1FRdY…, 1A-W4…).
- **29 novembre 2026 : formation complète en ligne.** Vidéos CPT-29 à 33 publiées (liens collés par Babacar, vérifiés). Les 33 capsules (vidéo + quiz + fiche) sont publiées sur taagg-school.com, cours 238, sans annonce aux apprenants.
