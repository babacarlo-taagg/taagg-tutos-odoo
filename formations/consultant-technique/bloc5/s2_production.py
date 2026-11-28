"""Bloc 5 — Section « Mettre en production » (section 2761, cours 212).
Vérifié le 28/11/2026 avec Docker 29 : image officielle odoo:20 (20.0-20261112) + postgres:16, Nginx 1.24 devant
(connexion, page publique, websocket 101), 2 workers + cron + gevent, /web/health, gestionnaire de bases fermé,
mot de passe maître chiffré, sauvegarde odoo db dump (base + fichiers), restauration et copie neutralisée, mise à jour
d'un module sur une copie. Non testable ici : HTTPS (pas de nom de domaine public), Odoo.sh, service de migration
d'Odoo S.A. — ces parties reprennent la documentation officielle 19.0 lue le 28/11/2026."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "outils"))
from fiche import fiche

V, F = True, False

COMPOSE = """services:
  db:
    image: postgres:16
    environment:
      POSTGRES_DB: postgres
      POSTGRES_USER: odoo
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - db-data:/var/lib/postgresql/data
    restart: unless-stopped

  odoo:
    image: odoo:20
    depends_on:
      - db
    environment:
      PGHOST: db
      PGPORT: "5432"
      PGUSER: odoo
      PGPASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - odoo-data:/var/lib/odoo
      - ./addons:/mnt/extra-addons:ro
      - ./config:/etc/odoo:ro
    ports:
      - "127.0.0.1:8069:8069"
      - "127.0.0.1:8072:8072"
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-fs", "http://localhost:8069/web/health"]
      interval: 30s
      timeout: 5s
      retries: 3

volumes:
  db-data:
  odoo-data:"""

NGINX = """upstream odoo {
    server 127.0.0.1:8069;
}
upstream odoo_websocket {
    server 127.0.0.1:8072;
}

