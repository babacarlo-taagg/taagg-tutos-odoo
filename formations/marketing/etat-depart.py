"""Remet la base de tournage dans l'état de départ d'une capsule Marketing (MKT-xx), par l'API (jamais à l'écran).

Usage : python3 formations/marketing/etat-depart.py MKT-01              montre ce qui serait défait, ne touche à rien
        python3 formations/marketing/etat-depart.py MKT-01 --oui        défait (accord permanent de Babacar pour ce
                                                                        que les capsules créent)
        python3 formations/marketing/etat-depart.py MKT-01 --preparer   crée seulement ce qui manque, ne retire rien

Ne défait QUE ce que les capsules Marketing créent depuis le 19/12/2026 : la liste « Clients fidèles Médina », les
contacts de diffusion aux adresses fictives @example.com, et les adresses @example.com mises en liste noire.
Les campagnes créées par les capsules (sauf le modèle « Modèle Délices de Maïmouna ») sont annulées puis retirées
avant tout envoi, avec leurs liens suivis et les campagnes « Test A/B : … » de MKT-03. Pour MKT-03, la campagne
« Douceurs » est marquée envoyée et ses résultats sont écrits par l'API : aucun e-mail ne part. Jamais la liste « Newsletter » ni son contact.
Lit ODOO_URL, ODOO_BASE, ODOO_LOGIN et ODOO_MOT_DE_PASSE dans l'environnement, sinon dans le .env du projet.
"""
import json
import os
import pathlib
import sys
import urllib.request

ICI = pathlib.Path(__file__).resolve().parents[2]
ENV = {}
if (ICI / '.env').exists():
    ENV = dict(l.split('=', 1) for l in (ICI / '.env').read_text().splitlines() if '=' in l and not l.startswith('#'))
    ENV = {k.strip(): v.split('#')[0].strip() for k, v in ENV.items()}
ENV.update({k: v for k, v in os.environ.items() if k.startswith('ODOO_')})
ENV.setdefault('ODOO_BASE', 'edu-correction-les-delices-de-maimouna')
INSTALLATION = '2026-12-19 00:00:00'  # début de la formation : rien de plus ancien n'est touché
LISTE = 'Clients fidèles Médina'
MODELE = 'Modèle Délices de Maïmouna'  # modèle d'e-mail « favori », préparé par l'API (MKT-02)
CONTACTS = [('Awa Sarr', 'awa.sarr'), ('Moussa Ndoye', 'moussa.ndoye'), ('Mariama Sow', 'mariama.sow'),
            ('Ibrahima Fall', 'ibrahima.fall'), ('Aïssatou Ba', 'aissatou.ba')]
DOMAINE = 'example.com'  # adresses fictives, réservées : aucun e-mail ne peut partir vers de vraies personnes
OUI = '--oui' in sys.argv
PREPARER = '--preparer' in sys.argv


def appel(service, methode, *args):
    corps = {'jsonrpc': '2.0', 'method': 'call', 'params': {'service': service, 'method': methode, 'args': args}}
    req = urllib.request.Request(ENV['ODOO_URL'] + '/jsonrpc', json.dumps(corps).encode(), {'Content-Type': 'application/json'})
    rep = json.load(urllib.request.urlopen(req, timeout=60))
    if 'error' in rep:
        sys.exit('Odoo a refusé : ' + rep['error']['data'].get('message', str(rep['error'])))
    return rep.get('result')


UID = appel('common', 'authenticate', ENV['ODOO_BASE'], ENV['ODOO_LOGIN'], ENV['ODOO_MOT_DE_PASSE'], {})


def odoo(modele, methode, *args, **kw):
    return appel('object', 'execute_kw', ENV['ODOO_BASE'], UID, ENV['ODOO_MOT_DE_PASSE'], modele, methode, list(args), kw)


def chercher(modele, domaine):
    return odoo(modele, 'search', domaine + [['create_date', '>', INSTALLATION]], context={'active_test': False})


