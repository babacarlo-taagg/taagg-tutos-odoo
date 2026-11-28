"""Bloc 5 — Sections « Projet tutoré » (2769) et « Évaluation » (2774), cours 212.
Fiches de méthode (pas de code nouveau) : sujets fictifs inspirés de demandes courantes en Afrique de l'Ouest,
entreprises et personnes inventées. Le contenu technique attendu reprend les Blocs 1 à 5, tous vérifiés sur Odoo 20."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "outils"))
from fiche import fiche

V, F = True, False

LECONS = [
# ---------------------------------------------------------------- 5.4.1
dict(code="5.4.1", id=2770, seq=41, minutes=30,
titre="Le sujet : un module pour une vraie demande d'entreprise",
description="Choisir son sujet parmi quatre demandes d'entreprises et comprendre ce qui est attendu.",
html=fiche(
duree="30 min",
objectif="choisir ton sujet de projet et comprendre exactement ce que tu devras livrer.",
intro="Fini Baobab Livraison : place à ton propre projet. Tu vas construire, seul, un module Odoo 20 pour une entreprise, de la demande jusqu'à la mise en production, comme un consultant technique. Les entreprises ci-dessous sont inventées, mais leurs demandes sont celles qu'on rencontre tous les jours.",
corps=[
("h", "Les quatre sujets"),
("tableau", ["Entreprise (fictive)", "Sa demande"], [
  ["<b>Pharmacie Teranga</b> (pharmacie de quartier)", "Suivre les lots de médicaments et leur date de péremption ; alerter 60 jours avant ; un bon de retour au grossiste en PDF ; un tableau des pertes par mois."],
  ["<b>École Les Manguiers</b> (école privée)", "Inscriptions des élèves par classe, frais de scolarité par trimestre, paiements partiels, relances automatiques ; les parents voient le solde de leurs enfants dans « Mon compte »."],
  ["<b>Cars du Fleuve</b> (transport interurbain)", "Trajets, cars et places ; réservation avec numéro de place ; billet PDF avec code ; une API pour que les guichets vérifient un billet ; le remplissage par trajet."],
  ["<b>Atelier Ndanane</b> (couture sur mesure)", "Commandes avec les mesures du client, étapes (coupe, couture, essayage, livré), acompte et solde, rappel au client par e-mail quand c'est prêt, planning des couturiers."],
]),
("p", "Tu peux proposer un autre sujet à ton tuteur, s'il a la même taille : 3 à 5 modèles, des statuts, au moins un rapport PDF, de la sécurité par rôle, une ouverture vers l'extérieur (portail, page publique ou API)."),
("h", "Ce que tu livres"),
("tableau", ["Pièce", "Contenu"], [
  ["Le dossier de cadrage", "les besoins reformulés, les modèles et leurs champs, les rôles, le découpage en tâches et l'estimation (fiche suivante)"],
  ["Le code", "un ou plusieurs modules Odoo 20 dans un dépôt Git propre (branches, demandes de fusion), avec des données de démonstration inventées"],
  ["Les tests", "au moins 15 tests (dont des HttpCase), lancés par GitHub Actions"],
  ["Le déploiement", "le module installé avec Docker et Nginx (sur un serveur ou sur ta machine), une sauvegarde automatique et un essai de restauration"],
  ["La documentation", "README (installation, tests), SECURITE.md, notes de version"],
  ["La soutenance", "20 minutes devant le jury (fiche « Soutenance »)"],
]),
("attention", "Aucune donnée réelle", "Même si tu connais une vraie pharmacie ou une vraie école, tu n'utilises <b>aucune</b> donnée réelle : noms, téléphones, élèves, patients. Tout est inventé. C'est aussi une exigence de la loi sur les données personnelles (Bloc 4)."),
],
exercice=[
("p", "Lis les quatre sujets, choisis-en un, et écris en une page : la demande reformulée avec tes mots, les 3 à 5 modèles que tu imagines (nom technique et rôle), les rôles des utilisateurs, et les trois questions que tu poserais au client avant de commencer. Envoie cette page à ton tuteur avant la première réunion."),
],
retenir=[
  "Un projet complet : cadrage, code, tests, déploiement, documentation, soutenance.",
  "3 à 5 modèles, des statuts, un PDF, des rôles, une ouverture vers l'extérieur.",
  "Uniquement des données inventées.",
  "Première étape : reformuler la demande et poser les bonnes questions.",
]),
quiz=[]),

# ---------------------------------------------------------------- 5.4.2
dict(code="5.4.2", id=2771, seq=42, minutes=60,
titre="Estimer et planifier : découper le travail, chiffrer en jours",
description="Découper le projet en petites tâches, estimer chacune en jours, et planifier avec une marge.",
html=fiche(
duree="1 h",
objectif="découper ton projet en tâches et l'estimer en jours, comme pour une vraie proposition à un client.",
intro="Un client demande toujours « Combien de temps ? Combien ça coûte ? ». Une estimation sérieuse ne se devine pas : elle se construit en découpant le travail en petites tâches qu'on sait chiffrer.",
corps=[
("h", "1. Découper"),
("p", "Pars des leçons des Blocs 2 à 5 : chaque grande partie devient un groupe de tâches. Une tâche dure entre une demi-journée et deux jours ; au-delà, redécoupe."),
("tableau", ["Groupe", "Exemples de tâches (Atelier Ndanane)"], [
  ["Modèles et logique (Bloc 2)", "modèle commande ; mesures ; étapes et boutons ; calcul du solde ; séquence ; contraintes"],
  ["Écrans et rapports (Bloc 3)", "vues commande ; kanban des étapes ; bon de commande PDF ; recherche « à livrer cette semaine »"],
  ["Intégrations et sécurité (Bloc 4)", "groupes couturier / gérant ; droits par fiche ; e-mail « votre tenue est prête » ; portail client"],
  ["Qualité et production (Bloc 5)", "tests ; GitHub Actions ; Docker + Nginx ; sauvegarde ; README"],
  ["Accompagnement", "démonstration au client ; corrections après essai ; formation de deux utilisateurs"],
]),
("h", "2. Estimer"),
("liste", [
  "Pour chaque tâche : une estimation en jours (0,5 ; 1 ; 1,5 ; 2).",
  "Ajoute <b>20 à 30 %</b> pour l'imprévu : un bogue d'Odoo 20, une demande mal comprise, une question au client qui tarde.",
  "Compte les tests et la documentation : ils prennent souvent un tiers du temps de développement.",
  "Garde ton estimation : à la fin, compare-la au temps réel. C'est ainsi qu'on apprend à estimer.",
]),
("h", "3. Planifier"),
("p", "Range les tâches par semaine, en commençant par ce qui fait le cœur du métier (les modèles et les statuts). Prévois une démonstration à mi-parcours : c'est là que le client corrige ses demandes, quand c'est encore facile."),
("astuce", "Le prix", "Le prix d'une prestation = jours estimés × prix d'une journée. Ne baisse jamais une estimation pour faire plaisir : retire plutôt des fonctions, en le disant clairement au client (« version 1 sans portail, portail en version 2 »)."),
],
exercice=[
("p", "Fais le tableau de tes tâches (groupe, tâche, jours), ajoute la marge, et place-les sur un planning semaine par semaine avec une démonstration à mi-parcours. Joins-le à ton dossier de cadrage et fais-le valider par ton tuteur à la première réunion."),
],
retenir=[
  "Des tâches d'une demi-journée à deux jours.",
  "Une marge de 20 à 30 %, tests et documentation compris.",
  "Le cœur du métier d'abord ; une démonstration à mi-parcours.",
  "Comparer l'estimation au temps réel à la fin.",
]),
quiz=[]),

# ---------------------------------------------------------------- 5.4.3
dict(code="5.4.3", id=2772, seq=43, minutes=60,
titre="Réalisation du projet, avec un point hebdomadaire avec le tuteur",
description="Avancer chaque semaine, montrer son travail au tuteur et noter les décisions.",
html=fiche(
duree="plusieurs semaines",
objectif="réaliser ton projet semaine après semaine, en montrant régulièrement ton avancement à ton tuteur.",
intro="Un projet ne réussit pas par un gros effort à la fin, mais par de petits pas réguliers. Chaque semaine, tu fais le point avec ton tuteur : il joue le client, le relecteur et le chef de projet.",
corps=[
("h", "Chaque semaine"),
("liste", [
  "Des <b>demandes de fusion</b> petites et relues (Bloc 5) : ton tuteur peut relire ton code au fil de l'eau.",
  "Les <b>tests</b> verts sur GitHub avant chaque fusion.",
  "Un <b>journal de projet</b> (un fichier JOURNAL.md dans ton dépôt) : ce qui est fait, ce qui bloque, les décisions prises et pourquoi.",
]),
("h", "Le point hebdomadaire (30 minutes)"),
("tableau", ["Moment", "Contenu"], [
  ["5 min", "démonstration de ce qui marche depuis la dernière fois, sur ta base de démonstration"],
  ["10 min", "relecture d'une demande de fusion choisie par le tuteur"],
  ["10 min", "les blocages et les questions ; les décisions à prendre"],
  ["5 min", "le plan de la semaine suivante ; comparaison avec ton estimation"],
]),
("h", "Quand tu bloques"),
("liste", [
  "Une erreur : relis le journal d'Odoo (Bloc 5), cherche la première ligne de ton module, refais l'essai dans le terminal d'Odoo.",
  "Un doute sur Odoo 20 : cherche dans le code d'Odoo (<code>grep -rn</code> dans <code>~/odoo/addons</code>) comment un module officiel fait la même chose.",
  "Au-delà d'une demi-journée bloqué : écris à ton tuteur avec le message d'erreur, ce que tu as essayé, et le lien vers ta branche.",
]),
("attention", "Le retard", "Si tu prends du retard sur ton planning, dis-le tôt et propose une solution : retirer une fonction secondaire, simplifier un écran. C'est exactement ce qu'un consultant fait avec un vrai client."),
],
exercice=[
("p", "Ouvre ton JOURNAL.md dès la première semaine. Avant chaque point hebdomadaire, mets-le à jour et prépare ta démonstration (5 minutes, sans improviser). Après le point, note les décisions prises dans le journal."),
],
retenir=[
  "Petits pas, petites demandes de fusion, tests verts.",
  "Un point de 30 minutes par semaine : démonstration, relecture, blocages, plan.",
  "Un JOURNAL.md des décisions.",
  "Un retard se dit tôt, avec une proposition.",
]),
quiz=[]),

# ---------------------------------------------------------------- 5.4.4
dict(code="5.4.4", id=2773, seq=44, minutes=60,
titre="Préparer la soutenance : démonstration, code, choix techniques",
description="Préparer 20 minutes claires : la démonstration, un extrait de code, tes choix techniques et ce que tu as appris.",
html=fiche(
duree="1 h",
objectif="préparer une soutenance claire, qui montre que ton module marche, qu'il est bien construit, et que tu sais expliquer tes choix.",
intro="Le jury ne lit pas tout ton code : il regarde comment tu présentes ton travail. Une soutenance se prépare comme une démonstration chez un client : un fil conducteur, pas de surprise, et des réponses aux questions qui viendront.",
corps=[
("h", "Le déroulé (20 minutes)"),
("tableau", ["Durée", "Partie", "Conseil"], [
  ["2 min", "Le client et sa demande", "une phrase sur l'entreprise, trois besoins principaux"],
  ["7 min", "Démonstration", "un scénario métier complet, sur une base de démonstration préparée (pas d'improvisation)"],
  ["5 min", "Sous le capot", "un extrait de code dont tu es fier, un choix technique expliqué (pourquoi un champ calculé stocké, pourquoi ce droit par fiche…), les tests"],
  ["3 min", "La mise en production", "Docker, sauvegarde, ce que tu surveilles ; la restauration essayée"],
  ["3 min", "Bilan", "estimation contre temps réel, ce que tu ferais autrement, la version 2"],
]),
("h", "Les questions qui reviennent"),
("liste", [
  "« Que se passe-t-il si deux personnes… ? » (doublons, droits)",
  "« Comment vous mettriez à jour ce module chez le client ? » (Bloc 5)",
  "« Pourquoi ce sudo() ici ? » (Bloc 4 : ton SECURITE.md)",
  "« Qu'est-ce qui change en Odoo 18 ? » (les encadrés « Selon ta version »)",
  "« Combien de temps pour ajouter… ? » (ton estimation)",
]),
("astuce", "Le plan B", "Prépare une copie de ta base de démonstration, et des captures d'écran des étapes clés : si le réseau ou la machine lâche, tu continues. Fais une répétition complète, chronométrée, la veille."),
],
exercice=[
("p", "Écris ton scénario de démonstration (étape par étape), choisis ton extrait de code et prépare tes réponses aux cinq questions ci-dessus. Fais une répétition chronométrée devant un camarade ou ton tuteur, et note ce qu'il n'a pas compris."),
],
retenir=[
  "20 minutes : demande, démonstration, code, production, bilan.",
  "Un scénario préparé sur une base de démonstration.",
  "Savoir expliquer chaque choix technique et chaque sudo().",
  "Un plan B et une répétition chronométrée.",
]),
quiz=[]),

# ---------------------------------------------------------------- 5.5.1
dict(code="5.5.1", id=2775, seq=51, minutes=20,
titre="Soutenance devant le jury (20 minutes)",
description="La soutenance finale du parcours : 20 minutes de présentation, 10 minutes de questions, et la grille d'évaluation.",
html=fiche(
duree="20 min + 10 min de questions",
titre_exercice="Le jour de la soutenance",
objectif="présenter ton projet devant le jury et montrer que tu es prêt à travailler comme consultant technique Odoo.",
intro="C'est l'aboutissement du parcours. Le jury est composé d'un formateur TAAGG et, si possible, d'un professionnel d'Odoo. Il évalue ton module, mais surtout ta façon de travailler et d'expliquer.",
corps=[
("h", "Ce que tu envoies avant (48 h)"),
("liste", [
  "Le lien de ton dépôt Git (public, ou partagé avec le jury).",
  "Ton dossier de cadrage, ton JOURNAL.md, ton README et ton SECURITE.md.",
  "Une capture de la dernière exécution verte de GitHub Actions.",
]),
("h", "La grille (sur 100)"),
("tableau", ["Critère", "Points"], [
  ["Le module répond à la demande du client (démonstration complète)", "20"],
  ["Qualité du code : modèles, logique, conformité Odoo 20 (droits ir.access, models.Constraint, OWL 3…)", "15"],
  ["Interface : vues claires, rapport PDF, portail ou page publique", "10"],
  ["Sécurité et données personnelles : droits par rôle, pas de sudo injustifié, aucune donnée réelle", "15"],
  ["Tests (au moins 15, dont HttpCase) et intégration continue", "10"],
  ["Déploiement : Docker, Nginx, sauvegarde et restauration essayées", "10"],
  ["Gestion de projet : estimation, journal, demandes de fusion relues", "10"],
  ["Présentation et réponses aux questions", "10"],
]),
("p", "Pour obtenir le parcours : au moins 60/100, et aucun critère à zéro."),
],
exercice=[
("liste", [
  "Arrive 15 minutes en avance, ta base de démonstration déjà ouverte.",
  "Respecte le temps : le jury t'arrêtera à 20 minutes.",
  "Pendant les questions, si tu ne sais pas, dis-le et explique comment tu chercherais : c'est aussi ce qu'on attend d'un consultant.",
]),
("astuce", "Après", "Le jury te donne ses remarques par écrit. Garde ton projet dans ton portfolio : c'est la meilleure preuve de ton niveau pour un employeur ou un client."),
],
retenir=[
  "Documents envoyés 48 h avant.",
  "Grille sur 100 : métier, code, interface, sécurité, tests, déploiement, gestion de projet, présentation.",
  "60/100 minimum, aucun critère à zéro.",
  "Ne pas savoir est permis ; savoir comment chercher est attendu.",
]),
quiz=[]),
]
