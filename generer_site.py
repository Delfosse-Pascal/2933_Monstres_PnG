"""Génère le site statique local : index racine, sommaires et galeries paginées.

Usage : python generer_site.py   (travaille dans le dossier du script)
Relancer après tout ajout/suppression de fichiers ou de dossiers.
"""
import html
import re
from pathlib import Path
from urllib.parse import quote

BASE = Path(__file__).resolve().parent
PAR_PAGE = 50
IGNORER = {"assets", ".git", ".claude"}

TYPES = {
    "image": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp", ".avif"},
    "audio": {".mp3", ".ogg", ".wav", ".m4a", ".flac", ".aac"},
    "video": {".mp4", ".webm", ".ogv", ".mov"},
    "curseur": {".cur", ".ani"},
    "police": {".otf", ".ttf", ".woff", ".woff2"},
    "3d": {".glb", ".gltf", ".obj", ".fbx", ".stl"},
}
LIBELLES = {"image": "images", "texture": "textures", "audio": "pistes audio", "video": "vidéos",
            "curseur": "curseurs", "police": "polices", "3d": "modèles 3D"}
ICONES = {"image": "▣", "texture": "▦", "audio": "♫", "video": "▶", "curseur": "➶", "police": "Aa", "3d": "◇",
          "hub": "⌗"}
FORMES = ["prisme", "eclat", "diamant", "geode", "cerf", "amas", "octo", "fleche", "etoile", "lame"]
PONCTUATION = {"point": ".", "virgule": ",", "point-virgule": ";", "deux-points": ":", "point-exclamation": "!",
               "point-interrogation": "?", "guillemets": "« »", "apostrophe": "'", "parentheses": "( )",
               "crochets": "[ ]", "accolades": "{ }", "tiret": "-", "underscore": "_", "slash": "/",
               "antislash": "\\", "arobase": "@", "diese": "#", "et-commercial": "&", "pourcentage": "%",
               "euro": "€", "etoile": "*", "plus": "+", "egal": "="}

e = html.escape


def type_de(p):
    ext = p.suffix.lower()
    return next((t for t, exts in TYPES.items() if ext in exts), None)


def taille(n):
    if n < 1024 * 1024:
        return f"{n / 1024:.1f} Ko".replace(".", ",")
    return f"{n / 1024 / 1024:.2f} Mo".replace(".", ",")


def tri_naturel(p):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


def url(chemin):
    return "/".join(quote(part) for part in Path(chemin).parts)


def lettre(nom):
    """« Lettrage_Alphabetique_M » → « M » ; « …_point » → « . » ; sinon None."""
    m = re.fullmatch(r"Lettrage_Alphabetique_(.+)", nom)
    return (PONCTUATION.get(m.group(1), m.group(1)) if m else None)


def joli(nom):
    """Titre lisible d'un dossier : « Lettrage_Alphabetique_M » → « Lettre M », « 2933_Monstres_PnG » → « 2933 Monstres PnG »."""
    l = lettre(nom)
    if l:
        return f"Lettre {l}" if len(l) == 1 and l.isalpha() else f"Signe {l}"
    return re.sub(r"\s+", " ", nom.replace("_", " ")).strip()


def head(titre, root):
    return f"""<!DOCTYPE html>
<html lang="fr" data-root="{root}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(titre)}</title>
<script>try{{var d=document.documentElement;d.setAttribute('data-theme',localStorage.getItem('theme')||'dark');d.setAttribute('data-font',localStorage.getItem('uifont')||'0')}}catch(x){{}}</script>
<link rel="canonical" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/">
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.png" type="image/png">
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.ico" type="image/x-icon">
<link rel="stylesheet" type="text/css" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/style.css">
<script src="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/script.js"></script>
<script src="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/menu.js" defer></script>
<link rel="stylesheet" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/basedusite.css">
<link rel="stylesheet" href="{root}assets/site.css">
</head>"""