def retirer(modele, ids, quoi):
    """Montre ce qui serait retiré ; ne le retire qu'avec --oui."""
    if not ids:
        return
    noms = [r['display_name'] for r in odoo(modele, 'read', ids, fields=['display_name'])]
    print(('  RETIRÉ  ' if OUI else '  à retirer  ') + f'{quoi} ({modele}) : ' + ' ; '.join(noms))
    if OUI:
        odoo(modele, 'unlink', ids)


def mkt_01():
    # MKT-01 crée à l'écran la liste, un contact à la main (Awa Sarr), en importe quatre, désinscrit Moussa Ndoye
    # et met une adresse en liste noire. État de départ : rien de tout cela (ni campagne des capsules suivantes).
    campagnes()
    retirer('mail.blacklist', odoo('mail.blacklist', 'search', [['email', '=like', f'%@{DOMAINE}']],
                                   context={'active_test': False}), 'adresse(s) en liste noire')
    retirer('mailing.contact', chercher('mailing.contact', [['email', '=like', f'%@{DOMAINE}']]), 'contact(s) de diffusion')
    retirer('mailing.list', chercher('mailing.list', [['name', '=', LISTE]]), f'liste « {LISTE} »')
    return 'aucune liste « Clients fidèles Médina », aucun contact @example.com'


def preparer_mkt01():
    return 'rien à préparer'


def campagnes():
    # MKT-02 et suivantes : les campagnes créées à l'écran (jamais le modèle ni les e-mails du parcours). Une campagne
    # planifiée est d'abord annulée, pour qu'aucun e-mail ne parte.
    parcours()
    ids = chercher('mailing.mailing', [['subject', 'not in', [MODELE] + [p[0] for p in PARCOURS]]])
    if ids and OUI:
        planifiees = odoo('mailing.mailing', 'search', [['id', 'in', ids], ['state', '=', 'in_queue']])
        if planifiees:
            odoo('mailing.mailing', 'action_cancel', planifiees)
    if ids:
        retirer('link.tracker', odoo('link.tracker', 'search', [['mass_mailing_id', 'in', ids]]), 'lien(s) suivis')
    retirer('mailing.mailing', ids, 'campagne(s)')
    # MKT-03 : « Créer une version alternative » crée une campagne de suivi « Test A/B : … »
    retirer('utm.campaign', chercher('utm.campaign', [['name', '=like', 'Test A/B :%']]), 'campagne(s) de test A/B')


def mkt_02():
    # MKT-02 écrit à l'écran la campagne « Douceurs de fin d'année » à partir du modèle, l'envoie en test au compte
    # formateur, puis la planifie. État de départ : la liste de MKT-01 et le modèle, aucune campagne.
    campagnes()
    return preparer_mkt02()


def preparer_mkt02():
    if not (OUI or PREPARER):
        return 'liste de MKT-01 et modèle à préparer si absents'
    liste = chercher('mailing.list', [['name', '=', LISTE]])
    if not liste:
        liste = [odoo('mailing.list', 'create', {'name': LISTE, 'is_public': True})]
    for nom, adresse in CONTACTS:
        email = f'{adresse}@{DOMAINE}'
        if not chercher('mailing.contact', [['email', '=', email]]):
            odoo('mailing.contact', 'create', {'name': nom, 'email': email, 'list_ids': [[6, 0, liste]]})
    moussa = odoo('mailing.subscription', 'search', [['contact_id.email', '=', f'moussa.ndoye@{DOMAINE}'],
                                                      ['list_id', '=', liste[0]]])
    trop = odoo('mailing.subscription.optout', 'search', [['name', 'ilike', 'too many']], context={'lang': 'en_US'})
    odoo('mailing.subscription', 'write', moussa, {'opt_out': True, 'opt_out_reason_id': trop[0]})
    if not odoo('mail.blacklist', 'search', [['email', '=', f'ibrahima.fall@{DOMAINE}']]):
        avis = odoo('mailing.subscription.optout', 'search', [['name', 'ilike', 'changed my mind']], context={'lang': 'en_US'})
        odoo('mail.blacklist', 'create', {'email': f'ibrahima.fall@{DOMAINE}', 'opt_out_reason_id': avis[0]})
    if not chercher('mailing.mailing', [['subject', '=', MODELE]]):
        corps = json.loads((ICI / 'formations' / 'marketing' / 'modele-maimouna.json').read_text())
        modele = odoo('ir.model', 'search', [['model', '=', 'mailing.list']])
        odoo('mailing.mailing', 'create', {'subject': MODELE, 'favorite': True, 'mailing_model_id': modele[0],
                                           'body_arch': corps['body_arch'], 'body_html': corps['body_html']})
    return f'liste « {LISTE} » (5 contacts, Moussa désinscrit, Ibrahima en liste noire) et modèle prêts'


