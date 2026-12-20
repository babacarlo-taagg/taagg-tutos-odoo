"""Remet la base de tournage dans l'état de départ d'une capsule Marketing (MKT-xx), par l'API (jamais à l'écran).

Usage : python3 formations/marketing/etat-depart.py MKT-01              montre ce qui serait défait, ne touche à rien
        python3 formations/marketing/etat-depart.py MKT-01 --oui        défait (accord permanent de Babacar pour ce
                                                                        que les capsules créent)
        python3 formations/marketing/etat-depart.py MKT-01 --preparer   crée seulement ce qui manque, ne retire rien

Ne défait QUE ce que les capsules Marketing créent depuis le 19/12/2026 : la liste « Clients fidèles Médina », les
contacts de diffusion aux adresses fictives @example.com, et les adresses @example.com mises en liste noire.
Les campagnes créées par les capsules (sauf le modèle « Modèle Délices de Maïmouna ») sont annulées puis retirées
avant tout envoi. Jamais la liste « Newsletter » ni son contact.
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
    # MKT-02 et suivantes : les campagnes créées à l'écran (jamais le modèle). Une campagne planifiée est d'abord
    # annulée, pour qu'aucun e-mail ne parte.
    ids = chercher('mailing.mailing', [['subject', '!=', MODELE]])
    if ids and OUI:
        planifiees = odoo('mailing.mailing', 'search', [['id', 'in', ids], ['state', '=', 'in_queue']])
        if planifiees:
            odoo('mailing.mailing', 'action_cancel', planifiees)
    retirer('mailing.mailing', ids, 'campagne(s)')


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


CAPSULES = {'MKT-01': mkt_01, 'MKT-02': mkt_02}
PREPARATIONS = {'MKT-01': preparer_mkt01, 'MKT-02': preparer_mkt02}

if __name__ == '__main__':
    code = next((a for a in sys.argv[1:] if not a.startswith('--')), '')
    if code not in CAPSULES:
        sys.exit(f"Capsule inconnue : {code} (connues : {', '.join(CAPSULES)})")
    if PREPARER:
        print(code, '— préparation (création seulement) :', PREPARATIONS[code]())
        sys.exit(0)
    print(code, '— ' + ('remise à zéro' if OUI else "aperçu (rien n'est modifié ; ajouter --oui pour défaire)"))
    print(code, 'prête :', CAPSULES[code]())