def haut(root):
    return f"""<nav class="social-menu">
  <ul>
    <li><a href="https://fr.pinterest.com/pascal509/mes-tableaux-tous-genre/" target="_blank">Pinterest</a></li>
    <li><a href="https://www.flickr.com/photos/delfossepascal" target="_blank">Flickr</a></li>
    <li><a href="https://www.tumblr.com/lestoilesdepascal" target="_blank">Tumblr</a></li>
    <li><a href="https://x.com/PascalDelfossee" target="_blank">X</a></li>
    <li><a href="https://www.youtube.com/c/DelfossePascal" target="_blank">YouTube</a></li>
  </ul>
</nav>
<header>
  <div class="toolbar" role="toolbar" aria-label="Barre d'outils">
    <button type="button" class="tb-btn tb-music" data-action="music" title="Ouvrir le lecteur dans une fenêtre indépendante">♫ <span class="tb-label">Musique</span></button>
    <button type="button" class="tb-btn tb-font" data-action="font" title="Changer la police de l'interface">Aa <span class="tb-label">Police : Calligraphie</span></button>
    <a class="tb-btn tb-home" href="{root}index.html" title="Retour à l'accueil">⌂ <span class="tb-label">Accueil</span></a>
    <button type="button" class="tb-btn tb-theme" data-action="theme" title="Basculer clair / sombre">◐ <span class="tb-label">Mode clair</span></button>
  </div>
</header>"""


def bas(root):
    return f'<script src="{root}assets/site.js"></script>\n</body>\n</html>\n'


def cristaux():
    return '<i class="cristal"></i><i class="cristal"></i><i class="cristal"></i><i class="cristal"></i>'


def ariane(rel):
    """Fil d'Ariane : Accueil › parent › dossier (liens relatifs vers les sommaires parents)."""
    parts = rel.parts
    liens = [f'<a href="{"../" * len(parts)}index.html">Accueil</a>']
    for k, nom in enumerate(parts[:-1]):
        liens.append(f'<a href="{"../" * (len(parts) - k - 1)}index.html">{e(joli(nom))}</a>')
    liens.append(e(joli(parts[-1])))
    return '<p class="crumbs">' + " › ".join(liens) + "</p>"


def sous_dossiers(d):
    return sorted((p for p in d.iterdir() if p.is_dir() and p.name not in IGNORER and not p.name.startswith(".")),
                  key=tri_naturel)


def a_des_medias(d):
    return any(f.is_file() and type_de(f) for f in d.rglob("*"))


def barre_alpha(dossier, depuis_sommaire):
    """Barre A–Z vers les tiroirs frères (dossiers « Lettrage_Alphabetique_* »)."""
    parent = dossier if depuis_sommaire else dossier.parent
    freres = [s for s in sous_dossiers(parent) if lettre(s.name) and a_des_medias(s)]
    if len(freres) < 2:
        return ""
    out = []
    for s in freres:
        lab = e(lettre(s.name))
        if not depuis_sommaire and s == dossier:
            out.append(f'<span class="current" aria-current="page">{lab}</span>')
        else:
            href = f'{quote(s.name)}/index.html' if depuis_sommaire else f'../{quote(s.name)}/index.html'
            out.append(f'<a href="{href}" title="{e(joli(s.name))}">{lab}</a>')
    return f'<nav class="alpha" aria-label="Tiroirs par lettre">{"".join(out)}</nav>'


def nom_page(i):
    return "index.html" if i == 1 else f"page-{i}.html"


def pager(i, n):
    if n == 1:
        return ""
    nums = sorted({1, n, *range(max(1, i - 2), min(n, i + 2) + 1)})
    out, prec = [], 0
    if i > 1:
        out.append(f'<a href="{nom_page(i - 1)}" rel="prev">‹ Précédent</a>')
    for k in nums:
        if k - prec > 1:
            out.append('<span>…</span>')
        out.append(f'<span class="current" aria-current="page">{k}</span>' if k == i
                   else f'<a href="{nom_page(k)}">{k}</a>')
        prec = k
    if i < n:
        out.append(f'<a href="{nom_page(i + 1)}" rel="next">Suivant ›</a>')
    return f'<nav class="pager" aria-label="Pagination">{"".join(out)}</nav>'


