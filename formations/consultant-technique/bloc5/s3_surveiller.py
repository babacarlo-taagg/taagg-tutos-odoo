"""Bloc 5 — Section « Surveiller » (section 2767, cours 212).
Vérifié le 28/11/2026 : lignes de journal réelles de l'installation Docker (format lu dans odoo/http/server_log.py
d'Odoo 20), mesure avant/après index sur 200 000 courses (EXPLAIN ANALYZE recopié), contrôle de santé Docker
(« healthy ») et script d'alerte essayé avec Odoo arrêté."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "outils"))
from fiche import fiche

V, F = True, False

SURVEILLER = """#!/bin/bash
# Toutes les 5 minutes (cron) : Odoo répond-il ? Reste-t-il de la place sur le disque ?
ADRESSE="http://127.0.0.1:8069/web/health"
SEUIL_DISQUE=85
alerte() { echo "$(date '+%F %T') ALERTE : $1"; }   # à remplacer par un envoi d'e-mail ou de SMS
if ! curl -fs --max-time 10 "$ADRESSE" > /dev/null; then
    alerte "Odoo ne répond pas sur $ADRESSE"
fi
UTILISE=$(df --output=pcent / | tail -1 | tr -dc '0-9')
if [ "$UTILISE" -ge "$SEUIL_DISQUE" ]; then
    alerte "disque plein à ${UTILISE} %"
fi
DERNIERE=$(find sauvegardes -name 'baobab-*.zip' -mtime -1 | wc -l)
if [ "$DERNIERE" -eq 0 ]; then
    alerte "aucune sauvegarde depuis plus de 24 h"
