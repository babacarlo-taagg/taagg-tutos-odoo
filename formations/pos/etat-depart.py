"""Remet la base de tournage dans l'état de départ d'une capsule Point de Vente (POS-xx), par l'API (jamais à l'écran).

Usage : python3 formations/pos/etat-depart.py POS-01              montre ce qui serait défait, ne touche à rien
        python3 formations/pos/etat-depart.py POS-01 --oui        défait (accord permanent de Babacar pour ce que
                                                                  les capsules créent)
        python3 formations/pos/etat-depart.py POS-01 --preparer   crée seulement ce qui manque, ne retire rien

Ne défait QUE ce que les capsules POS créent, tout étant postérieur à l'installation du Point de Vente (17/11/2026) :
le point de vente « Comptoir Médina », les modes de paiement (il n'en existait aucun avant), les journaux créés par
Odoo à la première caisse (« Point de Vente », « Espèces ») et ceux préparés pour le comptoir (« Wave Comptoir »,
« Orange Money Comptoir »), avec leurs comptes. Jamais les journaux « Caisse boutique », « Wave », « Bank » ni les
produits existants. Les écritures des sessions clôturées (POS-04 et suivantes) restent (choix de Babacar, 28/11).
Travaille avec le compte « Formateur TAAGG » (droits Point de Vente / Administrateur, ajoutés le 28/11).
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
INSTALLATION = '2026-11-17 00:00:00'  # rien de ce qui est plus ancien n'est touché
CAISSE = 'Comptoir Médina'
JOURNAUX_ODOO = ['Point de Vente', 'Espèces']  # créés par Odoo à la première caisse
JOURNAUX_COMPTOIR = [('Wave Comptoir', 'WAVC'), ('Orange Money Comptoir', 'OMC')]  # préparés par l'API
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


def journaux(noms):
    return chercher('account.journal', [['name', 'in', noms]])


def pos_01():
    # POS-01 crée à l'écran le point de vente (Odoo ajoute alors les journaux « Point de Vente » et « Espèces » et
    # 3 modes de paiement), retire « Carte » et « Compte client », ajoute Wave et Orange Money.
    # État de départ : aucun point de vente, aucun mode de paiement ; les 2 journaux « Comptoir » existent.
    retirer('pos.config', chercher('pos.config', []), 'points de vente')
    retirer('pos.payment.method', chercher('pos.payment.method', []), 'modes de paiement')
    ids = journaux(JOURNAUX_ODOO)
    comptes = [j['default_account_id'][0] for j in odoo('account.journal', 'read', ids, fields=['default_account_id'])
               if j['default_account_id']]
    retirer('account.journal', ids, 'journaux créés par la première caisse')
    retirer('account.account', chercher('account.account', [['id', 'in', comptes]]), 'leurs comptes')
    return 'aucun point de vente ; journaux « Comptoir » : ' + preparer_pos01()


def preparer_pos01():
    faits = []
    for nom, code in JOURNAUX_COMPTOIR:
        if not journaux([nom]):
            if OUI or PREPARER:
                odoo('account.journal', 'create', {'name': nom, 'code': code, 'type': 'bank'})
                faits.append(nom + ' créé')
            else:
                faits.append(nom + ' à créer')
        else:
            faits.append(nom + ' présent')
    return ', '.join(faits)


CATEGORIES_POS = ['Boissons', 'Pâtisseries', 'Snacks']  # « Boissons » est créée à l'écran (POS-02)
TAXE_TTC = '18% TTC'  # taxe existante de la base, prix TTC
# Produits préparés pour POS-02 : nom, prix TTC, catégorie de caisse, disponible en caisse.
# « Fataya » est volontairement NON disponible en caisse : c'est l'oubli corrigé à l'écran.
PRODUITS_POS02 = [('Part de fraisier', 1500, 'Pâtisseries', True), ("Part d'opéra", 1500, 'Pâtisseries', True),
                  ('Croissant du comptoir', 350, 'Pâtisseries', True), ('Beignet', 250, 'Snacks', True),
                  ('Thiakry (pot)', 750, 'Snacks', True), ('Fataya', 250, 'Snacks', False)]
PRODUITS_ECRAN = ['Jus de bissap 33 cl']  # créés à l'écran


def pos_02():
    # POS-02 crée à l'écran la catégorie « Boissons » et le produit « Jus de bissap 33 cl », et rend « Fataya »
    # disponible en caisse. État de départ : la caisse de POS-01 ; les 6 produits et 2 catégories préparés.
    noms = [p[0] for p in PRODUITS_POS02] + PRODUITS_ECRAN
    retirer('product.template', chercher('product.template', [['name', 'in', noms]]), 'produits du comptoir')
    retirer('pos.category', chercher('pos.category', [['name', 'in', CATEGORIES_POS]]), 'catégories de caisse')
    return preparer_pos02()


def preparer_pos02():
    if not (OUI or PREPARER):
        return 'produits et catégories à préparer'
    if not chercher('pos.config', [['name', '=', CAISSE]]):
        return 'ATTENTION : la caisse « Comptoir Médina » manque (tourner POS-01 d\'abord)'
    categ = {}
    for nom in ['Pâtisseries', 'Snacks']:
        ids = chercher('pos.category', [['name', '=', nom]])
        categ[nom] = ids[0] if ids else odoo('pos.category', 'create', {'name': nom})
    taxe = odoo('account.tax', 'search', [['name', '=', TAXE_TTC], ['type_tax_use', '=', 'sale']])
    faits = 0
    for nom, prix, cat, en_caisse in PRODUITS_POS02:
        if chercher('product.template', [['name', '=', nom]]):
            continue
        pid = odoo('product.template', 'create', {'name': nom, 'list_price': prix, 'type': 'consu',
                                                   'is_storable': False, 'taxes_id': [[6, 0, taxe]],
                                                   'pos_categ_ids': [[6, 0, [categ[cat]]]]})
        # Odoo coche « Point de Vente » dès qu'une catégorie de caisse est posée : on fixe la case après coup.
        odoo('product.template', 'write', [pid], {'available_in_pos': en_caisse})
        faits += 1
    return f'{faits} produits créés, catégories Pâtisseries et Snacks prêtes'


FOND_DE_CAISSE = 25000  # le fond laissé chaque soir dans le tiroir
VENDEUSE = 'Khady FAYE'  # vendeuse de démonstration créée pour la caisse, sans code (aucun code montré à l'écran)


def pos_03():
    # POS-03 ouvre à l'écran la session du jour (fond de 25 000 F), encaisse 3 ventes et sort 2 000 F d'espèces.
    # État de départ : aucune session ouverte, la dernière fermée avec 25 000 F dans le tiroir (Odoo le propose
    # à l'ouverture), Khady FAYE seule vendeuse de base. Une session déjà encaissée ne s'efface pas : elle est
    # clôturée normalement (ses écritures restent, choix de Babacar du 28/11), après une sortie « Dépôt en banque »
    # de ce qui dépasse le fond, pour que le tiroir reparte à 25 000 F.
    faits = []
    for s in odoo('pos.session', 'search_read', [['config_id.name', '=', CAISSE], ['state', '!=', 'closed']],
                  fields=['name', 'state', 'order_ids', 'cash_register_balance_end']):
        if s['state'] == 'opening_control' and not s['order_ids']:
            # créée par une visite de la caisse mais jamais ouverte : on la garde, l'ouverture filmée la reprend
            # (Odoo ne permet pas de supprimer une session) ; elle reprend le fond de 25 000 F
            if OUI and s['cash_register_balance_end'] != FOND_DE_CAISSE:
                odoo('pos.session', 'write', [s['id']], {'cash_register_balance_start': FOND_DE_CAISSE})
            faits.append('session en attente d\'ouverture gardée (fond 25 000 F)')
            continue
        excedent = s['cash_register_balance_end'] - FOND_DE_CAISSE
        print(('  CLÔTURÉE  ' if OUI else '  à clôturer  ') + f"session {s['name']} ({len(s['order_ids'])} ventes ; "
              f"{excedent:+.0f} F déposés en banque pour laisser le fond)")
        if OUI:
            if excedent > 0:
                odoo('pos.session', 'try_cash_in_out', [s['id']], 'out', excedent, 'Dépôt en banque', False,
                     {'translatedType': 'sortie', 'formattedAmount': f'{excedent:.0f} F'})
            odoo('pos.session', 'post_closing_cash_details', [s['id']], FOND_DE_CAISSE)
            odoo('pos.session', 'close_session_from_ui', [s['id']])
        faits.append(s['name'] + ' clôturée')
    return ', '.join(faits + [preparer_pos03()])


def preparer_pos03():
    if not (OUI or PREPARER):
        return 'vendeuse à vérifier'
    ids = odoo('hr.employee', 'search', [['name', '=', VENDEUSE]], context={'active_test': False})
    eid = ids[0] if ids else odoo('hr.employee', 'create', {'name': VENDEUSE, 'job_title': 'Vendeuse au comptoir'})
    caisse = chercher('pos.config', [['name', '=', CAISSE]])
    if not caisse:
        return 'ATTENTION : la caisse « Comptoir Médina » manque (tourner POS-01 d\'abord)'
    odoo('pos.config', 'write', caisse, {'basic_employee_ids': [[6, 0, [eid]]]})
    return f'{VENDEUSE} vendeuse de la caisse'


CLIENT_PRO = 'Agence Médina Voyages'  # client professionnel de démonstration (sans e-mail : rien n'est envoyé)


def pos_04():
    # POS-04 reprend la caisse ouverte par POS-03 : rembourse un jus, facture 6 parts de fraisier à un client
    # professionnel (payées par Wave), puis ferme la caisse avec 24 200 F comptés (écart de -500 F, noté).
    # État de départ : la matinée de POS-03, rejouée en brouillon muet (ni voix ni crédit) sur une caisse remise
    # à zéro ; Khady FAYE a les droits avancés (fermer la caisse) ; le client professionnel existe.
    etat = pos_03()
    if OUI:
        import subprocess
        racine = pathlib.Path(__file__).resolve().parents[2]
        print('  matinée de POS-03 rejouée en brouillon muet…')
        subprocess.run(['node', 'tuto.mjs', 'formations/pos/POS-03-une-matinee-de-caisse.yaml', '--brouillon'],
                       cwd=racine, check=True, stdout=subprocess.DEVNULL)
    return etat + ', ' + preparer_pos04()


def preparer_pos04():
    if not (OUI or PREPARER):
        return 'matinée de POS-03 à rejouer, vendeuse et client à vérifier'
    preparer_pos03()
    eid = odoo('hr.employee', 'search', [['name', '=', VENDEUSE]])[0]
    caisse = chercher('pos.config', [['name', '=', CAISSE]])
    odoo('pos.config', 'write', caisse, {'advanced_employee_ids': [[4, eid]]})
    if not chercher('res.partner', [['name', '=', CLIENT_PRO]]):
        odoo('res.partner', 'create', {'name': CLIENT_PRO, 'is_company': True, 'street': 'Avenue Blaise Diagne',
                                       'city': 'Dakar', 'vat': 'SN-DEMO-0001'})
    return f'{VENDEUSE} peut fermer la caisse, client « {CLIENT_PRO} » prêt'


FAVORIS_POS05 = ['Ventes par jour', 'Ventes par produit']  # enregistrés à l'écran par le formateur


def pos_05():
    # POS-05 lit, sans rien encaisser, les sessions fermées du comptoir et l'analyse des ventes, puis enregistre
    # 2 favoris. État de départ : aucune session ouverte, les sessions fermées étalées sur des jours différents,
    # les 2 favoris absents.
    faits = [pos_03()]
    retirer('ir.filters', chercher('ir.filters', [['name', 'in', FAVORIS_POS05],
                                                  ['model_id', '=', 'report.pos.order']]), 'favoris de POS-05')
    return ', '.join(faits + [preparer_pos05()])


def preparer_pos05():
    # Les tournages de POS-01 à POS-04 ont tous eu lieu le même jour : chaque session fermée du comptoir (avec ses
    # ventes et ses paiements) est datée d'un jour différent, la dernière restant à sa date, pour montrer une « semaine de caisse ».
    # Seules les dates des sessions, ventes et paiements du comptoir changent ; les écritures comptables gardent la leur.
    import datetime as dt
    fmt = '%Y-%m-%d %H:%M:%S'
    ss = odoo('pos.session', 'search_read', [['config_id.name', '=', CAISSE], ['state', '=', 'closed']],
              fields=['name', 'start_at', 'stop_at'], order='id')
    if len({s['start_at'][:10] for s in ss}) == len(ss):
        return f'{len(ss)} sessions fermées, chacune un jour différent'
    if not (OUI or PREPARER):
        return f'{len(ss)} sessions fermées à étaler sur des jours différents'
    fin = dt.datetime.strptime(ss[-1]['start_at'], fmt).date()
    for k, s in enumerate(ss):
        debut = dt.datetime.strptime(s['start_at'], fmt)
        decalage = debut.date() - (fin - dt.timedelta(days=len(ss) - 1 - k))
        if not decalage:
            continue
        odoo('pos.session', 'write', [s['id']], {
            'start_at': (debut - decalage).strftime(fmt),
            'stop_at': (dt.datetime.strptime(s['stop_at'], fmt) - decalage).strftime(fmt)})
        for o in odoo('pos.order', 'search_read', [['session_id', '=', s['id']]], fields=['date_order']):
            odoo('pos.order', 'write', [o['id']],
                 {'date_order': (dt.datetime.strptime(o['date_order'], fmt) - decalage).strftime(fmt)})
        for p in odoo('pos.payment', 'search_read', [['session_id', '=', s['id']]], fields=['payment_date']):
            odoo('pos.payment', 'write', [p['id']],
                 {'payment_date': (dt.datetime.strptime(p['payment_date'], fmt) - decalage).strftime(fmt)})
    return f'{len(ss)} sessions fermées étalées sur {len(ss)} jours'


RELEVE_WAVE = [('Wave Business : paiements reçus le 19/12', 10250), ('Wave Business : frais 1 % du 19/12', -102)]


def pos_06():
    # POS-06 rapproche, dans la Comptabilité, le relevé Wave du 19/12 (2 lignes préparées par l'API, comme si on
    # avait chargé le fichier Wave Business) avec le paiement Wave de la session Comptoir Médina/00009, et passe
    # les frais de 1 % en charge (631800 Autres frais bancaires).
    # État de départ : les 2 lignes de relevé présentes et non rapprochées.
    lignes = chercher('account.bank.statement.line', [['journal_id.name', '=', 'Wave Comptoir'],
                                                      ['payment_ref', '=like', 'Wave Business%']])
    if lignes:
        print(('  RETIRÉ  ' if OUI else '  à retirer  ') + f'{len(lignes)} ligne(s) de relevé Wave (et leur rapprochement)')
        if OUI:
            for l in lignes:
                odoo('account.bank.statement.line', 'action_undo_reconciliation', [l])
            odoo('account.bank.statement.line', 'unlink', lignes)
    return preparer_pos06()


def preparer_pos06():
    if not (OUI or PREPARER):
        return 'relevé Wave du 19/12 à créer (2 lignes)'
    journal = journaux(['Wave Comptoir'])
    for libelle, montant in RELEVE_WAVE:
        if not chercher('account.bank.statement.line', [['journal_id', 'in', journal], ['payment_ref', '=', libelle]]):
            odoo('account.bank.statement.line', 'create', {'journal_id': journal[0], 'date': '2026-12-19',
                                                           'payment_ref': libelle, 'amount': montant})
    return 'relevé Wave du 19/12 prêt (paiements reçus 10 250 F, frais -102 F)'


CAPSULES = {'POS-01': pos_01, 'POS-02': pos_02, 'POS-03': pos_03, 'POS-04': pos_04, 'POS-05': pos_05,
            'POS-06': pos_06}
PREPARATIONS = {'POS-01': preparer_pos01, 'POS-02': preparer_pos02, 'POS-03': preparer_pos03,
                'POS-04': preparer_pos04, 'POS-05': preparer_pos05, 'POS-06': preparer_pos06}

if __name__ == '__main__':
    code = next((a for a in sys.argv[1:] if not a.startswith('--')), '')
    if code not in CAPSULES:
        sys.exit(f"Capsule inconnue : {code} (connues : {', '.join(CAPSULES)})")
    if PREPARER:
        print(code, '— préparation (création seulement) :', PREPARATIONS[code]())
        sys.exit(0)
    print(code, '— ' + ('remise à zéro' if OUI else "aperçu (rien n'est modifié ; ajouter --oui pour défaire)"))
    print(code, 'prête :', CAPSULES[code]())