def carte(f, t):
    src = quote(f.name)
    nom = e(f.name)
    infos = (f'<strong>{e(f.stem)}</strong><span class="meta">{f.suffix.lower()[1:].upper()} · '
             f'{taille(f.stat().st_size)} · <span class="dims">…</span></span>'
             f'<a class="meta" href="{src}" download>Télécharger</a>')
    if t == "image":
        media = f'<img src="{src}" alt="{e(f.stem)}" loading="lazy" decoding="async" data-lb data-name="{nom}">'
    elif t == "video":
        media = f'<video src="{src}#t=0.5" controls preload="metadata"></video>'
    else:
        media = f'<div class="disc" aria-hidden="true"><span>♫</span></div><audio src="{src}" controls preload="metadata"></audio>'
    return f'<article class="media-card" data-name="{nom}">{media}{infos}</article>'


INTROS = {
    "image": "Vitrine « {d} » : chaque spécimen repose sur du velours noir et s'allume au passage de la souris, "
             "comme un cristal sous la lampe UV. Cliquez pour l'agrandir en plein écran, ← → pour passer au suivant, "
             "Échap pour refermer la boîte.",
    "audio": "Les pistes du dossier « {d} ». Écoutez-les ici, ou ouvrez le lecteur indépendant "
             "(bouton Musique) : il continue de jouer pendant que vous naviguez dans le site.",
    "video": "Vidéos du dossier « {d} », lisibles directement dans la page.",
    "curseur": "Curseurs du dossier « {d} », prêts à installer sous Windows.",
    "police": "Fichiers de polices du dossier « {d} ».",
    "3d": "Modèles 3D du dossier « {d} ». Téléchargez-les pour les ouvrir dans votre logiciel 3D "
          "(Visionneuse 3D de Windows, Blender…).",
}


def liste(grp):
    return '<ul class="file-list">' + "".join(
        f'<li><a href="{quote(f.name)}">{e(f.name)}</a> — {taille(f.stat().st_size)}</li>' for f in grp) + "</ul>"


def page_galerie(dossier, fichiers, t, rang):
    rel = dossier.relative_to(BASE)
    root = "../" * len(rel.parts)
    paquets = [fichiers[k:k + PAR_PAGE] for k in range(0, len(fichiers), PAR_PAGE)]
    n = len(paquets)
    alpha = barre_alpha(dossier, False)
    for i, grp in enumerate(paquets, 1):
        debut = (i - 1) * PAR_PAGE
        if t in ("image", "audio", "video"):
            controles = '<div class="controls"><label>Filtrer <input type="search" id="filtre" placeholder="nom du spécimen"></label>'
            if t == "audio":
                controles += '<button type="button" class="btn" data-action="music">Ouvrir le lecteur indépendant</button>'
            controles += "</div>"
            corps = f'<section class="media-grid">{"".join(carte(f, t) for f in grp)}</section>'
        elif t == "curseur":
            controles = ""
            corps = ('<ol class="cursor-steps">'
                     '<li>Pour télécharger un curseur : <strong>clic droit → Enregistrer sous</strong> sur son nom.</li>'
                     '<li>Ouvrez <strong>Paramètres → Bluetooth et appareils → Souris → Paramètres de souris supplémentaires</strong> '
                     '(Windows 11) ou <strong>Paramètres → Périphériques → Souris</strong> (Windows 10), onglet <strong>Pointeurs</strong>.</li>'
                     '<li>Choisissez un rôle (Sélection normale, Occupé…), cliquez <strong>Parcourir</strong> et choisissez le fichier .cur / .ani.</li>'
                     '<li>Cliquez <strong>Appliquer</strong>. Pour garder l\'ensemble : <strong>Enregistrer sous</strong> un nouveau modèle.</li>'
                     '<li>Utilisation : le curseur remplace aussitôt le pointeur ; revenez au modèle « Windows par défaut » pour annuler.</li></ol>'
                     + liste(grp))
        else:
            controles, corps = "", liste(grp)
        pg = pager(i, n)
        titre = joli(dossier.name)
        intro = INTROS[t].format(d=e(titre))
        doc = (head(f"{titre} — page {i}/{n} — Atelier de Travail 2026", root)
               + f'\n<body class="layout-{t} v{(rang + i - 1) % 4}">\n{haut(root)}\n<main>\n'
               f'<div class="band">{cristaux()}<span class="tag">SPÉCIMENS · {e(LIBELLES[t].upper())}</span>'
               f'<h1>{e(titre)}</h1><p>{len(fichiers)} {LIBELLES[t]} · page {i} sur {n} · '
               f'n° {debut + 1} à {debut + len(grp)}</p></div>\n'
               f'{ariane(rel)}\n{alpha}\n<p class="intro">{intro}</p>\n{controles}\n{pg}\n{corps}\n{pg}\n</main>\n' + bas(root))
        (dossier / nom_page(i)).write_text(doc, encoding="utf-8")
    for vieux in dossier.glob("page-*.html"):  # pages devenues inutiles si le dossier a rétréci
        m = re.fullmatch(r"page-(\d+)\.html", vieux.name)
        if m and int(m.group(1)) > n:
            vieux.unlink()
    return n


