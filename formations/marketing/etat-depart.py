"""Remet la base de tournage dans l'état de départ d'une capsule Marketing (MKT-xx), par l'API (jamais à l'écran).

Usage : python3 formations/marketing/etat-depart.py MKT-01              montre ce qui serait défait, ne touche à rien
        python3 formations/marketing/etat-depart.py MKT-01 --oui        défait (accord permanent de Babacar pour ce
                                                                        que les capsules créent)
        python3 formations/marketing/etat-depart.py MKT-01 --preparer   crée seulement ce qui manque, ne retire rien

Ne défait QUE ce que les capsules Marketing créent depuis le 19/12/2026 : la liste « Clients fidèles Médina », les
contacts de diffusion aux adresses fictives @example.com, et les adresses @example.com mises en liste noire.
Jamais la liste « Newsletter » ni son contact.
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
    # et met une adresse en liste noire. État de départ : rien de tout cela.
    retirer('mail.blacklist', odoo('mail.blacklist', 'search', [['email', '=like', f'%@{DOMAINE}']],
                                   context={'active_test': False}), 'adresse(s) en liste noire')
    retirer('mailing.contact', chercher('mailing.contact', [['email', '=like', f'%@{DOMAINE}']]), 'contact(s) de diffusion')
    retirer('mailing.list', chercher('mailing.list', [['name', '=', LISTE]]), f'liste « {LISTE} »')
    return 'aucune liste « Clients fidèles Médina », aucun contact @example.com'


def preparer_mkt01():
    return 'rien à préparer'


CAPSULES = {'MKT-01': mkt_01}
PREPARATIONS = {'MKT-01': preparer_mkt01}

if __name__ == '__main__':
    code = next((a for a in sys.argv[1:] if not a.startswith('--')), '')
    if code not in CAPSULES:
        sys.exit(f"Capsule inconnue : {code} (connues : {', '.join(CAPSULES)})")
    if PREPARER:
        print(code, '— préparation (création seulement) :', PREPARATIONS[code]())
        sys.exit(0)
    print(code, '— ' + ('remise à zéro' if OUI else "aperçu (rien n'est modifié ; ajouter --oui pour défaire)"))
    print(code, 'prête :', CAPSULES[code]())
