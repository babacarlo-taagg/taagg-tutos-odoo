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


def cge_01():
    # tour d'horizon : lecture seule, rien à remettre
    return 'rien à remettre (lecture seule)'


CAPSULES = {'CGE-01': cge_01}

if __name__ == '__main__':
    code = sys.argv[1] if len(sys.argv) > 1 else ''
    if code not in CAPSULES:
        sys.exit(f"Capsule inconnue : {code} (connues : {', '.join(CAPSULES)})")
    print(code, 'prête :', CAPSULES[code]())