fi"""

LECONS = [
# ---------------------------------------------------------------- 5.3.1
dict(code="5.3.1", id=2768, seq=31, minutes=10,
titre="Les journaux, les lenteurs et les erreurs : trouver la cause",
description="Lire les journaux de production d'Odoo : les requêtes, leur durée, les erreurs.",
html=fiche(
objectif="lire les journaux d'Odoo en production pour comprendre une erreur ou une lenteur signalée par un utilisateur.",
intro="« Ça plante quand je clique sur Livrer », « La liste est lente le matin ». Avant de toucher au code, on regarde ce qu'Odoo a écrit dans son journal au même moment. La réponse y est presque toujours.",
corps=[
("h", "Où sont les journaux"),
("code", """docker compose logs -f --tail 100 odoo        # suivre en direct
docker compose logs odoo | grep -e ERROR -e WARNING | tail -20""", "Installation Docker (leçon 5.2.3)"),
("p", "Sur un serveur sans Docker, l'option <code>logfile</code> de la configuration dit dans quel fichier Odoo écrit (souvent <code>/var/log/odoo/</code>)."),
("h", "Lire une ligne de requête"),
("code", """2026-11-28 11:58:26,912 12 INFO baobab odoo.http.server: 127.0.0.1 S/0tUo58h5 - [28/Nov/2026 11:58:26] "GET /suivre-mon-colis HTTP/1.0" 200 19150 104 0.067 0.555 rw""", "Ligne réelle"),
("tableau", ["Morceau", "Sens"], [
  ["<code>12</code>", "le numéro du processus (worker) qui a répondu"],
  ["<code>baobab</code>", "la base"],
  ["<code>GET /suivre-mon-colis</code>", "l'adresse demandée"],
  ["<code>200</code>", "le code de réponse (500 = erreur du serveur)"],
  ["<code>19150</code>", "la taille de la réponse (octets)"],
  ["<code>104</code>", "le <b>nombre de requêtes SQL</b> (Odoo le colore en jaune au-delà de 100, en rouge au-delà de 1 000)"],
  ["<code>0.067</code>", "le temps passé dans PostgreSQL (secondes)"],
  ["<code>0.555</code>", "le reste du temps (Python, rendu)"],
]),
("p", "Pour une lenteur : beaucoup de requêtes SQL → un calcul fait fiche par fiche dans une boucle ; beaucoup de temps SQL → il manque peut-être un index (leçon suivante) ; beaucoup de « reste » → un calcul Python lourd."),
("h", "Lire une erreur"),
("liste", [
  "Cherche la ligne <code>ERROR</code> à l'heure indiquée par l'utilisateur, puis la <b>dernière</b> ligne de la trace : c'est le message (comme au Bloc 1 : on lit de bas en haut).",
  "Remonte jusqu'à la première ligne qui parle de <b>ton</b> module (<code>/mnt/extra-addons/baobab_livraison/…</code>) : c'est là qu'il faut regarder.",
  "Une <code>UserError</code> ou une <code>AccessError</code> est souvent normale (une règle a joué) ; une <code>ValueError</code>, <code>KeyError</code>, <code>AttributeError</code> est un bogue.",
]),
("astuce", "Plus de détails, temporairement", "<code>--log-sql</code> (ou <code>--log-level=debug_sql</code>) écrit chaque requête SQL ; <code>--log-handler=odoo.addons.baobab_livraison:DEBUG</code> active les messages de débogage de ton seul module. À utiliser quelques minutes, jamais en permanence : le journal devient énorme."),
],
exercice=[
("p", "Sur ton installation Docker : ouvre trois pages, puis retrouve leurs lignes dans le journal et classe-les par nombre de requêtes SQL. Provoque une erreur (par exemple l'API des livreurs sans clé, ou une vue fausse), retrouve-la dans le journal et écris en une phrase sa cause."),
],
retenir=[
  "<code>docker compose logs odoo</code> ; <code>grep ERROR</code>.",
  "Ligne de requête : code, taille, nombre de requêtes SQL, temps SQL, temps restant.",
  "Une trace se lit de bas en haut ; cherche la première ligne de ton module.",
  "<code>--log-sql</code> et les niveaux de débogage : quelques minutes seulement.",
]),
quiz=[
("Dans « 200 19150 104 0.067 0.555 », que veut dire 104 ?", [
  ("Le nombre de requêtes SQL faites pour cette page", V, "Oui."),
  ("Le nombre d'utilisateurs connectés", F, "Non."),
  ("La durée en millisecondes", F, "Non : les durées sont les deux nombres suivants."),
]),
("Une page fait 3 000 requêtes SQL. Piste la plus probable ?", [
  ("Une boucle qui lit ou cherche fiche par fiche", V, "Oui : regrouper la lecture (search, mapped, read_group)."),
  ("Un manque de mémoire", F, "Pas d'abord."),
  ("Le réseau", F, "Non."),
]),
("Où chercher la cause d'une erreur dans une trace ?", [
  ("La dernière ligne (le message), puis la première ligne qui parle de ton module", V, "Oui."),
  ("La première ligne de la trace", F, "C'est souvent du code d'Odoo, loin de la cause."),
  ("Dans le navigateur seulement", F, "Le journal du serveur en dit beaucoup plus."),
]),
]),

# ---------------------------------------------------------------- 5.3.2
dict(code="5.3.2", id=2952, seq=32, minutes=10,
titre="Rendre Odoo plus rapide",
description="Requêtes lentes, index, champs enregistrés, boucles et profileur : mesurer avant de corriger.",
html=fiche(
objectif="trouver ce qui ralentit Odoo et le corriger, en mesurant avant et après.",
intro="Avec 200 000 courses, la recherche « courses du 15 juin » commence à peser. Règle n° 1 : <b>mesurer</b> avant de corriger, puis mesurer après. On ne devine pas une lenteur.",
corps=[
("h", "1. Mesurer"),
("code", """>>> C.search_count([("date_course", "=", "2025-06-15")])      # 548 courses sur 200 002
search_count date: 548 11.5 ms
>>> env.cr.execute("EXPLAIN ANALYZE SELECT id FROM baobab_course WHERE date_course = '2025-06-15'")
->  Parallel Seq Scan on baobab_course  (… rows=183 loops=3)
      Filter: (date_course = '2025-06-15'::date)
      Rows Removed by Filter: 66485