def tuiles(entrees, depuis):
    """entrees : dicts {chemin, titre, sous, vignette, icone, lettre, music}. Chemins relatifs à BASE."""
    def rel(p):
        return url(Path(p).relative_to(depuis) if depuis != Path(".") else p)
    out = []
    for k, en in enumerate(entrees):
        forme = FORMES[k % len(FORMES)]
        badge = f'<b>{e(en["lettre"])}</b>' if en.get("lettre") else ""
        if en.get("vignette"):
            vis = f'<img src="{rel(en["vignette"])}" alt="" loading="lazy">{badge}'
        elif en.get("lettre"):
            forme += " lettre"
            vis = e(en["lettre"])
        else:
            vis = en["icone"]
        cls = "tile lecteur" if en.get("music") else "tile"
        attr = ' data-action="music"' if en.get("music") else ""
        out.append(f'<a class="{cls}" href="{rel(en["chemin"])}"{attr}><span class="shape {forme}">{vis}</span>'
                   f'<span class="title">{e(joli(en["titre"]))}</span><span class="sub">{en["sous"]}</span></a>')
    return f'<section class="tiles">{"".join(out)}</section>'


def lecteur(dossier, pistes):
    items = "".join(f'<li><button type="button" data-src="{quote(p.name)}">{e(p.stem)}</button></li>' for p in pistes)
    doc = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lecteur — Atelier de Travail 2026</title>
<script>try{{var d=document.documentElement;d.setAttribute('data-theme',localStorage.getItem('theme')||'dark');d.setAttribute('data-font',localStorage.getItem('uifont')||'0')}}catch(x){{}}</script>
<link rel="stylesheet" href="../assets/site.css">
<style>
  body {{ padding: 16px; }}
  .player {{ max-width: 420px; margin: 0 auto; padding: 18px; background: var(--card) !important; color: var(--ink) !important; border: 1px solid var(--glass); border-radius: 10px; box-shadow: 0 0 30px rgba(123, 44, 255, .35); }}
  .player h1 {{ margin: 0 0 4px; font-size: 1.5rem; text-align: center; }}
  #titre {{ text-align: center; font-family: Consolas, monospace; font-weight: bold; }}
  audio {{ width: 100%; margin: 10px 0; }}
  .nav {{ display: flex; justify-content: center; gap: 8px; }}
  ol {{ padding-left: 24px; font-family: Bahnschrift, "Segoe UI", sans-serif; }}
  ol button {{ margin: 2px 0 !important; padding: 5px 10px !important; width: 100%; text-align: left; border: 1px solid var(--bg2) !important; border-radius: 6px !important; background: var(--bg2) !important; color: var(--ink) !important; font: inherit !important; cursor: pointer; }}
  ol button.on {{ background: var(--uv) !important; color: var(--on-accent) !important; }}
</style>
</head>
<body>
<div class="player">
  <h1>♫ Lecteur</h1>
  <p class="meta" style="text-align:center">Cette fenêtre reste ouverte : la musique continue pendant la navigation.</p>
  <div id="titre">Choisissez une piste</div>
  <audio id="audio" controls preload="none"></audio>
  <div class="nav"><button type="button" class="btn" id="prec">‹ Précédente</button><button type="button" class="btn" id="suiv">Suivante ›</button></div>
  <ol id="liste">{items}</ol>
