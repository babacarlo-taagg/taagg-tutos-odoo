"""Bloc 5 — Section « Travailler proprement » (section 2758, cours 212).
Vérifié le 28/11/2026 : ruff 0.17 et pylint-odoo 10.0 lancés sur le module (sorties recopiées), tâche d'intégration
continue rejouée à l'identique avec Docker (image odoo:20 + postgres:16 : 17 tests, code de sortie 0 ; un test cassé :
code 1), parcours d'écran (tour) lancé avec Chromium (réussi, puis volontairement cassé). Le fichier GitHub Actions
lui-même n'a pas pu être lancé sur GitHub depuis l'environnement de rédaction : à essayer sur un dépôt de test."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "outils"))
from fiche import fiche

V, F = True, False

WORKFLOW = """name: Qualité

on: [push, pull_request]

jobs:
  style:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install ruff
      - run: ruff check .

  tests:
    runs-on: ubuntu-latest
    container:
      image: odoo:20
      options: --user root
    services:
      db:
        image: postgres:16
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo
          POSTGRES_DB: postgres
    steps:
      - uses: actions/checkout@v4
      - name: Lancer les tests du module
        run: >
          odoo --addons-path=$GITHUB_WORKSPACE -d test
          --db_host db --db_user odoo --db_password odoo
          -i baobab_livraison --test-tags /baobab_livraison
          --stop-after-init --with-demo"""

TOUR = """import { registry } from "@web/core/registry";

