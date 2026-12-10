"""Écrit le HTML de chaque fiche dans un dossier (hors dépôt), pour l'envoyer sur le site."""
import importlib, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "fiches"))
from fiche import fiche

module, sortie = sys.argv[1], pathlib.Path(sys.argv[2])
sortie.mkdir(parents=True, exist_ok=True)
for f in importlib.import_module(module).FICHES:
    html = fiche(f["objectif"], f["intro"], f["corps"], f["exercice"], f["retenir"], doc=f["doc"])
    (sortie / f'{f["code"]}.html').write_text(html, encoding="utf-8")
    print(f["code"], len(html), f["titre"])
