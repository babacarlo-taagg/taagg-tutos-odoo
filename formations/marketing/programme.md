# Formation Marketing & Helpdesk — capsules vidéo (proposition)

Cours taagg-school.com : **Bloc 8 — Marketing & Helpdesk** (cours 237). Aujourd'hui : 3 sections
(« 1. Email Marketing », « 2. Marketing Automation », « 3. Helpdesk »), 5 articles, aucune vidéo, aucun quiz.

Base de tournage : « Les Délices de Maïmouna » — Odoo 19 Enterprise, **partagée** avec les autres formations.
État relevé le 19/12 :
- installés : Email Marketing, Marketing Automation, CRM, Sondages, Live chat, liens traçés ;
- **non installés** : Helpdesk, Événements, SMS marketing ;
- 1 liste « Newsletter » avec un seul contact (l'adresse de Babacar, qu'on n'utilise pas), 0 campagne, 0 parcours.
- Le compte « Formateur TAAGG » a déjà les droits Email Marketing et Marketing Automation.

> ⚠ La base TAAGG (Community 20) n'a ni Marketing Automation ni Helpdesk : ces capsules sont marquées **[E]**
> (Enterprise), comme dans la formation Comptabilité.

Fil rouge : Maïmouna veut faire revenir les clients du **Comptoir Médina** (bloc 7) : une liste de clients fidèles,
une lettre « Douceurs de fin d'année », un parcours de bienvenue automatique, puis un service client pour les
réclamations de la boutique en ligne. Capsules de **3 à 5 minutes**, même squelette que le POS : introduction ·
parties numérotées · 3 pièges · récapitulatif · exercice. Voix de Babacar, même vitesse.

Avancement : ☐ à écrire · 📝 scénario écrit · ✎ brouillon muet OK · 🎙 voix OK · ✅ publiée

## Les capsules

| Code | Capsule | Ce qu'on apprend | Écrans | Section | État |
|---|---|---|---|---|---|
| MKT-01 | Une liste de diffusion propre | créer la liste « Clients fidèles Médina » ; ajouter et importer des contacts ; le consentement et la désinscription (loi sénégalaise sur les données personnelles) ; la liste noire | Email Marketing › Listes, Contacts | 1 | ✅ 3:28 (publiée le 20/12, leçon 3052, 3 questions) |
| MKT-02 | Écrire et envoyer une campagne e-mail | une campagne depuis un modèle ; objet, aperçu, blocs, bouton vers la boutique ; l'envoi de test ; programmer l'envoi | Email Marketing › Campagnes | 1 | ✅ 2:56 (publiée le 20/12, leçon 3053, 3 questions) |
| MKT-03 | Lire les résultats d'une campagne | reçus, ouverts, cliqués, réponses, rebonds ; les liens traçés ; le test A/B sur l'objet | Email Marketing, Liens | 1 | ✅ 3:02 (publiée le 20/12, leçon 3054, 3 questions) |
| MKT-04 | Un parcours de bienvenue automatique **[E]** | une campagne automatisée : déclencheur (nouveau contact), e-mail de bienvenue, relance à 3 jours si pas d'ouverture, filtre | Marketing Automation | 2 | ✅ 2:54 (publiée le 20/12, leçon 3055, 3 questions) |
| MKT-05 | Suivre le parcours et mesurer ce qu'il rapporte **[E]** | tester le parcours, suivre les participants ; UTM (campagne, source, support) ; pistes du CRM et ventes rattachées | Marketing Automation, CRM, Ventes | 2 | ✎ vidéo finale 2:54 (20/12), à publier |
| HLP-01 | Mettre en place le service client **[E]** | une équipe « Service client boutique » ; les étapes ; l'affectation ; la création de tickets par e-mail et par formulaire | Helpdesk › Configuration | 3 | ☐ (Helpdesk à installer) |
| HLP-02 | Traiter un ticket de bout en bout **[E]** | un client reçoit un gâteau abîmé : ticket, priorité, délai (SLA), réponse, résolution, avis du client | Helpdesk › Tickets | 3 | ☐ |
| HLP-03 | Les chiffres du support **[E]** | tickets ouverts, délais tenus ou dépassés, satisfaction ; ce qu'on améliore | Helpdesk › Analyse | 3 | ☐ |

**8 capsules ≈ 30 minutes.** Ordre de tournage imposé : MKT-01 → HLP-03.
Les Événements (cités dans la description du cours) n'ont pas de section : pas de capsule proposée.

## Prudence sur la base partagée

- **Aucun e-mail à de vraies personnes** : les contacts de la liste sont des clients de démonstration, avec des
  adresses fictives réservées (domaine `example.com`, qui ne reçoit jamais de courrier) ; seul l'**envoi de test** part, vers l'adresse du compte formateur.
  La liste « Newsletter » existante (adresse de Babacar) n'est pas touchée.
- MKT-03 a besoin de chiffres : les résultats (ouverts, cliqués) sont préparés par l'API sur la campagne de
  démonstration, sans rien envoyer.
- Ce que chaque capsule crée sera noté ici et défait par `formations/marketing/etat-depart.py`
  (accord permanent de Babacar).

## Questions pour Babacar avant de tourner

1. **Helpdesk n'est pas installé** sur la base de tournage. Je l'installe par l'API (application Enterprise,
   comprise dans l'abonnement de la base si elle est en formule « toutes applications » ; sinon Odoo peut la
   facturer). On l'installe, ou on garde la section Helpdesk en articles seulement ?