// Parcours : un responsable crée une course à l'écran et vérifie sa référence et son prix.
registry.category("web_tour.tours").add("baobab_creer_course", {
    steps: () => [
        { content: "Créer une nouvelle course", trigger: ".o_list_button_add", run: "click" },
        { content: "Choisir le client", trigger: "div[name=client_id] input", run: "edit Awa Diop" },
        { content: "Valider le client proposé", trigger: ".o-autocomplete--dropdown-item:contains(Awa Diop)", run: "click" },
        { content: "Choisir la zone", trigger: "div[name=zone_id] input", run: "edit Rufisque" },
        { content: "Valider la zone proposée", trigger: ".o-autocomplete--dropdown-item:contains(Rufisque)", run: "click" },
        { content: "Le prix s'affiche avant d'enregistrer", trigger: "div[name=prix]:contains(3)" },
        { content: "Enregistrer", trigger: ".o_form_button_save", run: "click" },
        { content: "La référence BL/ est attribuée", trigger: ".oe_title:contains(BL/)" },
    ],
});"""

LECONS = [
# ---------------------------------------------------------------- 5.1.1
dict(code="5.1.1", id=2951, seq=11, minutes=10,
titre="Développement, test, production : trois bases, trois règles",
description="Ne jamais essayer sur la base du client : le rôle de chaque base et comment passer de l'une à l'autre.",
html=fiche(
objectif="organiser ton travail autour de trois bases séparées, pour ne jamais essayer quoi que ce soit sur la base où travaille le client.",
intro="La base de Baobab contient chaque jour des courses, des paiements, des clients. Un essai raté dessus, et c'est l'activité de l'entreprise qui s'arrête. La règle d'or des consultants : <b>trois bases, trois usages</b>.",
corps=[
("tableau", ["Base", "Pour…", "Données", "Règles"], [
  ["<b>Développement</b> (ta machine)", "écrire et essayer le code", "inventées (données de démonstration)", "tu casses, tu recrées ; jamais de vraies données"],
  ["<b>Test / préproduction</b>", "faire valider par le client avant la mise en production", "<b>copie neutralisée</b> de la production", "pas d'e-mails, pas d'actions planifiées, pas de vrais paiements"],
  ["<b>Production</b>", "le travail réel de l'entreprise", "réelles", "on n'y installe que ce qui a été validé en préproduction, après une sauvegarde"],
]),
("h", "Fabriquer la base de préproduction"),
("code", """docker compose run --rm -T odoo odoo db duplicate -n baobab baobab_preprod
docker compose run --rm -T odoo odoo -d baobab_preprod -u baobab_livraison --stop-after-init --no-http""", "Sur le serveur (Docker, voir 5.2.3) : copie neutralisée, puis mise à jour du module sur la copie"),
("p", "Vérifié sur Odoo 20 : <code>odoo db duplicate</code> copie la base <b>et</b> ses fichiers joints ; l'option <code>-n</code> la neutralise aussitôt (e-mails coupés, actions planifiées arrêtées). La mise à jour du module sur la copie a pris 4,5 secondes : si elle échoue, la production n'a rien vu."),
("h", "Le circuit d'un changement"),
("liste", [
  "1. Développement : code + tests verts sur ta machine.",
  "2. Git : branche, demande de fusion, relecture (leçon suivante), tests automatiques.",
  "3. Préproduction : mise à jour sur une copie fraîche, essai par le client.",
  "4. Production : sauvegarde, mise à jour, vérification (leçon 5.2.6).",
]),
("attention", "Les filtres de base", "Sur un serveur qui porte plusieurs bases, <code>dbfilter</code> dans la configuration décide quelle base répond. Avec <code>dbfilter = ^baobab$</code>, la copie <code>baobab_preprod</code> n'est <b>pas</b> visible sur l'adresse de production : il lui faut sa propre adresse (un autre nom de domaine, ou un autre Odoo)."),
("version", "Sur Odoo.sh, ce circuit est intégré : chaque branche « Staging » reçoit automatiquement une copie neutralisée de la production (leçon 5.2.2). Sur Odoo Online, pas de base de test à toi : on teste sur une base d'essai séparée."),
],
exercice=[
("p", "Sur ta machine, crée trois bases : <code>baobab_dev</code> (démonstration), <code>baobab_prod</code> (une « fausse production » avec quelques courses à toi), et une copie neutralisée <code>baobab_preprod</code> de la production avec <code>odoo-bin db duplicate -n</code>. Vérifie dans la copie : Paramètres › Technique › Actions planifiées, sont-elles actives ?"),
],
retenir=[
  "Développement (inventé) · préproduction (copie neutralisée) · production (réel).",
  "<code>odoo db duplicate -n source copie</code> : copie base + fichiers, neutralisée.",
  "Jamais d'essai sur la production ; toujours une sauvegarde avant d'y toucher.",
  "<code>dbfilter</code> décide quelle base répond sur une adresse.",
]),
quiz=[
("Où le client valide-t-il une nouvelle version du module ?", [
  ("Sur une copie neutralisée de la production (préproduction)", V, "Oui."),
  ("Directement en production", F, "Jamais sans validation."),
  ("Sur ta base de développement", F, "Elle ne contient pas ses vraies situations."),
]),
("Que fait l'option -n de odoo db duplicate ?", [
  ("Elle neutralise la copie : e-mails coupés, actions planifiées arrêtées", V, "Oui (vérifié sur Odoo 20)."),
  ("Elle copie sans les fichiers joints", F, "Non : c'est --no-filestore pour dump."),
  ("Elle copie seulement les noms des tables", F, "Non."),
]),
("Pourquoi neutraliser une copie de la production ?", [
  ("Pour qu'elle n'envoie pas de vrais e-mails ni ne lance de vraies tâches", V, "Oui."),
  ("Pour la rendre plus rapide", F, "Non."),
  ("Pour supprimer les données personnelles", F, "Non : elles y sont toujours, d'où la prudence."),
]),
]),

# ---------------------------------------------------------------- 5.1.2
dict(code="5.1.2", id=2759, seq=12, minutes=10,
titre="Les règles d'une équipe : branches, demandes de fusion, relecture",
description="Travailler à plusieurs sur un module : une branche par sujet, une demande de fusion, une relecture avant de fusionner.",
html=fiche(
objectif="travailler à plusieurs sur le même module sans se marcher dessus, grâce aux branches, aux demandes de fusion et à la relecture.",
intro="Au Bloc 1, tu as appris Git seul. En entreprise, Aminata corrige un bogue pendant que tu ajoutes le paiement mobile. Sans règles, l'un écrase le travail de l'autre. Voici les règles qu'on retrouve dans presque toutes les équipes Odoo.",
corps=[
("h", "Les branches"),
("tableau", ["Branche", "Contenu", "Qui y écrit"], [
  ["<code>main</code> (ou <code>20.0</code>)", "le code qui part en production", "personne directement : seulement par fusion validée"],
  ["<code>20.0-paiement-mobile</code>", "un sujet : une fonction, un bogue", "la personne qui travaille dessus"],
]),
("p", "Beaucoup d'équipes Odoo nomment la branche principale comme la version (<code>20.0</code>) et préfixent les branches de travail : <code>20.0-…</code>. Quand le client passera en Odoo 21, une branche <code>21.0</code> naîtra à côté."),
("h", "La demande de fusion (pull request)"),
("code", """git switch -c 20.0-annulation-responsable
# … code, tests …
git add baobab_livraison/models/course.py baobab_livraison/tests/test_securite.py
git commit -m "Annulation réservée aux responsables, vérifiée dans la méthode"
git push -u origin 20.0-annulation-responsable""", "Terminal"),
("p", "Puis sur GitHub : <b>Compare &amp; pull request</b>. La demande décrit <b>quoi</b> (le changement), <b>pourquoi</b> (la demande du client, le bogue), <b>comment tester</b>. Les tests automatiques se lancent (leçon suivante)."),
("h", "La relecture"),
("liste", [
  "Un collègue lit le code <b>avant</b> la fusion : il cherche les erreurs, les failles (Bloc 4), les oublis de tests.",
  "Il commente ligne par ligne ; tu corriges dans la même branche (nouveaux commits) ; il approuve.",
  "On fusionne seulement si : relecture approuvée <b>et</b> tests automatiques verts. GitHub peut l'imposer (« branch protection »).",
]),
("astuce", "Ce que le relecteur regarde en premier", "Les <code>sudo()</code>, les <code>cr.execute</code>, les <code>csrf=False</code> ; les nouveaux champs (faut-il un script de migration ?) ; la version du manifeste ; les droits des nouveaux modèles ; les tests. Petite demande = relecture rapide et sérieuse : garde tes demandes courtes (une seule chose à la fois)."),
],
exercice=[
("p", "Avec un camarade (ou avec toi-même sur deux branches) : chacun crée une branche depuis <code>main</code>, modifie un fichier différent du module, ouvre une demande de fusion. Relisez-vous mutuellement, laissez au moins un commentaire utile, corrigez, approuvez, fusionnez. Puis faites exprès de modifier la même ligne dans deux branches et résolvez le conflit."),
],
retenir=[
  "Une branche par sujet ; <code>main</code> (ou <code>20.0</code>) ne reçoit que des fusions validées.",
  "Une demande de fusion dit quoi, pourquoi, comment tester.",
  "Fusion = relecture approuvée + tests verts.",
  "Petites demandes, relues sérieusement.",
]),
quiz=[
("Quand peut-on fusionner une demande dans main ?", [
  ("Quand la relecture est approuvée et les tests automatiques sont verts", V, "Oui."),
  ("Dès que le code est poussé", F, "Non."),
  ("Quand le développeur est sûr de lui", F, "La relecture et les tests ne se remplacent pas par la confiance."),
]),
("Que doit contenir la description d'une demande de fusion ?", [
  ("Quoi, pourquoi, et comment tester", V, "Oui."),
  ("Seulement le nom du développeur", F, "Non."),
  ("Le mot de passe de la base de test", F, "Jamais de secret dans une demande."),
]),
("Pourquoi préférer de petites demandes de fusion ?", [
  ("Elles se relisent vite et sérieusement, et se défont facilement", V, "Oui."),
  ("Parce que GitHub limite la taille", F, "Non."),
  ("Elles ne sont pas testées", F, "Elles le sont, comme les autres."),
]),
]),

# ---------------------------------------------------------------- 5.1.3
dict(code="5.1.3", id=2760, seq=13, minutes=10,
titre="La qualité automatique : style, vérificateurs, tests à chaque envoi",
description="ruff, pylint-odoo et GitHub Actions : vérifier le style et lancer les tests à chaque envoi.",
html=fiche(
objectif="faire vérifier automatiquement le style et lancer les tests à chaque envoi sur GitHub.",
intro="Les relecteurs sont humains : ils oublient. Les machines, elles, vérifient la même chose à chaque fois. On confie aux machines le style et les tests, et aux humains la logique.",
corps=[
("h", "1. Les vérificateurs de style"),
("code", """line-length = 120
[lint]
select = ["E", "F", "W", "B"]
[lint.per-file-ignores]
"__init__.py" = ["F401"]          # dans Odoo, __init__.py importe pour charger les fichiers
"__manifest__.py" = ["B018"]      # le manifeste est un dictionnaire seul : c'est normal""", "ruff.toml à la racine du dépôt"),
("p", "Sans ce réglage, <code>ruff check</code> trouvait 16 « erreurs » dans notre module, presque toutes normales pour Odoo (les imports de <code>__init__.py</code>). Avec : <code>All checks passed!</code>. Un vérificateur se règle pour ton projet."),
("code", """pylint --load-plugins=pylint_odoo --disable=all --enable=odoolint \\
       --disable=manifest-required-author,missing-readme,no-wizard-in-models baobab_livraison
baobab_livraison/models/course.py:17:16: W8113: The attribute string is redundant. String parameter equal to name of variable (attribute-string-redundant)
…
Your code has been rated at 9.78/10""", "pylint-odoo : les règles propres à Odoo (sortie réelle)"),
("p", "<code>pylint-odoo</code> est publié par l'OCA (Odoo Community Association). Certaines règles visent les modules de l'OCA (auteur « OCA », fichier README.rst) : on les désactive pour un module privé. Les autres sont utiles : ici, <code>string=\"Client\"</code> sur <code>client_id</code> est inutile, Odoo le devine."),
("h", "2. Les tests à chaque envoi (GitHub Actions)"),
("code", WORKFLOW, ".github/workflows/qualite.yml"),
("liste", [
  "<b>style</b> : une machine Ubuntu installe ruff et vérifie.",
  "<b>tests</b> : la machine démarre l'image officielle <code>odoo:20</code> et une base PostgreSQL, puis lance les tests du module.",
  "GitHub affiche une coche verte ou une croix rouge sur la demande de fusion : Odoo renvoie le code 0 si tous les tests passent, 1 sinon (vérifié avec un test volontairement faux).",
]),
("p", "La commande des tests a été rejouée à l'identique avec Docker (image <code>odoo:20</code>, base <code>postgres:16</code>) : <code>0 failed, 0 error(s) of 17 tests</code>, code de sortie 0."),
("attention", "Un test sauté compte comme réussi", "Dans l'image <code>odoo:20</code>, il manque le navigateur et le paquet <code>websocket-client</code> : les parcours d'écran (leçon suivante) sont <b>sautés</b>, sans erreur (« skipped … websocket-client module is not installed »). Lis la ligne <code>skipped</code> dans le journal, ou installe ces outils dans la tâche, avant de croire que tout est testé."),
],
exercice=[
("p", "Ajoute <code>ruff.toml</code> et <code>.github/workflows/qualite.yml</code> à ton dépôt, pousse sur une branche et ouvre une demande de fusion : les deux tâches doivent passer au vert. Casse ensuite un test, pousse : la croix rouge apparaît. Lis le journal de la tâche sur GitHub et retrouve la ligne <code>FAIL:</code>."),
],
retenir=[
  "Vérificateurs : <code>ruff</code> (style Python), <code>pylint-odoo</code> (règles d'Odoo), à régler pour ton projet.",
  "GitHub Actions : style + tests dans l'image <code>odoo:20</code> avec une base PostgreSQL.",
  "Odoo renvoie 0 si tout est vert, 1 sinon : c'est ce qui colore la demande de fusion.",
  "Un test sauté ne prouve rien : lis les <code>skipped</code>.",
]),
quiz=[
("Comment GitHub sait-il que les tests ont échoué ?", [
  ("Odoo termine avec le code de sortie 1 au lieu de 0", V, "Oui (vérifié)."),
  ("Il lit le mot FAIL dans le journal", F, "Non : c'est le code de sortie qui compte."),
  ("Il ne le sait pas", F, "Si."),
]),
("ruff signale F401 sur chaque __init__.py d'un module Odoo. Que faire ?", [
  ("Ignorer F401 pour __init__.py dans la configuration : ces imports sont normaux dans Odoo", V, "Oui."),
  ("Supprimer les imports", F, "Le module ne chargerait plus ses fichiers."),
  ("Ne plus utiliser de vérificateur", F, "Non : on le règle."),
]),
("Le journal de la tâche dit « skipped … websocket-client module is not installed ». Conséquence ?", [
  ("Le parcours d'écran n'a pas été testé, même si tout est vert", V, "Oui."),
  ("Le test a échoué", F, "Non : il est sauté, ce qui est pire, car on ne le voit pas."),
  ("Aucune", F, "Si : une partie n'est pas testée."),
]),
]),

