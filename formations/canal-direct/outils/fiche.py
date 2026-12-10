"""Gabarit HTML des fiches « article » du Bloc 7 « Canal direct » (cours 236, TAAGG School).

Même charte que le parcours Consultant technique : bleu #0B415B (titres, boutons),
vert #68C184 (bordures et repères seulement, jamais pour du texte), taupe #A6A297.
Pages légères pour téléphones d'entrée de gamme : pas d'image, du texte, des tableaux qui défilent.
Les quiz (avec les bonnes réponses) ne sont PAS dans ce dépôt public.
"""

BLEU, VERT, TAUPE = "#0B415B", "#68C184", "#A6A297"
TEXTE, GRIS = "#21272B", "#55595C"


def _cadre(bordure, fond, titre, corps, couleur_titre=BLEU):
    return (f'<div style="border-left:4px solid {bordure};background:{fond};padding:12px 16px;'
            f'margin:18px 0;border-radius:0 6px 6px 0">'
            f'<div style="font-weight:700;color:{couleur_titre};font-size:14px;margin-bottom:6px">{titre}</div>'
            f'<div style="font-size:15px">{corps}</div></div>')


def bloc(e):
    sorte = e[0]
    if sorte == "h":
        return f'<h2 style="font-size:20px;font-weight:700;color:{BLEU};margin:26px 0 10px">{e[1]}</h2>'
    if sorte == "p":
        return f'<p style="margin:0 0 14px">{e[1]}</p>'
    if sorte in ("liste", "etapes"):
        balise = "ul" if sorte == "liste" else "ol"
        items = "".join(f'<li style="margin-bottom:6px">{i}</li>' for i in e[1])
        return f'<{balise} style="margin:0 0 14px;padding-left:22px">{items}</{balise}>'
    if sorte == "exemple":
        return _cadre(VERT, "#F2FAF5", "Exemple : " + e[1], e[2])
    if sorte == "astuce":
        return _cadre(VERT, "#F2FAF5", e[1], e[2])
    if sorte == "attention":
        return _cadre("#C0392B", "#FDECEA", e[1], e[2], "#A93226")
    if sorte == "renvoi":
        return _cadre(TAUPE, "#F7F6F4", "Pour aller plus loin", e[1])
    if sorte == "video":
        return _cadre(TAUPE, "#F7F6F4", "En vidéo", e[1])
    if sorte == "tableau":
        entete, lignes = e[1], e[2]
        th = "".join(f'<th style="text-align:left;padding:6px 8px;border-bottom:2px solid {BLEU};color:{BLEU}">{c}</th>' for c in entete)
        tr = "".join("<tr>" + "".join(f'<td style="padding:6px 8px;border-bottom:1px solid #E3E6E8;vertical-align:top">{c}</td>' for c in l) + "</tr>" for l in lignes)
        return (f'<div style="overflow-x:auto;margin:0 0 16px"><table style="border-collapse:collapse;font-size:14px;width:100%">'
                f'<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
    raise ValueError(sorte)


def fiche(objectif, intro, corps, exercice, retenir, duree="10 min",
          fil_rouge="Les Délices de Maïmouna", doc=None):
    """Assemble une fiche : objectif, introduction, explication, exercice, « À retenir »."""
    m = [
        f'<div style="font-family:-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:{TEXTE};line-height:1.6;font-size:15.5px;max-width:860px">',
        f'<div style="border:1px solid #DDE2E5;border-top:4px solid {VERT};border-radius:6px;padding:10px 14px;margin:0 0 18px;font-size:14.5px">'
        f'<b style="color:{BLEU}">Objectif :</b> {objectif}<br><b style="color:{BLEU}">Durée :</b> {duree} · '
        f'<b style="color:{BLEU}">Fil rouge :</b> {fil_rouge}</div>',
        f'<p style="font-size:16.5px;color:{GRIS};margin:0 0 18px">{intro}</p>',
    ]
    m += [bloc(e) for e in corps]
    m.append(f'<h2 style="font-size:20px;font-weight:700;color:{BLEU};margin:26px 0 10px">Exercice</h2>')
    m += [bloc(e) for e in exercice]
    items = "".join(f'<li style="margin-bottom:6px">{r}</li>' for r in retenir)
    m.append(f'<div style="background:{BLEU};color:#FFFFFF;border-radius:6px;padding:14px 18px;margin:24px 0 8px">'
             f'<div style="font-weight:700;font-size:15px;margin-bottom:8px">À retenir</div>'
             f'<ul style="margin:0;padding-left:20px;font-size:15px">{items}</ul></div>')
    if doc:
        m.append(f'<p style="font-size:13px;color:{GRIS};margin-top:14px">Documentation officielle d\'Odoo 19 : '
                 f'<a href="{doc}" target="_blank" style="color:{BLEU}">{doc.split("//")[1]}</a></p>')
    m.append("</div>")
    return "".join(m)


def page(objectif, intro, corps, retenir, duree, fil_rouge="Les Délices de Maïmouna"):
    """Page sans quiz ni « Exercice » (atelier, travail à rendre) : objectif, introduction, corps, « À retenir »."""
    m = [
        f'<div style="font-family:-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:{TEXTE};line-height:1.6;font-size:15.5px;max-width:860px">',
        f'<div style="border:1px solid #DDE2E5;border-top:4px solid {VERT};border-radius:6px;padding:10px 14px;margin:0 0 18px;font-size:14.5px">'
        f'<b style="color:{BLEU}">Objectif :</b> {objectif}<br><b style="color:{BLEU}">Durée :</b> {duree} · '
        f'<b style="color:{BLEU}">Fil rouge :</b> {fil_rouge}</div>',
        f'<p style="font-size:16.5px;color:{GRIS};margin:0 0 18px">{intro}</p>',
    ]
    m += [bloc(e) for e in corps]
    items = "".join(f'<li style="margin-bottom:6px">{r}</li>' for r in retenir)
    m.append(f'<div style="background:{BLEU};color:#FFFFFF;border-radius:6px;padding:14px 18px;margin:24px 0 8px">'
             f'<div style="font-weight:700;font-size:15px;margin-bottom:8px">À retenir</div>'
             f'<ul style="margin:0;padding-left:20px;font-size:15px">{items}</ul></div>')
    m.append("</div>")
    return "".join(m)