</div>
<script>
(function () {{
  var a = document.getElementById('audio'), btns = [].slice.call(document.querySelectorAll('#liste button')), i = -1;
  function jouer(k) {{
    if (!btns.length) return;
    i = (k + btns.length) % btns.length;
    btns.forEach(function (b, j) {{ b.classList.toggle('on', j === i); }});
    a.src = btns[i].getAttribute('data-src');
    document.getElementById('titre').textContent = btns[i].textContent;
    a.play().catch(function () {{}});
  }}
  btns.forEach(function (b, j) {{ b.addEventListener('click', function () {{ jouer(j); }}); }});
  document.getElementById('prec').addEventListener('click', function () {{ jouer(i - 1); }});
  document.getElementById('suiv').addEventListener('click', function () {{ jouer(i + 1); }});
  a.addEventListener('ended', function () {{ jouer(i + 1); }});
}})();
</script>
<script src="../assets/site.js"></script>
</body>
</html>
"""
    (dossier / "lecteur.html").write_text(doc, encoding="utf-8")


SVG_LABO = (
    '<svg viewBox="0 0 680 150" role="img" aria-label="Lampe UV éclairant des cristaux dans une boîte vitrée">'
    '<defs><linearGradient id="uv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b388ff" stop-opacity=".75"/>'
    '<stop offset="1" stop-color="#7b2cff" stop-opacity="0"/></linearGradient>'
    '<filter id="lueur"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
    # lampe UV et son faisceau
    '<rect x="250" y="4" width="180" height="16" rx="8" fill="#2b2540"/><rect x="262" y="16" width="156" height="6" rx="3" fill="#b388ff" filter="url(#lueur)"/>'
    '<path class="faisceau" d="M262 22 L418 22 L520 140 L160 140 Z" fill="url(#uv)"/>'
    # boîte vitrée sur velours
    '<rect x="190" y="70" width="300" height="72" rx="3" fill="#0b0912" stroke="#3de8ff" stroke-opacity=".5"/>'
    '<path d="M196 76 L250 76 L200 120" stroke="#ffffff" stroke-opacity=".18" stroke-width="3" fill="none"/>'
    # cristaux qui s'allument
    '<g filter="url(#lueur)">'
    '<polygon class="glow" points="230,138 244,92 258,138" fill="#39ff88"/><polygon class="glow d1" points="252,138 262,104 272,138" fill="#b388ff"/>'
    '<polygon class="glow d2" points="300,138 318,80 336,138" fill="#3de8ff"/><polygon class="glow" points="330,138 342,108 354,138" fill="#ffa64d"/>'
    '<polygon class="glow d1" points="380,138 396,86 412,138" fill="#39ff88"/><polygon class="glow d2" points="408,138 420,100 432,138" fill="#b388ff"/>'
    '<polygon class="glow" points="440,138 452,110 464,138" fill="#3de8ff"/></g>'
    # pince qui tient une pierre orange
    '<path d="M540 30 L600 120 M552 26 L606 114" stroke="#9aa3b5" stroke-width="5" stroke-linecap="round"/>'
    '<polygon class="glow d1" points="600,118 614,110 622,124 608,134" fill="#ffa64d" filter="url(#lueur)"/>'
    # gant (silhouette) et étiquette de spécimen
    '<path d="M70 140 L70 92 Q70 82 78 82 L78 70 Q78 62 85 62 Q92 62 92 70 L92 64 Q92 56 99 56 Q106 56 106 64 L106 70 Q106 62 113 62 Q120 62 120 70 L120 108 Q130 98 136 104 Q140 110 130 120 L112 140 Z" fill="#3a2f63"/>'
    '<g transform="rotate(-6 560 60)"><rect x="520" y="44" width="92" height="28" rx="2" fill="#f4f1e6"/>'
    '<text x="566" y="62" fill="#120f1f" font-family="Consolas, monospace" font-size="11" text-anchor="middle">SPÉCIMEN 2026</text></g>'
    '</svg>')


def sommaire(dossier, entrees, total, titre_page, intro, rang, alpha=""):
    """Page-sommaire : accueil racine, ou dossier qui ne contient que des sous-dossiers."""
    rel = dossier.relative_to(BASE)
    racine = rel == Path(".")
    root = "" if racine else "../" * len(rel.parts)
    band = (f'<div class="band hero">{cristaux()}<span class="tag">' + ("COLLECTION · 2026" if racine else "SOMMAIRE")
            + f'</span><h1>{e(titre_page)}</h1><p>{total}</p>' + (SVG_LABO if racine else "") + '</div>')
    doc = (head(f"{titre_page} — Atelier de Travail 2026", root)
           + f'\n<body class="v{rang % 4}">\n{haut(root)}\n<main>\n{band}\n'
           + ("" if racine else ariane(rel) + "\n") + alpha
           + f'\n<p class="intro">{intro}</p>\n{tuiles(entrees, rel)}\n</main>\n' + bas(root))
    (dossier / "index.html").write_text(doc, encoding="utf-8")


def explorer(dossier, rang=0):
    """Génère les pages sous `dossier` et renvoie sa tuile (ou None si rien d'exploitable)."""
    fichiers = sorted((f for f in dossier.iterdir() if f.is_file() and type_de(f)), key=tri_naturel)
    rel = dossier.relative_to(BASE)
    if fichiers:
        compte = {}
        for f in fichiers:
            compte[type_de(f)] = compte.get(type_de(f), 0) + 1
        t = max(compte, key=compte.get)  # type dominant du dossier
        fichiers = [f for f in fichiers if type_de(f) == t]
        n = page_galerie(dossier, fichiers, t, rang)
        if t == "audio" and dossier.name == "musique":
            lecteur(dossier, fichiers)
        print(f"{rel}: {len(fichiers)} {LIBELLES[t]} -> {n} page(s)")
        return {"chemin": rel / "index.html", "titre": dossier.name, "type": t, "nb": len(fichiers),
                "vignette": rel / fichiers[0].name if t == "image" else None, "icone": ICONES[t],
                "lettre": lettre(dossier.name), "enfants": [],
                "sous": f"{len(fichiers)} {LIBELLES[t]} · {n} page{'s' if n > 1 else ''}"}
    enfants = [x for x in (explorer(s, rang + k + 1) for k, s in enumerate(sous_dossiers(dossier))) if x]
    if not enfants:
        return None
    nb = sum(x["nb"] for x in enfants)
    sommaire(dossier, enfants, f"{nb} spécimens rangés dans {len(enfants)} tiroirs", joli(dossier.name),
             f"Sommaire de la collection « {e(joli(dossier.name))} » : chaque tiroir est une boîte vitrée. "
             f"Choisissez une lettre ; les tiroirs sont découpés en pages de {PAR_PAGE} spécimens.",
             rang, barre_alpha(dossier, True))
    print(f"{rel}: sommaire de {len(enfants)} tiroirs")
    return {"chemin": rel / "index.html", "titre": dossier.name, "type": "hub", "nb": nb,
            "vignette": next((x["vignette"] for x in enfants if x["vignette"]), None), "icone": ICONES["hub"],
            "lettre": None, "enfants": enfants, "sous": f"{nb} spécimens · {len(enfants)} tiroirs"}


def main():
    entrees = [x for x in (explorer(s, k) for k, s in enumerate(sous_dossiers(BASE))) if x]
    if not any(x["titre"] == "musique" and x["type"] == "audio" for x in entrees):
        raise SystemExit("Dossier 'musique' (mp3) introuvable : le bouton Musique n'aurait pas de cible.")
    # accueil : chaque dossier, puis directement chaque tiroir des sommaires, puis le lecteur
    tuiles_acc = []
    for x in entrees:
        tuiles_acc.append(x)
        tuiles_acc += x["enfants"]
    tuiles_acc.append({"chemin": Path("musique/lecteur.html"), "titre": "Lecteur indépendant", "icone": "♫",
                       "sous": "fenêtre musicale persistante", "music": True})
    total = sum(x["nb"] for x in entrees)
    sommaire(BASE, tuiles_acc, f"{total} spécimens catalogués sous la lampe UV.",
             "L'Atelier de Travail de Pascal",
             "Bienvenue dans le cabinet de curiosités : un inventaire navigable, entièrement hors-ligne, de mes "
             "dossiers de travail. Éteignez la lumière, allumez la lampe UV : chaque spécimen est posé sur du velours "
             "noir, dans sa boîte vitrée, avec son étiquette. La collection de monstres est rangée tiroir par tiroir, "
             "de A à Z. Le bouton <strong>Musique</strong> ouvre un lecteur dans une fenêtre à part qui continue de "
             "jouer quand vous changez de page. Thème clair/sombre et police de l'interface se règlent dans la barre "
             "d'outils et sont mémorisés.", 0)
    print("index.html racine généré.")


if __name__ == "__main__":
    main()