# MKT-03 : la liste a grandi (37 clients fictifs de plus) et la campagne « Douceurs » est marquée comme envoyée,
# avec des résultats écrits par l'API (aucun e-mail ne part : les « envois » sont de simples lignes de suivi).
AUTRES = ['Fatou Diop', 'Cheikh Ndiaye', 'Khady Faye', 'Ousmane Diallo', 'Ndèye Gueye', 'Abdoulaye Sy', 'Coumba Thiam',
          'Mamadou Ba', 'Astou Mbaye', 'Babacar Cissé', 'Rokhaya Kane', 'Modou Seck', 'Dieynaba Sall', 'Pape Niang',
          'Seynabou Diouf', 'Alioune Camara', 'Maimouna Touré', 'Lamine Dieng', 'Binta Sarr', 'Saliou Mbengue',
          'Yacine Ndour', 'Ibou Wade', 'Adja Fall', 'Omar Diagne', 'Penda Sène', 'Malick Gaye', 'Aminata Kébé',
          'Serigne Lo', 'Nogaye Diatta', 'Assane Badji', 'Oumou Bâ', 'Thierno Sow', 'Sokhna Mané', 'Amadou Tall',
          'Marième Cissé', 'Idrissa Ndao', 'Daba Faye']
SUJET = "Douceurs de fin d'année au comptoir Médina"
TITRE = "Les douceurs de fin d'année"
MESSAGE = ("Pour les fêtes, le comptoir Médina prépare du thiakry, des fatayas et des gâteaux à partager. "
           "Commandez avant le 30 décembre : nous vous les gardons au comptoir.")
BOUTIQUE = 'https://edu-correction-les-delices-de-maimouna.odoo.com/shop'
ENVOI = '2026-12-16 10:00:00'  # date (UTC) affichée pour l'envoi fictif


def adresse(nom):
    import unicodedata
    simple = unicodedata.normalize('NFKD', nom).encode('ascii', 'ignore').decode().lower()
    return simple.replace(' ', '.') + '@' + DOMAINE


def mkt_03():
    # MKT-03 lit les résultats de la campagne et regarde l'onglet Tests A/B d'une copie. État de départ : la liste de
    # MKT-01 agrandie, la campagne « Douceurs » envoyée (fictivement) avec ses résultats, aucune autre campagne.
    campagnes()
    return preparer_mkt03()