2. **Capsules [E]** : Marketing Automation et Helpdesk n'existent pas dans la base TAAGG Community. On les
   filme quand même (comme les capsules [E] de Comptabilité), en le disant dans l'introduction ?
3. Ordre : je commence par MKT-01 en brouillon muet pendant que tu réfléchis à Helpdesk ?

## Ce que chaque capsule crée (défait par `etat-depart.py`)

| Capsule | Créé à l'écran |
|---|---|
| MKT-01 | la liste « Clients fidèles Médina » ; 5 contacts @example.com (Awa Sarr, Moussa Ndoye, Mariama Sow, Ibrahima Fall, Aïssatou Ba) ; Moussa désinscrit ; ibrahima.fall@example.com en liste noire |
| MKT-02 | préparé par l'API : la liste de MKT-01 et le modèle favori « Modèle Délices de Maïmouna » (`modele-maimouna.json`) ; à l'écran : la campagne « Douceurs de fin d'année au comptoir Médina », un envoi de test au compte formateur, la planification au 22/12 (annulée et retirée par le script juste après le tournage) |
| MKT-03 | préparé par l'API : la liste agrandie à 42 contacts @example.com et la campagne « Douceurs » marquée envoyée le 16/12, avec des résultats écrits (40 envois, 2 rebonds, 24 ouvertures, 9 clics, 3 réponses) — aucun e-mail ne part ; à l'écran : une copie de la campagne avec un test A/B et sa version alternative, en brouillon (retirées par le script) |
| MKT-04 | préparé par l'API : le filtre favori « Clients fidèles Médina » (contacts de la liste) et les deux e-mails du parcours (« Bienvenue chez Les Délices de Maïmouna », « Votre douceur de bienvenue vous attend ») ; à l'écran : la campagne automatisée « Bienvenue au comptoir Médina » (bienvenue, puis relance à 3 jours si pas ouvert), jamais lancée, retirée par le script avec sa campagne de suivi et ses sources |
| MKT-05 | préparé par l'API : tout ce que crée MKT-04, plus le parcours « Bienvenue au comptoir Médina » (jamais lancé), le contact d'essai « Essai Formateur TAAGG » (formateur.tuto@taagg-gui.com) dans la liste, la cliente fictive Awa Sarr (@example.com), sa piste « Baptême : 40 fatayas et un gâteau » et son devis, rattachés à la campagne (suivi UTM) ; à l'écran : un participant de test et l'e-mail de test envoyé au formateur ; tout est retiré par le script |
