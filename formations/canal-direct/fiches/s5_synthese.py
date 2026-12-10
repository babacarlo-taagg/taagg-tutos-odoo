"""Bloc 7 — Section « Synthèse » : atelier et travail à rendre (sans le quiz final, gardé hors dépôt).

Générer : python3 fiches/s5_synthese.py <dossier>
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "outils"))
from fiche import page

PAGES = []

PAGES.append(dict(
 code="S.1", titre="Atelier — Ouvrir la caisse et la boutique des Délices de Maïmouna", remplace=2892,
 duree="environ 1 journée", completion_time=6.0,
 description="Exercice pratique du bloc : régler la caisse, la boutique en ligne et le site d'une pâtisserie dakaroise, puis jouer une vraie journée de vente sur ta base de formation.",
 objectif="tout assembler : régler la caisse, la boutique en ligne et le site d'une pâtisserie, puis jouer une journée de vente du matin au soir.",
 intro="Lundi, Maïmouna ouvre en même temps son comptoir de la Médina et sa boutique en ligne. Tu as vu chaque morceau dans les fiches du bloc. Aujourd'hui, tu fais tout, dans l'ordre, comme chez un vrai client.",
 corps=[
  ("h", "Avant de commencer"),
  ("liste", ["une base Odoo 19 <b>de formation</b> (un essai gratuit d'Odoo, ou la base donnée par ton formateur) ;",
             "les applications Point de Vente, Site Web, eCommerce, Inventaire et Facturation installées ;",
             "le tableau des produits de la fiche 1.2 sous la main."]),
  ("attention", "Jamais sur une vraie base", "Tout se fait sur ta base de formation. Les clients sont inventés : pas de vrai nom, pas de vrai numéro de téléphone."),
  ("h", "Partie 1 — Régler la caisse (matin)"),
  ("tableau", ["À faire", "Fiche d'appui"],
   [["Créer le point de vente « Comptoir Médina »", "1.2"],
    ["Modes de paiement : Espèces, Wave, Orange Money, reliés aux journaux Espèces Comptoir, Wave Comptoir et Orange Money Comptoir", "1.2 ; 1.8"],
    ["Connexion des employés (Awa et Fatou) ; remises réservées à la gérante ; écart maximum autorisé de 1 000 F", "1.2 ; 1.5"],
    ["8 produits du comptoir, rangés en 3 catégories, prix TTC avec la TVA de 18 % comprise", "1.2"],
    ["Les jus en bouteille suivis en stock : 24 jus de bissap au départ", "1.10"],
    ["Un programme de fidélité simple : 1 point par achat, 10 points = 1 croissant offert", "1.9"]]),
  ("h", "Partie 2 — Une journée de caisse"),
  ("etapes", ["Ouvre la session avec un fond de caisse de 25 000 F.",
              "Enregistre 8 ventes, dont : un paiement partagé espèces + Wave ; une facture pour une entreprise cliente (inventée) ; une remise de 10 % sur une ligne ; une vente à une cliente fidèle.",
              "Enregistre une sortie d'espèces de 2 000 F pour acheter des sachets.",
              "Fais un remboursement à partir de la vente d'origine.",
              "Garde la session ouverte : tu la fermeras ce soir."]),
  ("h", "Partie 3 — La boutique en ligne (après-midi)"),
  ("tableau", ["À faire", "Fiche d'appui"],
   [["Publier le fraisier (6 parts à 18 000 F, 10 parts à 25 000 F), le thiakry en pot et le coffret de 6 jus à 2 700 F", "2.3 ; 4.1"],
    ["Rupture de stock : bloquer la vente des jus ; continuer pour les gâteaux faits à la commande", "2.2"],
    ["Livraison : retrait à la boutique gratuit, Dakar centre 1 000 F (gratuite dès 20 000 F), périphérie 2 000 F, banlieue 3 000 F", "2.5"],
    ["Paiement : Wave avec la référence de la commande, relié au journal Wave Boutique ; paiement à la livraison pour Dakar centre seulement", "2.4 ; 2.5"],
    ["Passer 2 commandes en invité : une en retrait, une livrée à Dakar centre et payée à la livraison", "2.3"],
    ["Suivre chaque commande jusqu'à la facture et au paiement", "2.6"]]),
  ("h", "Partie 4 — Le site"),
  ("liste", ["une page d'accueil claire, avec un bouton vers la boutique (fiche 3.1) ;",
             "les pages « Qui sommes-nous » et « Contact », avec horaires et adresse inventée (fiche 3.2) ;",
             "le formulaire de contact qui crée une piste dans le CRM : envoie-toi un message pour vérifier (fiche 3.4) ;",
             "le titre et la description de la page d'accueil pour Google (fiche 3.3) ;",
             "le tout regardé sur un téléphone, avec des photos légères (fiche 3.5)."]),
  ("h", "Partie 5 — Le soir"),
  ("etapes", ["Ferme la session de caisse avec un écart <b>volontaire</b> de −500 F, et explique-le dans la note de fermeture (fiche 1.5).",
              "Saisis un relevé Wave inventé dans le journal Wave Comptoir, rapproche-le de l'encaissement de la caisse, et passe les frais de l'opérateur en charge (fiche 1.8).",
              "Ouvre le rapport des sessions et l'analyse des commandes ; enregistre 2 vues dans tes favoris (fiche 1.7).",
              "Vérifie dans Inventaire que le stock des jus a bien baissé après les ventes du comptoir (fiches 1.10 et 4.1)."]),
  ("astuce", "Vérifie-toi avant de dire « fini »", "La session est fermée et son écart est celui que tu as prévu. Plus rien n'attend d'être rapproché dans Wave Comptoir. Les 2 commandes en ligne sont facturées. Le message du formulaire est dans le CRM. Le site s'affiche bien sur un téléphone."),
  ("attention", "Si tu bloques", "Relis la fiche d'appui indiquée dans le tableau. Si le problème reste, note-le : on le règle ensemble pendant l'atelier de fin de bloc."),
  ("renvoi", "Ce que tu as réglé ici sert de base au travail à rendre, juste après."),
 ],
 retenir=["On règle d'abord, on vend ensuite, on contrôle le soir.",
          "Une seule fiche produit et un seul stock pour la caisse et la boutique.",
          "Chaque argent dans son journal : Comptoir pour la caisse, Boutique pour le site.",
          "On travaille toujours sur une base de formation, jamais sur celle d'un vrai client."]))

PAGES.append(dict(
 code="S.2", titre="Travail à rendre : le dossier de démarrage des Délices de Maïmouna", remplace=None,
 duree="environ 4 h", completion_time=4.0,
 description="Le travail noté du Bloc 7 : un dossier de démarrage (caisse, boutique, site) avec captures d'écran de ta base de formation, et une réponse écrite au client. Noté sur 20.",
 objectif="montrer que tu sais régler le canal direct d'un commerce et expliquer tes choix au client, par écrit.",
 intro="Après l'atelier, Maïmouna te demande un dossier qu'elle pourra garder : ce qui est réglé, comment s'en servir chaque soir, et une réponse claire à sa grande question sur Wave.",
 corps=[
  ("h", "Ce que contient ton dossier"),
  ("tableau", ["Partie", "Ce qu'on attend"],
   [["1. La caisse", "Le point de vente, ses modes de paiement et leurs journaux, la connexion des employés, l'écart maximum. Une capture d'écran pour chaque réglage, avec une phrase qui dit pourquoi."],
    ["2. La boutique en ligne", "Les produits publiés, le réglage de rupture de stock, les méthodes de livraison avec leurs prix, les paiements proposés. Captures et explications."],
    ["3. Le site", "Les pages, le formulaire qui arrive dans le CRM, une capture du site sur téléphone."],
    ["4. La routine du soir", "Une demi-page pour Maïmouna : où regarder, quels chiffres, quels signaux d'alerte."],
    ["5. La réponse au client", "Ta réponse écrite à la demande ci-dessous."],
    ["6. Avant l'ouverture", "Ta liste de vérification, adaptée à la pâtisserie, et qui décide d'ouvrir."]]),
  ("h", "La demande de Maïmouna (partie 5)"),
  ("exemple", "le message reçu", "« Je veux que les paiements Wave se valident tout seuls, à la caisse comme sur le site. Et j'aimerais un écran dans la cuisine pour voir les commandes. Odoo fait tout ça ? »"),
  ("p", "Réponds en une page, avec le vouvoiement, comme à une vraie cliente. Pour chaque besoin, dis si c'est dans Odoo standard, dans l'édition Enterprise, avec un module en plus, ou pas du tout, et propose une solution pour démarrer (fiches 1.8, 2.4 et 4.2)."),
  ("attention", "Captures d'écran", "Uniquement sur ta base de formation. Aucun vrai nom de client, aucun vrai numéro de téléphone, aucun mot de passe visible. Si une capture en montre, refais-la."),
  ("h", "Comment tu seras évalué (sur 20)"),
  ("tableau", ["Critère", "Points"],
   [["La caisse : réglages justes, un journal par mode de paiement, choix expliqués", "4"],
    ["La boutique : livraison, paiements et rupture de stock cohérents avec la pâtisserie", "4"],
    ["Le site : pages utiles, formulaire relié au CRM, lisible sur téléphone", "3"],
    ["La routine du soir : simple, utilisable par Maïmouna seule", "2"],
    ["La réponse au client : honnête, précise (standard, Enterprise, module, hébergement), avec une solution pour démarrer", "4"],
    ["La liste avant l'ouverture : adaptée, et le client décide", "2"],
    ["Présentation : clair, captures lisibles, aucune donnée réelle", "1"]]),
  ("h", "Comment rendre ton travail"),
  ("liste", ["un seul fichier PDF, 8 pages au plus ;",
             "envoie-le à ton formateur <b>avant l'atelier de fin de Bloc 7</b>, par le moyen qu'il t'a indiqué ;",
             "la correction se fait pendant l'atelier : prépare-toi à montrer ta base en direct."]),
  ("astuce", "Avant d'envoyer", "Relis ton dossier comme si tu étais Maïmouna : comprend-elle chaque phrase sans toi ? Si un mot technique reste, explique-le ou remplace-le."),
 ],
 retenir=["Six parties : caisse, boutique, site, routine du soir, réponse au client, liste d'ouverture.",
          "Chaque réglage montré par une capture de ta base de formation, et expliqué.",
          "Au client, on dit toujours si c'est standard, Enterprise, un module en plus, ou pas possible.",
          "Le PDF part avant l'atelier de fin de Bloc 7."]))


if __name__ == "__main__":
    sortie = pathlib.Path(sys.argv[1]); sortie.mkdir(parents=True, exist_ok=True)
    for p in PAGES:
        html = page(p["objectif"], p["intro"], p["corps"], p["retenir"], p["duree"])
        (sortie / f'{p["code"]}.html').write_text(html, encoding="utf-8")
        print(p["code"], len(html), p["titre"])