def preparer_mkt03():
    if not (OUI or PREPARER):
        return 'liste agrandie et campagne « envoyée » à préparer'
    preparer_mkt02()
    liste = chercher('mailing.list', [['name', '=', LISTE]])
    for nom in AUTRES:
        if not chercher('mailing.contact', [['email', '=', adresse(nom)]]):
            odoo('mailing.contact', 'create', {'name': nom, 'email': adresse(nom), 'list_ids': [[6, 0, liste]]})
    if chercher('mailing.mailing', [['subject', '=', SUJET], ['state', '=', 'done']]):
        return 'déjà prête'
    corps = json.loads((ICI / 'formations' / 'marketing' / 'modele-maimouna.json').read_text())['body_arch']
    corps = corps.replace('Votre titre', TITRE).replace('Votre message.', MESSAGE)
    modele = odoo('ir.model', 'search', [['model', '=', 'mailing.list']])
    m = odoo('mailing.mailing', 'create', {
        'subject': SUJET, 'preview': 'Thiakry, fatayas et gâteaux de fête : commandez avant le 30.',
        'mailing_model_id': modele[0], 'contact_list_ids': [[6, 0, liste]], 'body_arch': corps, 'body_html': corps},
        context={'lang': 'fr_FR'})
    lien = odoo('link.tracker', 'create', {'url': BOUTIQUE, 'title': 'VOIR LA BOUTIQUE', 'mass_mailing_id': m})
    contacts = odoo('mailing.contact', 'search_read', [['list_ids', 'in', liste]], fields=['email'], order='id')
    exclus = {f'moussa.ndoye@{DOMAINE}': 'mail_optout', f'ibrahima.fall@{DOMAINE}': 'mail_bl'}
    envoyes = [c for c in contacts if c['email'] not in exclus]
    # 40 envois : 2 rebonds, 38 reçus dont 24 ouverts, 9 clics sur le bouton, 3 réponses
    for i, c in enumerate(contacts):
        t = {'mass_mailing_id': m, 'model': 'mailing.contact', 'res_id': c['id'], 'email': c['email'], 'trace_type': 'mail'}
        if c['email'] in exclus:
            t.update(trace_status='cancel', failure_type=exclus[c['email']])
        else:
            n = envoyes.index(c)
            t['sent_datetime'] = ENVOI
            if n >= 38:
                t.update(trace_status='bounce', failure_type='mail_bounce')
                odoo('mailing.contact', 'write', [c['id']], {'message_bounce': 1})
            elif n < 24:
                t.update(trace_status='reply' if n < 3 else 'open', open_datetime='2026-12-16 1%d:%02d:00' % (n % 8 + 1, (n * 7) % 60))
                if n < 3:
                    t['reply_datetime'] = '2026-12-16 1%d:30:00' % (n + 2)
                if n < 9:
                    t['links_click_datetime'] = t['open_datetime']
            else:
                t['trace_status'] = 'sent'
        trace = odoo('mailing.trace', 'create', t)
        if t.get('links_click_datetime'):
            odoo('link.tracker.click', 'create', {'link_id': lien, 'mailing_trace_id': trace, 'mass_mailing_id': m})
    odoo('mailing.mailing', 'write', [m], {'state': 'done', 'sent_date': ENVOI}, context={'lang': 'fr_FR'})
    return f'liste de {len(contacts)} contacts, campagne « {SUJET} » envoyée (fictivement) avec ses résultats'


# MKT-04 : le parcours de bienvenue (Marketing Automation). Ses deux e-mails et le filtre favori sur la liste sont
# préparés par l'API ; la campagne automatisée est construite à l'écran, jamais lancée.
FILTRE = 'Clients fidèles Médina'
PARCOURS = [('Bienvenue chez Les Délices de Maïmouna', 'Bienvenue parmi nos clients fidèles',
             'Merci de nous suivre. Chaque mois, nous vous écrirons pour nos nouveautés et nos douceurs de saison, '
             'jamais plus.'),
            ('Votre douceur de bienvenue vous attend', 'Une douceur vous attend au comptoir',
             'Passez au comptoir Médina avec ce message : un fataya vous est offert pour votre première commande.')]
ACTIVITES = ['E-mail de bienvenue', 'Relance à 3 jours']