Execution Time: 11.069 ms""", "Terminal d'Odoo : sans index, PostgreSQL lit toute la table (Seq Scan)"),
("h", "2. Corriger : un index"),
("code", """date_course = fields.Date("Date", required=True, default=fields.Date.context_today, index=True)""", "models/course.py, puis -u du module"),
("code", """CREATE INDEX baobab_course__date_course_index ON public.baobab_course USING btree (date_course)
search_count date: 548 1.0 ms
->  Bitmap Index Scan on baobab_course__date_course_index
Execution Time: 0.332 ms""", "Après : Odoo a créé l'index, la recherche passe de 11,5 ms à 1 ms"),
("p", "Un index sert pour les champs souvent <b>cherchés, filtrés ou triés</b> sur de grandes tables (dates, statuts, références). Inutile sur une petite table, et chaque index ralentit un peu les écritures : n'en mets pas partout."),
("h", "3. Les autres causes fréquentes"),
("tableau", ["Symptôme", "Correction"], [
  ["un champ calculé non stocké dans une liste de milliers de lignes", "<code>store=True</code> (et un bon <code>@api.depends</code>)"],
  ["un <code>search</code> ou un <code>write</code> dans une boucle", "une seule recherche avant la boucle, un seul <code>write</code> sur l'ensemble"],
  ["une action planifiée qui traite tout chaque nuit", "ne traiter que ce qui a changé (domaine sur la date de modification), par lots"],
  ["des totaux calculés en Python", "<code>_read_group</code> : PostgreSQL fait les sommes"],
]),
("h", "4. Le profileur d'Odoo"),
("p", "En mode développeur, l'icône du mode développeur propose <b>Activer le profilage</b>. Refais l'action lente, désactive, puis ouvre le résultat : Odoo montre les fonctions et les requêtes SQL qui ont pris le plus de temps. C'est le moyen le plus sûr de trouver la ligne coupable dans un code que tu ne connais pas."),
("version", "<code>index=True</code> marche dans toutes les versions récentes. Depuis Odoo 16, on peut aussi écrire <code>index=\"btree_not_null\"</code> (index sans les valeurs vides) ou <code>index=\"trigram\"</code> (recherches « contient » sur du texte). En Odoo 20, <code>read_group</code> est remplacé par <code>_read_group</code> / <code>formatted_read_group</code>."),
],
exercice=[
("p", "Sur une base de test, remplis 200 000 courses (avec <code>generate_series</code> en SQL, comme dans l'exemple), puis mesure la recherche par date et la liste filtrée « À livrer ». Ajoute un index sur le champ qui en profite le plus, remesure, et écris le résultat (avant/après) dans le README de ton module."),
],
retenir=[
  "Mesurer avant, mesurer après (<code>EXPLAIN ANALYZE</code>, temps, nombre de requêtes).",
  "<code>index=True</code> sur les champs souvent cherchés de grandes tables.",
  "<code>store=True</code>, pas de recherche dans une boucle, <code>_read_group</code> pour les totaux.",
  "Le profileur d'Odoo pour trouver la ligne coupable.",
]),
quiz=[
("EXPLAIN ANALYZE affiche « Seq Scan » sur 200 000 lignes pour une recherche par date. Que faire ?", [
  ("Ajouter index=True au champ date, puis mesurer à nouveau", V, "Oui (vérifié : 11,5 ms → 1 ms)."),
  ("Ajouter de la mémoire au serveur", F, "Pas d'abord."),
  ("Supprimer des courses", F, "Non."),
]),
("Faut-il mettre index=True sur tous les champs ?", [
  ("Non : seulement sur ceux souvent cherchés dans de grandes tables", V, "Oui : chaque index ralentit les écritures."),
  ("Oui, c'est toujours plus rapide", F, "Non."),
  ("Oui, Odoo l'exige", F, "Non."),
]),
("Une boucle fait un search pour chaque course. Meilleure correction ?", [
  ("Une seule recherche avant la boucle, puis travailler sur l'ensemble", V, "Oui."),
  ("Ajouter un index", F, "Ça ne supprime pas les milliers de requêtes."),
  ("Mettre sudo()", F, "Aucun rapport."),
]),
]),

# ---------------------------------------------------------------- 5.3.3
dict(code="5.3.3", id=2954, seq=33, minutes=10,
titre="Être prévenu avant le client",
description="Contrôle de santé, alertes sur le disque et les sauvegardes, suivi des erreurs.",
html=fiche(
objectif="être prévenu d'une panne, d'un disque plein ou d'une sauvegarde manquée avant que le client ne t'appelle.",
intro="Le pire appel : « Odoo ne marche plus depuis ce matin. » Le meilleur : celui que tu passes toi-même au client, « J'ai vu un souci cette nuit, c'est réglé ». Il suffit de quelques vérifications automatiques.",
corps=[
("h", "1. Odoo se dit en bonne santé"),
("code", """curl http://127.0.0.1:8069/web/health
{"status": "pass"}""", "L'adresse de santé d'Odoo (réponse réelle)"),
("code", """    healthcheck:
      test: ["CMD", "curl", "-fs", "http://localhost:8069/web/health"]
      interval: 30s
      timeout: 5s
      retries: 3""", "À ajouter au service odoo de compose.yaml"),
("p", "Vérifié : <code>docker compose ps</code> affiche alors « Up … (healthy) » pour Odoo, et « unhealthy » si l'adresse ne répond plus."),
("h", "2. Un script de surveillance"),
("code", SURVEILLER, "surveiller.sh, lancé toutes les 5 minutes par cron"),
("code", """$ docker compose stop odoo && ./surveiller.sh
2026-11-28 11:52:33 ALERTE : Odoo ne répond pas sur http://127.0.0.1:8069/web/health""", "Essai réel"),
("p", "Remplace la fonction <code>alerte</code> par un vrai envoi : un e-mail (avec <code>mail</code> ou un petit script Python), un SMS par l'API d'un opérateur, un message sur une messagerie d'équipe. L'important : que quelqu'un le reçoive la nuit."),
("h", "3. Ce qu'il faut surveiller"),
("tableau", ["Quoi", "Pourquoi", "Comment"], [
  ["Odoo répond", "panne, redémarrage raté", "<code>/web/health</code>"],
  ["Espace disque", "journaux, sauvegardes, pièces jointes remplissent le disque ; disque plein = base bloquée", "<code>df</code>, alerte à 85 %"],
  ["Sauvegarde de la nuit", "une sauvegarde silencieusement cassée", "un fichier de moins de 24 h"],
  ["Erreurs dans le journal", "un bogue qui touche des utilisateurs", "compter les lignes <code>ERROR</code> de la dernière heure"],
  ["Certificat HTTPS", "expiré = site inaccessible", "certbot le renouvelle ; vérifier sa date"],
]),
("astuce", "Des outils tout faits", "Des services de surveillance (gratuits pour un petit nombre d'adresses) appellent ton <code>/web/health</code> de l'extérieur toutes les minutes et t'envoient un SMS ou un e-mail. Pour suivre les erreurs Python en détail, des outils comme Sentry existent (un module OCA l'intègre à Odoo). Choisis selon le budget du client ; le script ci-dessus est le minimum."),
],
exercice=[
("p", "Ajoute le contrôle de santé à ton <code>compose.yaml</code> et le script <code>surveiller.sh</code> à cron. Fais trois essais : Odoo arrêté, sauvegarde absente (renomme le dossier), seuil disque à 1 % pour provoquer l'alerte. Puis branche la fonction <code>alerte</code> sur un vrai envoi d'e-mail vers ton adresse."),
],
retenir=[
  "<code>/web/health</code> répond <code>{\"status\": \"pass\"}</code> ; Docker peut le surveiller (healthcheck).",
  "Surveiller : Odoo, disque, sauvegarde de la nuit, erreurs, certificat.",
  "Une alerte doit arriver chez quelqu'un, même la nuit.",
  "Le minimum : un script cron ; mieux : un service de surveillance extérieur.",
]),
quiz=[
("Quelle adresse indique qu'Odoo fonctionne ?", [
  ("/web/health (réponse {\"status\": \"pass\"})", V, "Oui."),
  ("/web/database/manager", F, "Elle est fermée en production."),
  ("/odoo", F, "Elle demande une connexion."),
]),
("Pourquoi surveiller l'espace disque ?", [
  ("Parce qu'un disque plein bloque la base et les sauvegardes", V, "Oui."),
  ("Pour libérer de la mémoire", F, "Ce n'est pas la même chose."),
  ("Ce n'est pas utile avec Docker", F, "Si : Docker écrit aussi sur le disque."),
]),
("Ton script détecte une panne à 3 h du matin. Que doit faire la fonction alerte ?", [
  ("Prévenir réellement quelqu'un (e-mail, SMS, messagerie d'équipe)", V, "Oui."),
  ("Écrire dans un fichier que personne ne lit", F, "Ça ne prévient personne."),
  ("Redémarrer le serveur sans rien dire", F, "On veut savoir ce qui s'est passé."),
]),
]),
]