server {
    listen 80;
    server_name baobab.exemple.sn;

    client_max_body_size 50m;
    proxy_read_timeout 720s;
    proxy_connect_timeout 720s;
    proxy_send_timeout 720s;

    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Real-IP $remote_addr;

    location /websocket {
        proxy_pass http://odoo_websocket;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }

    location / {
        proxy_pass http://odoo;
        proxy_redirect off;
    }

    gzip on;
    gzip_types text/css text/plain application/json application/javascript text/xml;
}"""

CONF = """[options]
addons_path = /mnt/extra-addons
data_dir = /var/lib/odoo
http_interface = 0.0.0.0
admin_passwd = <empreinte du mot de passe maître>
db_name = baobab
dbfilter = ^baobab$
list_db = False
proxy_mode = True
workers = 2
max_cron_threads = 1
gevent_port = 8072
limit_memory_soft = 671088640
limit_memory_hard = 805306368
limit_time_cpu = 60
limit_time_real = 120
limit_request = 65536
log_level = info"""

SAUVEGARDE = """#!/bin/bash
# Sauvegarde quotidienne de la base « baobab » (base + fichiers joints), gardée 14 jours.
# À lancer depuis le dossier du projet, par cron : 30 2 * * * cd /opt/baobab && ./sauvegarder.sh >> sauvegardes/journal.log 2>&1
set -euo pipefail
DOSSIER=sauvegardes
FICHIER="$DOSSIER/baobab-$(date +%Y-%m-%d-%H%M).zip"
mkdir -p "$DOSSIER"
docker compose run --rm -T odoo odoo db dump baobab - > "$FICHIER.tmp"
unzip -tq "$FICHIER.tmp" > /dev/null            # vérifie que l'archive est lisible
mv "$FICHIER.tmp" "$FICHIER"
find "$DOSSIER" -name 'baobab-*.zip' -mtime +14 -delete
echo "$(date '+%F %T') sauvegarde OK : $FICHIER ($(du -h "$FICHIER" | cut -f1))\""""

LECONS = [
# ---------------------------------------------------------------- 5.2.1
dict(code="5.2.1", id=2762, seq=21, minutes=10,
titre="Les hébergements : Odoo Online, Odoo.sh, serveur avec Docker",
description="Conseiller le client : où héberger Odoo selon ses modules, son budget et ses compétences.",
html=fiche(
objectif="conseiller un client sur l'hébergement d'Odoo, selon ses besoins, ses modules sur mesure et ses moyens.",
intro="« Où met-on notre Odoo ? » C'est souvent la première question d'un client. Il y a trois grandes réponses, et la bonne dépend surtout d'une chose : a-t-il des modules sur mesure comme Baobab Livraison ?",
corps=[
("tableau", ["", "Odoo Online", "Odoo.sh", "Serveur (sur place ou loué) avec Docker"], [
  ["Qui s'occupe du serveur ?", "Odoo S.A.", "Odoo S.A. (plateforme)", "toi ou le client"],
  ["Modules sur mesure (Python)", "<b>non</b> (seulement Studio)", "oui, depuis un dépôt GitHub", "oui"],
  ["Édition", "Enterprise", "Enterprise", "Community ou Enterprise"],
  ["Sauvegardes", "automatiques", "automatiques (7 quotidiennes, 4 hebdomadaires, 3 mensuelles d'après la documentation)", "à organiser toi-même (leçon 5.2.5)"],
  ["Mises à jour de version", "obligatoires et planifiées par Odoo", "à préparer, avec des délais imposés", "quand le client le décide"],
  ["Compétences nécessaires", "aucune technique", "Git, Odoo", "Linux, Docker, PostgreSQL, sécurité"],
]),
("h", "Comment choisir"),
("liste", [
  "<b>Pas de module sur mesure</b>, petite équipe : Odoo Online. Le plus simple, rien à gérer.",
  "<b>Modules sur mesure</b>, budget pour Enterprise, pas d'administrateur système : Odoo.sh.",
  "<b>Odoo Community</b>, besoin de garder les données chez soi, ou de maîtriser les coûts : un serveur avec Docker, si quelqu'un sait le surveiller et le sauvegarder (toi, ou un prestataire).",
]),
("attention", "Le coût caché d'un serveur à soi", "Un serveur n'est pas gratuit parce qu'Odoo Community l'est : il faut le louer, le mettre à jour, le sauvegarder, le surveiller (Section « Surveiller »), et quelqu'un doit répondre quand il tombe. Chiffre ce temps dans ta proposition."),
("version", "La politique de versions vient de la documentation officielle (pages 19.0 lues le 28/11/2026) : chaque version majeure est maintenue trois ans ; sur Odoo Online et Odoo.sh, les mises à jour de version deviennent obligatoires ; sur un serveur à soi, on peut rester sur une version, même si ce n'est pas recommandé. Ces règles changent : relis-les avant chaque conseil."),
],
exercice=[
("p", "Trois clients : (1) une boutique de tissus de 3 personnes, sans développement ; (2) Baobab Livraison, avec ses trois modules, en Community, sans informaticien ; (3) une ONG qui doit garder ses données au Sénégal. Pour chacun, propose un hébergement et justifie-le en trois phrases, avec le point de vigilance principal."),
],
retenir=[
  "Odoo Online : simple, sans module Python sur mesure.",
  "Odoo.sh : modules sur mesure, Enterprise, plateforme gérée.",
  "Serveur avec Docker : liberté totale, mais tout à gérer.",
  "Le critère n° 1 : y a-t-il des modules sur mesure ?",
]),
quiz=[
("Un client a un module Python sur mesure. Peut-il utiliser Odoo Online ?", [
  ("Non : Odoo Online n'accepte pas de module Python sur mesure", V, "Oui : Odoo.sh ou un serveur à soi."),
  ("Oui, sans problème", F, "Non."),
  ("Oui, avec Studio", F, "Studio ne remplace pas un module Python."),
]),
("Qui fait les sauvegardes sur un serveur Docker à soi ?", [
  ("Toi ou le client : il faut les organiser et les tester", V, "Oui (leçon 5.2.5)."),
  ("Odoo S.A., automatiquement", F, "Non : seulement sur Online et Odoo.sh."),
  ("Docker, tout seul", F, "Non."),
]),
("Un client en Community veut garder ses données chez lui. Que proposer ?", [
  ("Un serveur avec Docker, avec sauvegardes et surveillance", V, "Oui."),
  ("Odoo Online", F, "C'est Enterprise, et hébergé par Odoo."),
  ("Odoo.sh", F, "C'est Enterprise, et hébergé par Odoo."),
]),
]),

# ---------------------------------------------------------------- 5.2.2
dict(code="5.2.2", id=2955, seq=22, minutes=10,
titre="Odoo.sh : branches, préproduction, production",
description="Déployer en poussant sur une branche : développement, préproduction (staging) et production sur Odoo.sh.",
html=fiche(
objectif="comprendre comment Odoo.sh transforme les branches Git en bases de développement, de préproduction et de production.",
intro="Sur Odoo.sh, tu ne te connectes pas à un serveur : tu pousses du code sur GitHub, et la plateforme construit les bases. Tout ce que tu as appris en Git sert directement.",
corps=[
("p", "Ce qui suit résume la documentation officielle d'Odoo.sh (pages 19.0, lues le 28/11/2026). Nous n'avons pas pu l'essayer : Odoo.sh demande un abonnement Enterprise."),
("tableau", ["Étape (branche)", "Base créée", "Ce qui se passe quand tu pousses"], [
  ["<b>Development</b>", "une base neuve avec données de démonstration", "les modules de la branche sont installés et <b>les tests sont lancés</b> ; e-mails interceptés ; base gardée environ trois jours"],
  ["<b>Staging</b> (préproduction)", "une <b>copie neutralisée</b> de la production", "actions planifiées arrêtées, e-mails interceptés (visibles dans Odoo.sh), paiements et transporteurs en mode test ; pas de tests unitaires"],
  ["<b>Production</b> (une seule)", "la vraie base", "le serveur redémarre avec le nouveau code ; si la <b>version du manifeste</b> a augmenté, le module est mis à jour (comme <code>-u</code>) ; en cas d'échec, retour automatique au code et à la base d'avant"],
]),
("h", "Le circuit"),
("liste", [
  "Une branche de développement par sujet (tests automatiques à chaque envoi).",
  "On la fusionne dans une branche de staging (ou on la déplace en Staging) : le client teste sur une copie de ses vraies données.",
  "On fusionne la staging dans la production : déploiement.",
]),
("attention", "La version du manifeste", "En production, Odoo.sh ne met le module à jour que si sa <code>version</code> a augmenté. Oublier de passer de 20.0.1.1.0 à 20.0.1.2.0, c'est un nouveau formulaire qui n'apparaît pas… et un script de migration qui ne tourne pas (Bloc 2)."),
("astuce", "Ce que la plateforme fait pour toi", "Sauvegardes automatiques (sept quotidiennes, quatre hebdomadaires, trois mensuelles, avec les fichiers joints et les journaux), journaux consultables, terminal dans le navigateur, interception des e-mails hors production."),
],
exercice=[
("p", "Dessine le chemin d'une correction de bogue sur Odoo.sh, de la branche de développement à la production, en notant à chaque étape : quelle base, quelles données, qui teste. Puis réponds : pourquoi Odoo.sh ne lance-t-il pas les tests unitaires en production ?"),
],
retenir=[
  "Development : base neuve + démo + tests ; Staging : copie neutralisée de la production ; Production : la vraie base.",
  "On déploie en fusionnant des branches.",
  "En production, augmenter la version du manifeste pour mettre le module à jour.",
  "Retour automatique en arrière si la mise à jour échoue.",
]),
quiz=[
("Sur Odoo.sh, sur quelle base le client teste-t-il une nouveauté avec ses vraies données ?", [
  ("Une branche de staging : copie neutralisée de la production", V, "Oui."),
  ("La branche de développement", F, "Elle a des données de démonstration."),
  ("Directement la production", F, "Non."),
]),
("Tu pousses en production un nouveau formulaire sans changer la version du manifeste. Que se passe-t-il ?", [
  ("Le code est déployé mais le module n'est pas mis à jour : le formulaire n'apparaît pas", V, "Oui."),
  ("Tout est mis à jour", F, "Non : c'est la version qui déclenche la mise à jour."),
  ("Odoo.sh refuse l'envoi", F, "Non."),
]),
("Où les tests unitaires sont-ils lancés sur Odoo.sh ?", [
  ("Sur les branches de développement", V, "Oui, avec les données de démonstration."),
  ("En production", F, "Non : cela allongerait l'arrêt."),
  ("Jamais", F, "Si, en développement."),
]),
]),

# ---------------------------------------------------------------- 5.2.3
dict(code="5.2.3", id=2763, seq=23, minutes=10,
titre="Déployer avec Docker sur un serveur Linux",
description="La base, Odoo et le serveur web Nginx sur un serveur Linux, avec l'image officielle odoo:20.",
html=fiche(
objectif="installer Odoo 20 et tes modules sur un serveur Linux avec Docker, derrière le serveur web Nginx.",
intro="Au Bloc 1, tu as lancé Odoo avec Docker sur ta machine. En production, on ajoute ce qu'il faut pour durer : des volumes pour les données, des redémarrages automatiques, des ports fermés au public, et un serveur web devant.",
corps=[
("h", "Le dossier du projet sur le serveur"),
("code", """/opt/baobab/
├── compose.yaml
├── .env                  ← mot de passe de la base (chmod 600, jamais dans Git)
├── config/odoo.conf
├── addons/               ← tes modules (clone de ton dépôt Git)
└── sauvegardes/""", "Organisation"),
("code", COMPOSE, "compose.yaml"),
("liste", [
  "Deux <b>volumes</b> : les données de PostgreSQL et les fichiers d'Odoo (pièces jointes) survivent à un redémarrage ou à une nouvelle image.",
  "<code>restart: unless-stopped</code> : les conteneurs repartent après un redémarrage du serveur.",
  "Les ports ne sont ouverts que sur <code>127.0.0.1</code> : seul Nginx, sur le même serveur, peut joindre Odoo.",
  "Le mot de passe vient du fichier <code>.env</code> (<code>POSTGRES_PASSWORD=…</code>).",
]),
("attention", "Deux pièges vérifiés avec l'image officielle", "1) Si ta configuration n'a pas <code>http_interface = 0.0.0.0</code>, Odoo 20 n'écoute que dans son conteneur (« HTTP service running on 127.0.0.1:8069 ») et rien ne répond. 2) L'image ajoute ses réglages de base de données <b>à la fin</b> de chaque commande, ce qui casse <code>odoo db …</code> (« unrecognized arguments: --db_host db … ») : on passe donc la connexion par les variables <code>PGHOST</code>, <code>PGPORT</code>, <code>PGUSER</code>, <code>PGPASSWORD</code>, comme ci-dessus."),
("h", "Nginx devant Odoo"),
("code", NGINX, "/etc/nginx/sites-available/baobab"),
("p", "Nginx reçoit les visiteurs et transmet à Odoo ; l'adresse <code>/websocket</code> (messages en temps réel) va au port 8072. Vérifié : page de connexion et « Suivre mon colis » en 200 à travers Nginx, websocket en <code>101 SWITCHING PROTOCOLS</code>."),
("h", "Démarrer et installer"),
("code", """cd /opt/baobab
docker compose up -d
docker compose run --rm odoo odoo -d baobab -i baobab_livraison_site,baobab_livraison_paiement --stop-after-init --no-http
docker compose restart odoo
curl http://127.0.0.1:8069/web/health
{"status": "pass"}""", "Terminal du serveur (sortie réelle)"),
("p", "Pour le nom de domaine : un enregistrement DNS (type A) qui pointe vers l'adresse IP du serveur, puis le certificat HTTPS (leçon suivante)."),
],
exercice=[
("p", "Sur une machine Linux (ou ta machine avec Docker), monte ce projet avec tes modules : base, Odoo, Nginx. Vérifie <code>/web/health</code>, puis ouvre l'adresse dans le navigateur à travers Nginx. Redémarre le conteneur Odoo et vérifie que tes données sont toujours là. Enfin, essaie sans <code>http_interface</code> et lis le journal (<code>docker compose logs odoo</code>)."),
],
retenir=[
  "Image officielle <code>odoo:20</code> + <code>postgres:16</code>, volumes, <code>restart: unless-stopped</code>.",
  "Ports sur 127.0.0.1 ; Nginx devant ; <code>/websocket</code> vers le port 8072.",
  "<code>http_interface = 0.0.0.0</code> dans la configuration ; connexion à la base par <code>PGHOST</code>…",
  "Mot de passe dans <code>.env</code>, jamais dans Git.",
]),
quiz=[
("Pourquoi ouvrir les ports d'Odoo seulement sur 127.0.0.1 ?", [
  ("Pour que seuls les programmes du serveur (Nginx) puissent joindre Odoo", V, "Oui : le public passe par Nginx."),
  ("Pour aller plus vite", F, "Non."),
  ("Parce que Docker l'exige", F, "Non."),
]),
("Odoo ne répond pas, le journal dit « HTTP service running on 127.0.0.1:8069 ». Que manque-t-il ?", [
  ("http_interface = 0.0.0.0 dans odoo.conf", V, "Oui (vérifié sur l'image odoo:20)."),
  ("Un volume", F, "Non."),
  ("Le mot de passe maître", F, "Non."),
]),
("Que deviennent les pièces jointes si le conteneur Odoo est recréé ?", [
  ("Elles restent, car elles sont dans le volume odoo-data", V, "Oui."),
  ("Elles sont perdues", F, "Seulement sans volume."),
  ("Elles sont dans PostgreSQL", F, "Non : elles sont dans le dossier des fichiers (filestore)."),
]),
]),

# ---------------------------------------------------------------- 5.2.4
dict(code="5.2.4", id=2956, seq=24, minutes=10,
titre="Réglages de production : HTTPS, workers, limites, mot de passe maître",
description="Un serveur qui tient la charge et reste fermé : la configuration d'Odoo pour la production.",
html=fiche(
objectif="régler Odoo pour la production : plusieurs processus, des limites, le gestionnaire de bases fermé, HTTPS.",
intro="En développement, Odoo tourne en un seul processus, tout ouvert. En production, il doit servir plusieurs personnes en même temps et ne rien laisser traîner.",
corps=[
("code", CONF, "config/odoo.conf (vérifié avec l'image odoo:20)"),
("tableau", ["Réglage", "Rôle"], [
  ["<code>workers = 2</code>", "plusieurs processus pour les pages ; règle de la documentation : (nombre de processeurs × 2) + 1, et environ 6 utilisateurs simultanés par processus"],
  ["<code>max_cron_threads = 1</code>", "un processus pour les actions planifiées"],
  ["<code>gevent_port = 8072</code>", "le processus des messages en temps réel (websocket)"],
  ["<code>limit_memory_*</code>, <code>limit_time_*</code>", "un processus trop gourmand ou trop long est arrêté et remplacé"],
  ["<code>proxy_mode = True</code>", "Odoo fait confiance aux en-têtes de Nginx (adresse du visiteur, HTTPS)"],
  ["<code>list_db = False</code> + <code>dbfilter</code>", "une seule base visible ; gestionnaire de bases fermé"],
  ["<code>admin_passwd</code>", "le mot de passe maître (création, copie, suppression de bases)"],
]),
("p", "Vérifié au démarrage : « WorkerHTTP: Alive » deux fois, « WorkerCron: Alive », « Evented/WebSocket service running on 0.0.0.0:8072 ». Et <code>/web/database/manager</code> répond « The database manager has been disabled by the administrator »."),
("h", "Le mot de passe maître, chiffré"),
("code", """python3 -c "from passlib.context import CryptContext; print(CryptContext(['pbkdf2_sha512']).hash('ton-mot-de-passe-maitre'))\"""", "Produit une empreinte $pbkdf2-sha512$… à mettre dans admin_passwd"),
("p", "Vérifié : avec l'empreinte dans la configuration, Odoo accepte le bon mot de passe et refuse un faux. Le mot de passe lui-même n'apparaît nulle part sur le serveur. Range-le dans le gestionnaire de mots de passe de l'entreprise."),
("h", "HTTPS"),
("p", "Sur un vrai serveur avec un nom de domaine, on obtient un certificat gratuit Let's Encrypt avec l'outil <code>certbot</code> (paquet <code>python3-certbot-nginx</code>) : <code>sudo certbot --nginx -d baobab.exemple.sn</code>. Il ajoute l'écoute sur le port 443 et la redirection de HTTP vers HTTPS dans la configuration de Nginx, et renouvelle le certificat tout seul. (Non testé ici : il faut un nom de domaine public.)"),
("attention", "Le pare-feu", "Sur le serveur, n'ouvre que les ports 22 (SSH), 80 et 443 (<code>ufw allow OpenSSH</code>, <code>ufw allow 'Nginx Full'</code>, <code>ufw enable</code>). Jamais 5432 (PostgreSQL) ni 8069 vers l'extérieur."),
],
exercice=[
("p", "Prépare la configuration de production pour un serveur à 2 processeurs et 4 Go de mémoire, pour 15 utilisateurs : combien de workers, quelles limites ? Fabrique l'empreinte d'un mot de passe maître, démarre, et vérifie dans le journal les lignes « WorkerHTTP: Alive ». Ouvre <code>/web/database/manager</code> : que vois-tu ?"),
],
retenir=[
  "workers ≈ (processeurs × 2) + 1 ; un processus pour les actions planifiées ; gevent pour le temps réel.",
  "<code>proxy_mode = True</code> derrière Nginx ; <code>list_db = False</code> et <code>dbfilter</code>.",
  "Mot de passe maître en empreinte, jamais en clair.",
  "HTTPS avec certbot ; pare-feu : 22, 80, 443 seulement.",
]),
quiz=[
("Odoo est derrière Nginx. Quel réglage est indispensable ?", [
  ("proxy_mode = True", V, "Oui : Odoo utilise alors les en-têtes transmis par Nginx."),
  ("list_db = True", F, "C'est l'inverse en production."),
  ("workers = 0", F, "Non : en production on utilise plusieurs workers."),
]),
("Que fait list_db = False ?", [
  ("Il cache la liste des bases et ferme le gestionnaire de bases", V, "Oui (vérifié : « The database manager has been disabled by the administrator »)."),
  ("Il supprime les bases", F, "Non."),
  ("Il désactive PostgreSQL", F, "Non."),
]),
("Quels ports ouvrir au public sur le serveur ?", [
  ("22, 80 et 443", V, "Oui."),
  ("5432 et 8069", F, "Surtout pas : la base et Odoo doivent rester derrière."),
  ("Tous", F, "Non."),
]),
]),

# ---------------------------------------------------------------- 5.2.5
dict(code="5.2.5", id=2764, seq=25, minutes=10,
titre="Sauvegarder et restaurer",
description="Le geste qui sauve : sauvegarder la base et les fichiers chaque nuit, et tester la restauration.",
html=fiche(
objectif="sauvegarder automatiquement la base et ses fichiers, et savoir restaurer, en l'ayant essayé.",
intro="Disque en panne, erreur de manipulation, logiciel malveillant : un jour, il faudra restaurer. Ce jour-là, on découvre si la sauvegarde existe vraiment. Une sauvegarde qu'on n'a jamais restaurée n'est pas une sauvegarde.",
corps=[
("h", "Ce qu'il faut sauvegarder"),
("liste", [
  "<b>La base PostgreSQL</b> : toutes les fiches.",
  "<b>Le dossier des fichiers</b> (filestore) : pièces jointes, images, PDF. Sans lui, la base restaurée a des trous.",
  "Le code des modules est dans Git ; la configuration et le <code>.env</code> se notent dans un coffre sûr.",
]),
("h", "Sauvegarder avec la commande d'Odoo"),
("code", """docker compose run --rm -T odoo odoo db dump baobab - > sauvegardes/baobab-2026-11-28.zip
unzip -l sauvegardes/baobab-2026-11-28.zip
  9035942  2026-11-28 11:41   dump.sql
     1942  2026-11-28 11:41   manifest.json
     4667  2026-11-28 11:38   filestore/1c/1c2a8239bc7e…
…""", "Sortie réelle : la base (dump.sql) et les fichiers (filestore/) dans un seul zip"),
("p", "Le <code>-</code> envoie la sauvegarde vers la sortie de la commande, enregistrée sur le serveur. (L'écrire directement dans un dossier monté a échoué : le conteneur tourne avec un utilisateur limité, « Permission denied ».)"),
("h", "Automatiser"),
("code", SAUVEGARDE, "sauvegarder.sh (vérifié : « sauvegarde OK : sauvegardes/baobab-2026-11-28-1151.zip (1.2M) »)"),
("attention", "Une copie ailleurs", "Une sauvegarde sur le même disque disparaît avec lui. Copie chaque nuit les sauvegardes hors du serveur : un autre serveur, un stockage en ligne (avec <code>rclone</code> ou <code>scp</code>). Et elles contiennent des données personnelles : stockage chiffré et accès limité (Bloc 4)."),
("h", "Restaurer, et l'essayer"),
("code", """docker compose run --rm -T -v /opt/baobab/sauvegardes:/sauvegardes:ro odoo \\
    odoo db load -n baobab_essai_restauration /sauvegardes/baobab-2026-11-28.zip""", "Restaurer dans une nouvelle base, neutralisée (-n)"),
("p", "Vérifié : la course créée juste avant la sauvegarde et sa pièce jointe « photo-colis.txt » sont revenues, et la base restaurée est marquée neutralisée. Fais cet essai <b>chaque mois</b>, et note le temps qu'il prend : c'est la durée d'arrêt en cas de catastrophe."),
("version", "<code>odoo-bin db dump / load / duplicate</code> existent en ligne de commande dans les versions récentes (vérifié en Odoo 20). Le gestionnaire de bases dans le navigateur (<code>/web/database/manager</code>) fait la même chose, mais il est fermé en production (<code>list_db = False</code>)."),
],
exercice=[
("p", "Mets en place <code>sauvegarder.sh</code> et une ligne cron. Crée une course avec une pièce jointe, sauvegarde, puis restaure dans une nouvelle base avec <code>-n</code> et retrouve la course et sa pièce jointe. Chronomètre la restauration. Écris en cinq lignes la procédure « que faire si le serveur est perdu »."),
],
retenir=[
  "Sauvegarder la base <b>et</b> les fichiers : <code>odoo db dump</code> fait les deux.",
  "Automatiser (cron), garder plusieurs jours, copier hors du serveur.",
  "Restaurer dans une nouvelle base neutralisée : <code>odoo db load -n</code>.",
  "Une sauvegarde jamais restaurée n'est pas une sauvegarde.",
]),
quiz=[
("Que contient la sauvegarde zip de odoo db dump ?", [
  ("La base (dump.sql) et les fichiers joints (filestore)", V, "Oui (vérifié)."),
  ("Seulement la base", F, "Non : le filestore aussi, sauf avec --no-filestore."),
  ("Le code des modules", F, "Non : il est dans Git."),
]),
("Pourquoi copier les sauvegardes hors du serveur ?", [
  ("Parce qu'une panne ou un piratage du serveur les ferait disparaître avec lui", V, "Oui."),
  ("Pour gagner de la place", F, "Ce n'est pas la raison principale."),
  ("C'est inutile", F, "Si."),
]),
("Comment être sûr qu'une sauvegarde est bonne ?", [
  ("La restaurer régulièrement dans une base d'essai et vérifier les données", V, "Oui."),
  ("Regarder sa taille", F, "Une taille ne prouve rien."),
  ("Faire confiance au script", F, "Non."),
]),
]),

# ---------------------------------------------------------------- 5.2.6
dict(code="5.2.6", id=2765, seq=26, minutes=10,
titre="Mettre à jour un module en production",
description="Sauvegarde, essai sur une copie, mise à jour, vérification, et retour arrière si besoin.",
html=fiche(
objectif="mettre à jour un module chez un client sans casser sa base, avec un retour arrière possible à chaque instant.",
intro="Le gérant de Baobab attend la nouvelle version : annulation réservée, paiements surveillés. Tu as tout testé chez toi. Reste le moment délicat : la production. Une procédure écrite, suivie à chaque fois, évite les mauvaises surprises.",
corps=[
("h", "La procédure"),
("tableau", ["Étape", "Commande ou geste", "Si ça va mal"], [
  ["1. Prévenir", "annoncer un créneau calme aux utilisateurs (le soir)", "—"],
  ["2. Sauvegarder", "<code>./sauvegarder.sh</code>", "on n'avance pas sans sauvegarde"],
  ["3. Essayer sur une copie", "<code>odoo db duplicate -n baobab baobab_preprod</code> puis <code>-u</code> du module sur la copie", "corriger avant d'aller plus loin"],
  ["4. Mettre le code", "<code>cd addons &amp;&amp; git pull</code> (la version testée, avec un numéro de version augmenté)", "<code>git checkout</code> de la version d'avant"],
  ["5. Mettre à jour", "<code>docker compose run --rm odoo odoo -d baobab -u baobab_livraison --stop-after-init --no-http</code>", "restaurer la sauvegarde (étape 2)"],
  ["6. Redémarrer et vérifier", "<code>docker compose restart odoo</code>, <code>/web/health</code>, un parcours à la main", "restaurer"],
]),
("p", "Vérifié sur l'installation Docker : la copie neutralisée a pris 2 secondes, la mise à jour du module sur la copie 4,5 secondes (« Modules loaded »)."),
("attention", "Le retour arrière, c'est la sauvegarde", "Une mise à jour peut modifier des tables (nouveaux champs, scripts de migration). Revenir à l'ancien code ne défait pas ces changements : le seul vrai retour arrière, c'est restaurer la sauvegarde faite juste avant (avec <code>odoo db load -f</code>, qui remplace la base). Les saisies faites entre-temps sont perdues : d'où le créneau calme."),
("h", "Ce qui doit être prêt avant"),
("liste", [
  "La <b>version</b> du manifeste augmentée (sinon pas de scripts de migration, et sur Odoo.sh pas de mise à jour).",
  "Les <b>scripts de migration</b> écrits et essayés sur une copie (Bloc 2), surtout si des champs changent de nom.",
  "Les <b>tests</b> verts sur GitHub.",
  "Une note de version pour le client : ce qui change pour lui.",
]),
],
exercice=[
("p", "Sur ton installation Docker, déroule la procédure complète pour passer de ta version du Bloc 4 à celle avec les demandes du travail à rendre. Puis simule un échec (une vue fausse) à l'étape 5, et fais le retour arrière avec la sauvegarde. Note le temps total."),
],
retenir=[
  "Prévenir · sauvegarder · essayer sur une copie · code · -u · vérifier.",
  "Le vrai retour arrière : restaurer la sauvegarde d'avant.",
  "Version augmentée, scripts de migration essayés, tests verts.",
  "Un créneau calme : les saisies faites pendant seraient perdues en cas de retour.",
]),
quiz=[
("Quelle est la première chose à faire avant de mettre à jour un module en production ?", [
  ("Une sauvegarde", V, "Oui : sans elle, aucun retour possible."),
  ("Le -u directement", F, "Non."),
  ("Redémarrer le serveur", F, "Non."),
]),
("La mise à jour a modifié des tables puis échoue. Revenir à l'ancien code suffit-il ?", [
  ("Non : il faut restaurer la sauvegarde faite juste avant", V, "Oui."),
  ("Oui, toujours", F, "Les tables modifiées le restent."),
  ("Oui, après un redémarrage", F, "Non."),
]),
("Pourquoi essayer d'abord la mise à jour sur une copie neutralisée ?", [
  ("Pour découvrir les erreurs avec les vraies données, sans risque pour la production", V, "Oui."),
  ("Pour aller plus vite", F, "Non."),
  ("Parce qu'Odoo l'exige", F, "Non : c'est une bonne pratique."),
]),
]),

# ---------------------------------------------------------------- 5.2.7
dict(code="5.2.7", id=2766, seq=27, minutes=10,
titre="Migrer vers une nouvelle version d'Odoo",
description="Préparer un passage 18 → 19 → 20 : la base, les modules sur mesure et les tests.",
html=fiche(
objectif="préparer le passage d'un client vers une nouvelle version d'Odoo, en sachant ce qui se migre tout seul et ce qui demande ton travail.",
intro="Un client en Odoo 18 veut passer en 20. Deux chantiers très différents : <b>la base</b> (les données, transformées par des scripts) et <b>tes modules sur mesure</b> (le code, que tu dois adapter). Le second est souvent le plus long.",
corps=[
("h", "1. La base"),
("liste", [
  "<b>Édition Enterprise</b> (Online, Odoo.sh, ou serveur sous contrat) : Odoo S.A. fournit un service de migration. La documentation officielle donne, pour un serveur à soi : <code>python &lt;(curl -s https://upgrade.odoo.com/upgrade) test -d &lt;nom de la base&gt; -t &lt;version cible&gt;</code>, qui renvoie une base migrée <b>de test</b>.",
  "<b>Édition Community</b> : pas de service officiel ; la communauté (OCA) maintient le projet OpenUpgrade. Vérifie s'il couvre déjà la version cible avant de promettre une date.",
  "On ne migre jamais directement la production : on obtient une base de test migrée, on la teste, puis on migre la production (documentation : « Request an upgraded test database », tester, signaler, puis migrer la production).",
]),
("h", "2. Tes modules sur mesure"),
("p", "La documentation est claire : une base qui contient des modules sur mesure ne peut pas être migrée tant que ces modules n'existent pas pour la version cible. C'est ton travail. Pour Baobab Livraison de 18 vers 20, tout ce que tu as vu dans les encadrés « Selon ta version » :"),
("tableau", ["À changer", "Odoo 18", "Odoo 20"], [
  ["Droits", "<code>ir.model.access.csv</code> + <code>ir.rule</code>", "<code>ir.access.csv</code> (avec domain)"],
  ["Groupes", "<code>category_id</code>, <code>users</code>", "<code>privilege_id</code>, <code>user_ids</code>"],
  ["Contraintes SQL", "<code>_sql_constraints</code> ou <code>models.Constraint</code>", "<code>models.Constraint</code> seulement (l'ancien est ignoré)"],
  ["Paramètres système", "<code>get_param</code>", "<code>get_str</code> / <code>get_int</code>"],
  ["Rapports", "<code>report_file</code> accepté", "<code>report_file</code> refusé ; <code>t-esc</code> muet"],
  ["Interface web", "OWL 2 (<code>useState</code>)", "OWL 3 (<code>proxy</code>, <code>useProps</code>, <code>this.</code>)"],
  ["API externe", "XML-RPC / JSON-RPC", "JSON-2 (les anciennes dépréciées)"],
]),
("p", "Version du manifeste : <code>18.0.x.y.z</code> devient <code>20.0.1.0.0</code> ; une branche Git par version (<code>18.0</code>, <code>20.0</code>)."),
("h", "3. Tester"),
("liste", [
  "Les tests automatiques du module, sur la base migrée de test.",
  "Les parcours métier avec le client (une journée de travail type).",
  "Les rapports PDF, les e-mails, les intégrations (paiement, API) en mode test.",
]),
("attention", "Une version à la fois ?", "La documentation indique qu'une migration peut sauter des versions (exemple donné : de 18.0 à 20.0). Mais plus l'écart est grand, plus le travail sur le code est important : estime-le module par module avant de chiffrer."),
],
exercice=[
("p", "Prends ton module du Bloc 4 et liste tout ce qu'il faudrait changer pour le faire tourner en Odoo 18 (le chemin inverse). Puis estime en jours le passage d'un client de 18 à 20 qui aurait trois modules comme Baobab, en séparant : base, code, tests, accompagnement."),
],
retenir=[
  "Deux chantiers : la base (scripts de migration) et les modules sur mesure (ton code).",
  "Enterprise : service de migration d'Odoo S.A. ; Community : OpenUpgrade (OCA), à vérifier.",
  "Toujours une base migrée de test d'abord.",
  "Les encadrés « Selon ta version » = ta liste de travail.",
]),
quiz=[
("Une base avec des modules sur mesure peut-elle être migrée avant que ces modules soient adaptés ?", [
  ("Non : les modules doivent d'abord exister pour la version cible", V, "Oui (documentation officielle)."),
  ("Oui, Odoo les adapte tout seul", F, "Non."),
  ("Oui, ils sont ignorés", F, "Non."),
]),
("Un client Odoo Community veut passer de 18 à 20. Que vérifier en premier pour la base ?", [
  ("Si OpenUpgrade couvre déjà cette version", V, "Oui : le service officiel concerne l'Enterprise."),
  ("Le prix d'Odoo.sh", F, "Ce n'est pas la question."),
  ("Rien, c'est automatique", F, "Non."),
]),
("Ton module 18.0 utilise _sql_constraints. Que se passe-t-il en Odoo 20 ?", [
  ("Les contraintes sont ignorées (simple avertissement) : il faut passer à models.Constraint", V, "Oui (vérifié au Bloc 2)."),
  ("Elles marchent comme avant", F, "Non."),
  ("Le module refuse de s'installer", F, "Non : c'est justement le piège."),
]),
]),
]