def parcours():
    # les campagnes automatisées créées à l'écran (jamais lancées), leur campagne de suivi et les sources des activités ;
    # pour MKT-05 : le devis et la piste rattachés au parcours, la cliente fictive et le contact d'essai du formateur
    retirer('sale.order', chercher('sale.order', [['partner_id.email', '=like', f'%@{DOMAINE}']]), 'devis')
    retirer('crm.lead', chercher('crm.lead', [['email_from', '=like', f'%@{DOMAINE}']]), 'piste(s)')
    retirer('res.partner', chercher('res.partner', [['email', '=like', f'%@{DOMAINE}']]), 'cliente(s) fictive(s)')
    retirer('mailing.contact', chercher('mailing.contact', [['email', '=', ESSAI[1]]]), "contact d'essai")
    ids = chercher('marketing.campaign', [])
    if ids and OUI:
        lancees = odoo('marketing.campaign', 'search', [['id', 'in', ids], ['state', '=', 'running']])
        if lancees:
            odoo('marketing.campaign', 'action_stop', lancees)
    noms = [c['title'] for c in odoo('marketing.campaign', 'read', ids, fields=['title'])] if ids else []
    retirer('marketing.campaign', ids, 'campagne(s) automatisée(s)')
    if noms:
        retirer('utm.campaign', chercher('utm.campaign', [['name', 'in', noms]]), 'campagne(s) de suivi')
    retirer('utm.source', chercher('utm.source', [['name', 'in', ACTIVITES]]), 'source(s) des activités')


def mkt_04():
    # MKT-04 construit à l'écran la campagne automatisée « Bienvenue au comptoir Médina » (cible : contacts de la
    # liste, filtre favori) : un e-mail de bienvenue, puis une relance à 3 jours s'il n'est pas ouvert. Jamais lancée.
    campagnes()
    return preparer_mkt04()


def preparer_mkt04():
    if not (OUI or PREPARER):
        return 'liste, filtre favori et e-mails du parcours à préparer si absents'
    preparer_mkt02()
    contact = odoo('ir.model', 'search', [['model', '=', 'mailing.contact']])
    if not chercher('mailing.filter', [['name', '=', FILTRE]]):
        odoo('mailing.filter', 'create', {'name': FILTRE, 'mailing_model_id': contact[0],
                                          'mailing_domain': f'[("list_ids.name", "=", "{LISTE}")]'})
    corps = json.loads((ICI / 'formations' / 'marketing' / 'modele-maimouna.json').read_text())['body_arch']
    for sujet, titre, message in PARCOURS:
        if not chercher('mailing.mailing', [['subject', '=', sujet]]):
            b = corps.replace('Votre titre', titre).replace('Votre message.', message)
            odoo('mailing.mailing', 'create', {'subject': sujet, 'mailing_model_id': contact[0],
                                               'use_in_marketing_automation': True, 'body_arch': b, 'body_html': b},
                 context={'lang': 'fr_FR'})
    return 'liste, filtre favori « Clients fidèles Médina » et les deux e-mails du parcours prêts ; aucune campagne automatisée'


# MKT-05 : le parcours de MKT-04 recréé par l'API (jamais lancé), un contact d'essai à l'adresse du compte formateur
# (seule adresse qui reçoit le test), et une piste + un devis (brouillon, jamais envoyé) rattachés au parcours par
# les champs de suivi (campagne, source, support), pour une cliente fictive @example.com.
ESSAI = ('Essai Formateur TAAGG', 'formateur.tuto@taagg-gui.com')
CAMPAGNE_AUTO = 'Bienvenue au comptoir Médina'


def mkt_05():
    # MKT-05 lance un TEST du parcours sur le contact d'essai (un seul e-mail, vers le compte formateur), suit le
    # participant, puis montre la piste et le devis rattachés au parcours. Le parcours n'est jamais lancé.
    campagnes()
    return preparer_mkt05()


