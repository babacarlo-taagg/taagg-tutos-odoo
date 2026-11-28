"""Vidéos des fiches (fichiers sur Google Drive, partagés « tous les utilisateurs disposant du lien »).
Le site n'accepte que YouTube ou Vimeo en lecteur intégré : on met donc un bouton qui ouvre la vidéo dans Drive.
code de la leçon -> (identifiant du fichier Drive, durée affichée)."""

VIDEOS = {
    "1.0.2": ("1oUTRd7O7CwqFPyJfEsrNW2u_fUFmqclE", "1 min 04"),   # ton-premier-script-python.mp4
    "1.3.1": ("1HPDlCZYBNoOZjUw8u6itny9BfNjdaLiS", "1 min 20"),   # postgresql-la-base-de-donnees-d-odoo.mp4
    "1.4.5": ("1pg9fX4TTQLrof97RQjWw8uN9u27J5lOQ", "1 min 06"),   # odoo-20-avec-docker.mp4
    "1.1.1": ("1cOU5rhRCUqcXvl4tjc8Mr3Y_jMV5ZZe9", "1 min 17"),   # avoir-ubuntu-sur-ton-ordinateur.mp4
    "1.2.6": ("1P9-h2fSuMq9dxrtloSsrcJvDSERCPNjR", "1 min 19"),   # lire-une-erreur-et-utiliser-le-debogueur.mp4
    "1.4.1": ("1FyAerD8LrWiVM8knSCXu9GR3s-pyZESj", "1 min 09"),   # git-l-appareil-photo-de-ton-code.mp4
    "1.4.4": ("1L3QHwAm8kMcBKKPDh3A9pPllVVkLdhNz", "1 min 15"),   # installer-odoo-20-sur-ton-ordinateur.mp4
}

REPERE = "Fil rouge :</b> Baobab Livraison</div>"


def encadre_video(id_drive, duree):
    url = f"https://drive.google.com/file/d/{id_drive}/view"
    return ('<div style="border:1px solid #DDE2E5;border-left:4px solid #68C184;border-radius:6px;padding:12px 16px;'
            'margin:0 0 18px;background:#F2FAF5">'
            '<div style="font-weight:700;color:#0B415B;font-size:15px;margin-bottom:8px">La vidéo de cette leçon</div>'
            f'<a href="{url}" target="_blank" rel="noopener" style="display:inline-block;background:#0B415B;color:#FFFFFF;'
            'text-decoration:none;font-weight:700;padding:10px 18px;border-radius:6px;font-size:15px">'
            f'▶ Regarder la vidéo ({duree})</a>'
            '<div style="font-size:13px;color:#55595C;margin-top:8px">Elle s\'ouvre dans Google Drive, dans un nouvel onglet. '
            'Regarde-la d\'abord, puis lis la fiche en refaisant les commandes.</div></div>')


def avec_video(code, html):
    if code not in VIDEOS:
        return html
    assert html.count(REPERE) == 1, code
    return html.replace(REPERE, REPERE + encadre_video(*VIDEOS[code]))