# ---------------------------------------------------------------- 5.1.4
dict(code="5.1.4", id=2953, seq=14, minutes=10,
titre="Aller plus loin dans les tests",
description="Tester une adresse web avec HttpCase et un parcours d'écran complet avec un tour.",
html=fiche(
objectif="tester ce que voit l'utilisateur : une adresse web (HttpCase) et un parcours d'écran complet (tour).",
intro="Au Bloc 2, tes tests appelaient des méthodes Python. Mais un bogue peut se cacher dans une vue, un widget, une adresse web. Odoo sait aussi tester cela.",
corps=[
("h", "1. Tester une adresse web : HttpCase"),
("code", """from odoo.tests import HttpCase, tagged


@tagged("post_install", "-at_install")
class TestSite(HttpCase):

    def test_suivi_public(self):
        page = self.url_open(f"/suivre-mon-colis?reference={self.course.name}")
        self.assertEqual(page.status_code, 200)
        self.assertIn(self.course.name, page.text)
        self.assertNotIn("Client portail", page.text)   # le nom du client n'est jamais affiché""", "Tests du Bloc 3"),
("p", "<code>HttpCase</code> démarre un vrai serveur Odoo pendant le test. <code>self.url_open</code> fait une requête comme un navigateur ; <code>self.authenticate(login, mot_de_passe)</code> se connecte ; <code>self.opener.post(…)</code> envoie un POST (pour l'API des livreurs)."),
("h", "2. Tester un parcours d'écran : un tour"),
("code", TOUR, "baobab_livraison/static/tests/tours/creer_course_tour.js (déclaré dans web.assets_tests du manifeste)"),
("code", """class TestParcours(HttpCase):

    def test_creer_course_a_l_ecran(self):
        self.start_tour("/odoo/action-baobab_livraison.action_baobab_course", "baobab_creer_course", login="admin")
        course = self.env["baobab.course"].search([], order="id desc", limit=1)
        self.assertTrue(course.name.startswith("BL/"))
        self.assertEqual(course.zone_id.name, "Rufisque")""", "tests/test_parcours.py"),
("p", "Un vrai navigateur (Chrome ou Chromium) clique comme un utilisateur. Chaque étape attend son <code>trigger</code> (un élément de la page) puis fait son <code>run</code> (<code>click</code>, <code>edit texte</code>). Résultats réels : parcours juste → <code>tour succeeded</code> ; zone inexistante → <code>FAILED: [6/8] Tour baobab_creer_course → Step Le prix s'affiche avant d'enregistrer</code>."),
("attention", "Les trois pièges vérifiés", "1) Sans le paquet Python <code>websocket-client</code>, le tour est <b>sauté</b> en silence. 2) Sans Chrome ou Chromium dans le chemin, même chose (variable <code>ODOO_BROWSER_BIN</code> pour indiquer un navigateur). 3) Avec <code>--no-http</code>, les HttpCase échouent (<code>ConnectionRefusedError</code>) : il faut le serveur web pour tester le web. Et sur un serveur à plusieurs bases, ajoute <code>--db-filter</code> sur la base de test."),
("version", "Cette écriture est vérifiée sur Odoo 20. La façon d'écrire les tours a souvent changé d'une version à l'autre : pour un client en Odoo 17 ou 18, prends modèle sur un tour du module <code>sale</code> de <b>sa</b> version (<code>addons/sale/static/tests/tours/</code>)."),
],
exercice=[
("p", "Ajoute le tour et son test. Installe <code>websocket-client</code> dans ton environnement, lance <code>--test-tags /baobab_livraison:TestParcours</code> : cherche <code>tour succeeded</code>. Ajoute ensuite deux étapes : cliquer sur « Démarrer » et vérifier que l'erreur « Choisis un livreur… » s'affiche."),
],
retenir=[
  "<code>HttpCase</code> : un vrai serveur ; <code>url_open</code>, <code>authenticate</code>, <code>opener.post</code>.",
  "Un tour = des étapes <code>trigger</code> + <code>run</code>, lancé par <code>start_tour</code>.",
  "Il faut un navigateur et <code>websocket-client</code>, sinon le tour est sauté.",
  "Pas de <code>--no-http</code> quand on teste le web.",
]),
quiz=[
("Comment tester qu'une page publique n'affiche pas le nom du client ?", [
  ("HttpCase : url_open puis assertNotIn sur page.text", V, "Oui."),
  ("TransactionCase : search sur les courses", F, "Ça ne teste pas la page."),
  ("À la main, une fois", F, "Un test automatique le revérifie à chaque envoi."),
]),
("Dans une étape de tour, à quoi sert trigger ?", [
  ("À attendre l'élément de la page sur lequel agir ou qu'on vérifie", V, "Oui."),
  ("À lancer le serveur", F, "Non."),
  ("À choisir le navigateur", F, "Non."),
]),
("Tes HttpCase échouent avec ConnectionRefusedError. Cause probable ?", [
  ("Odoo a été lancé avec --no-http", V, "Oui (vérifié) : les tests web ont besoin du serveur web."),
  ("Une erreur dans le modèle", F, "Ce serait une autre erreur."),
  ("La base n'a pas de démonstration", F, "Non."),
]),
]),
]