def preparer_mkt05():
    if not (OUI or PREPARER):
        return "parcours, contact d'essai, piste et devis à préparer"
    preparer_mkt04()
    fr = {'lang': 'fr_FR'}
    liste = chercher('mailing.list', [['name', '=', LISTE]])
    if not chercher('mailing.contact', [['email', '=', ESSAI[1]]]):
        odoo('mailing.contact', 'create', {'name': ESSAI[0], 'email': ESSAI[1], 'list_ids': [[6, 0, liste]]})
    if chercher('marketing.campaign', [['title', '=', CAMPAGNE_AUTO]]):
        return 'déjà prête'
    contact = odoo('ir.model', 'search', [['model', '=', 'mailing.contact']])
    filtre = odoo('mailing.filter', 'search_read', [['name', '=', FILTRE]], fields=['mailing_domain'])[0]
    c = odoo('marketing.campaign', 'create', {
        'title': CAMPAGNE_AUTO, 'name': CAMPAGNE_AUTO, 'model_id': contact[0], 'mailing_filter_id': filtre['id'],
        'domain': filtre['mailing_domain']}, context=fr)
    mails = [odoo('mailing.mailing', 'search', [['subject', '=', p[0]]])[0] for p in PARCOURS]
    a1 = odoo('marketing.activity', 'create', {'campaign_id': c, 'name': ACTIVITES[0], 'activity_type': 'email',
                                               'mass_mailing_id': mails[0], 'interval_number': 0,
                                               'interval_type': 'hours', 'trigger_type': 'begin'}, context=fr)
    odoo('marketing.activity', 'create', {'campaign_id': c, 'name': ACTIVITES[1], 'activity_type': 'email',
                                          'mass_mailing_id': mails[1], 'interval_number': 3, 'interval_type': 'days',
                                          'trigger_type': 'mail_not_open', 'parent_id': a1}, context=fr)
    suivi = odoo('marketing.activity', 'read', [a1], fields=['source_id', 'utm_campaign_id'])[0]
    email = odoo('utm.medium', 'search', [['name', '=', 'Email']])
    utm = {'campaign_id': suivi['utm_campaign_id'][0], 'source_id': suivi['source_id'][0], 'medium_id': email[0]}
    awa = odoo('res.partner', 'create', {'name': 'Awa Sarr', 'email': f'awa.sarr@{DOMAINE}'})
    piste = odoo('crm.lead', 'create', dict(utm, name='Baptême : 40 fatayas et un gâteau', partner_id=awa,
                                    email_from=f'awa.sarr@{DOMAINE}', type='opportunity', expected_revenue=30339, iap_enrich_done=True),
         context=fr)
    fataya = odoo('product.product', 'search', [['name', '=', 'Fataya'], ['sale_ok', '=', True]], limit=1)
    gateau = odoo('product.product', 'search', [['name', '=', "Gâteau d'anniversaire"], ['sale_ok', '=', True]],
                  limit=1, context=fr)
    odoo('sale.order', 'create', dict(utm, partner_id=awa, opportunity_id=piste, order_line=[
        [0, 0, {'product_id': fataya[0], 'product_uom_qty': 40}], [0, 0, {'product_id': gateau[0], 'product_uom_qty': 1}]]),
         context=fr)
    return "parcours « Bienvenue au comptoir Médina » (jamais lancé), contact d'essai, piste et devis d'Awa Sarr prêts"


CAPSULES = {'MKT-01': mkt_01, 'MKT-02': mkt_02, 'MKT-03': mkt_03, 'MKT-04': mkt_04, 'MKT-05': mkt_05}
PREPARATIONS = {'MKT-01': preparer_mkt01, 'MKT-02': preparer_mkt02, 'MKT-03': preparer_mkt03, 'MKT-04': preparer_mkt04,
                'MKT-05': preparer_mkt05}

if __name__ == '__main__':
    code = next((a for a in sys.argv[1:] if not a.startswith('--')), '')
    if code not in CAPSULES:
        sys.exit(f"Capsule inconnue : {code} (connues : {', '.join(CAPSULES)})")
    if PREPARER:
        print(code, '— préparation (création seulement) :', PREPARATIONS[code]())
        sys.exit(0)
    print(code, '— ' + ('remise à zéro' if OUI else "aperçu (rien n'est modifié ; ajouter --oui pour défaire)"))
    print(code, 'prête :', CAPSULES[code]())
