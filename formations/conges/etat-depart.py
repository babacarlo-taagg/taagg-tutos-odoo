"""Remet la base de tournage dans l'état de départ d'une capsule de la formation Congés (par l'API, jamais à l'écran).

Usage : python3 formations/conges/etat-depart.py CGE-01
Réutilise la connexion de formations/comptabilite/etat-depart.py (même base, mêmes accès dans le .env).
"""
import importlib.util
import pathlib
import sys

_ICI = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('compta', _ICI.parent / 'comptabilite' / 'etat-depart.py')
_compta = importlib.util.module_from_spec(_spec)
_argv, sys.argv = sys.argv, ['x']
_spec.loader.exec_module(_compta)
sys.argv = _argv
odoo = _compta.odoo
SOCIETE = _compta.SOCIETE
FR = {'lang': 'fr_FR', 'allowed_company_ids': [SOCIETE]}


MARQUE = 'Formation CGE'  # repère des données d'exemple (champ name / notes), pour les retrouver et les remettre en état


def employe(nom):
    return odoo('hr.employee', 'search', [['name', '=', nom]], context=FR)[0]


def donnees_de_base():
    # décor commun aux capsules CGE : 24 jours de congés payés 2026 pour six employés, deux congés validés et deux demandes
    # en attente en décembre 2026 ; idempotent (refait seulement ce qui manque ou a bougé)
    cp = odoo('hr.leave.type', 'search', [['name', '=', 'Congés payés']], context=FR)[0]
    maladie = odoo('hr.leave.type', 'search', [['name', '=', 'Congé maladie']], context=FR)[0]
    for nom in ('Amy BA', 'Awa CISSE', 'Fatou NDIAYE', 'Ibrahim SOW', 'Modou GUEYE', 'Ousmane NDOYE'):
        e = employe(nom)
        if not odoo('hr.leave.allocation', 'search', [['employee_id', '=', e], ['name', '=', MARQUE + ' — congés payés 2026']], context=FR):
            a = odoo('hr.leave.allocation', 'create', {'name': MARQUE + ' — congés payés 2026', 'employee_id': e,
                                                      'holiday_status_id': cp, 'number_of_days': 24,
                                                      'date_from': '2026-01-01', 'date_to': '2026-12-31'}, context=FR)
            odoo('hr.leave.allocation', 'action_approve', [a], context=FR)
    conges = [('Fatou NDIAYE', cp, '2026-12-14', '2026-12-18', 'validate'),
              ('Modou GUEYE', cp, '2026-12-21', '2026-12-23', 'validate'),
              ('Ousmane NDOYE', cp, '2026-12-28', '2026-12-31', 'confirm'),
              ('Awa CISSE', maladie, '2026-12-07', '2026-12-08', 'confirm')]
    for nom, type_, debut, fin, etat in conges:
        e = employe(nom)
        trouve = odoo('hr.leave', 'search_read', [['employee_id', '=', e], ['private_name', '=', MARQUE]], fields=['state'], context=FR)
        if trouve and trouve[0]['state'] == etat:
            continue
        for t in trouve:
            if t['state'] not in ('draft', 'confirm', 'refuse', 'cancel'):
                odoo('hr.leave', 'action_refuse', [t['id']], context=FR)
            odoo('hr.leave', 'unlink', [t['id']], context=FR)
        c = odoo('hr.leave', 'create', {'employee_id': e, 'holiday_status_id': type_, 'request_date_from': debut,
                                        'request_date_to': fin, 'private_name': MARQUE}, context=FR)
        if etat == 'validate':
            for methode in ('action_approve', 'action_validate'):
                if odoo('hr.leave', 'read', [c], ['state'], context=FR)[0]['state'] == 'validate':
                    break
                odoo('hr.leave', methode, [c], context=FR)
    return odoo('hr.leave', 'search_read', [['private_name', '=', MARQUE]], fields=['employee_id', 'state', 'request_date_from'], context=FR)


def cge_01():
    # tour d'horizon : lecture seule, sur le décor commun
    return donnees_de_base()


def cge_02():
    # supprime le type créé pendant la capsule (et ses demandes éventuelles)
    for t in odoo('hr.leave.type', 'search', [['name', '=', 'Permission exceptionnelle'], ['active', 'in', [True, False]]], context=FR):
        for c in odoo('hr.leave', 'search_read', [['holiday_status_id', '=', t]], fields=['state'], context=FR):
            if c['state'] not in ('draft', 'confirm', 'refuse', 'cancel'):
                odoo('hr.leave', 'action_refuse', [c['id']], context=FR)
            odoo('hr.leave', 'unlink', [c['id']], context=FR)
        odoo('hr.leave.type', 'unlink', [t], context=FR)
    return donnees_de_base()


CAPSULES = {'CGE-01': cge_01, 'CGE-02': cge_02}

if __name__ == '__main__':
    code = sys.argv[1] if len(sys.argv) > 1 else ''
    if code not in CAPSULES:
        sys.exit(f"Capsule inconnue : {code} (connues : {', '.join(CAPSULES)})")
    print(code, 'prête :', CAPSULES[code]())
