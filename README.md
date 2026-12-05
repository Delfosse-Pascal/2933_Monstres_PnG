# Atelier de Travail 2026 — site statique local

<!-- bloc-github:debut -->
> 📦 **Dépôt GitHub de la collection « 2933_Monstres_PnG »** — fichiers texte uniquement ; les médias restent sur le site.

- 🌐 **Site en ligne** : <https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/2933_Monstres_PnG/index.html>
- 💾 **En local** : copiez le dossier complet (avec les médias) et double-cliquez sur `index.html`.

## 📁 Contenu du dossier

| Dossier | Contenu (premier niveau) |
|---|---|
| racine | HTML : 1 · code : 1 · sous-dossiers (non versionnés) : 3 |
| `2933_Monstres_PnG/` | HTML : 1 · sous-dossiers (non versionnés) : 23 |
| `assets/` | code : 2 |
| `musique/` | HTML : 2 · images : 3 · audio : 9 |

## 🚫 Ce que ce dépôt GitHub contient (et ne contient pas)

- Seuls les **fichiers texte** (HTML, CSS, JS, JSON, Markdown, TXT, scripts) de la racine et des sous-dossiers directs sont versionnés, 10 Mo maximum par fichier.
- **Ne sont pas versionnés** : images, audio, vidéos, polices, curseurs, PDF et ebooks, archives, exécutables, ainsi que tous les sous-dossiers de 2e niveau et plus.
- Un clone du dépôt ne contient donc pas les médias : la consultation complète se fait en ligne ou avec une copie locale du dossier.
<!-- bloc-github:fin -->


Inventaire navigable des dossiers de travail de Pascal :
- **2 933 images de monstres**, rangées en **23 tiroirs** de A à Z ;
- **7 morceaux** de musique.

Le site est écrit en HTML, CSS et JavaScript purs, sans framework. Il s'ouvre directement depuis le
disque (`file://`) et fonctionne **sans connexion Internet**.

Charte visuelle : **cabinet de minéraux sous lampe UV**.
- Ambiance : scientifique, nocturne et spectaculaire.
- Couleurs : noir profond, violet UV, vert fluorescent, cyan, orange minéral.
- Matières : velours noir, boîtes vitrées, étiquettes de spécimen, gants, pinces.
- Des cristaux s'allument tour à tour dans chaque bandeau.

---

## 1. Ouvrir le site

1. Double-cliquer sur **`index.html`**, à la racine du dossier `Atelier_De_Travail_2026`.
2. Le site s'ouvre dans le navigateur par défaut (Chrome, Edge ou Firefox récents).

Aucun serveur ni aucune installation n'est nécessaire.

---

## 2. Structure

```
Atelier_De_Travail_2026/
├── index.html                       ← accueil (point d'entrée)
├── README.md                        ← ce fichier
├── generer_site.py                  ← script qui (re)génère toutes les pages
├── assets/
│   ├── site.css                     ← charte UV, thèmes sombre/clair, 7 polices, curseur animé
│   └── site.js                      ← barre d'outils, lightbox, curseur, lecteur, filtre
├── 2933_Monstres_PnG/
│   ├── index.html                   ← sommaire des 23 tiroirs + barre A–Z
│   ├── Lettrage_Alphabetique_A/     index.html → page-3.html   (116 images)
│   ├── Lettrage_Alphabetique_B/     index.html, page-2.html    (90)
│   ├── Lettrage_Alphabetique_C/     index.html → page-6.html   (283)
│   ├── …                            (D à L, N, O, P, Q, R, S, T, V, Y, Z)
│   └── Lettrage_Alphabetique_M/     index.html → page-32.html  (1 597 images)
└── musique/
    ├── index.html                   ← galerie d'écoute (7 pistes)
    ├── lecteur.html                 ← lecteur indépendant (fenêtre à part)
    └── *.mp3
```

Le site compte **76 pages** :
- 1 accueil ;
- 1 sommaire de la collection ;
- 72 pages de tiroirs ;
- 1 page musique ;
- 1 lecteur.

Les tiroirs U, W et X n'existent pas dans le dossier, ils n'ont donc pas de page.

Navigation :
- **Pagination** : 50 spécimens par page, avec *Précédent / Suivant* et les numéros de page.
- **Barre A–Z** : sur le sommaire et sur chaque tiroir, elle permet de sauter directement à une
  autre lettre. La lettre en cours est surlignée.
- **Fil d'Ariane** (Accueil › 2933 Monstres PnG › Lettre M) : il apparaît sous chaque bandeau.

---

## 3. Fonctionnalités

### Barre d'outils
Elle se trouve en haut de chaque page, centrée et sur une seule ligne.

| Bouton | Effet |
|---|---|
| **♫ Musique** (rectangulaire, multicolore) | Ouvre le lecteur dans une **fenêtre indépendante**. La musique continue pendant la navigation. Un nouveau clic ramène la fenêtre sans couper la lecture. |
| **Aa Police** | Fait défiler **7 polices** : **Calligraphie** (Segoe Script, par défaut), Labo (Bahnschrift), Étiquette (Consolas), Georgia, Trebuchet, Constantia, Segoe. |
| **⌂ Accueil** | Retour à `index.html`. |
| **◐ Mode clair / sombre** | Thème **sombre par défaut** (velours noir sous UV). Le thème clair imite une paillasse de laboratoire. |

- Le thème et la police choisis sont **mémorisés** (localStorage) et s'appliquent à toutes les pages.
- Les polices sont fournies avec Windows : elles fonctionnent hors-ligne.
- Sur un écran étroit, seules les icônes restent visibles : la barre tient toujours sur une ligne.
- Le cahier des charges annonçait tantôt 7, tantôt 5 polices. C'est 7 qui a été retenu.

### Curseur animé (toutes les pages, lecteur compris)
Il reproduit le modèle « curseur voulu.jpg », avec une animation renforcée :
- **Double anneau en pointillés**, rouge vif et lumineux. L'anneau principal tourne et pulse ;
  un second anneau, plus fin, tourne en sens inverse.
- **Point central** lumineux, exactement sous la souris : c'est lui qui clique.
- **Trois étincelles** en orbite, à deux distances différentes.
- **Traînée de particules** floues, rouges et ambrées, qui dérivent puis s'éteignent.
  - Des braises continuent de s'échapper même quand la souris est immobile.
  - En mode sombre, les lueurs s'additionnent (effet néon).
- Sur les liens, boutons et images, l'anneau se resserre, vire à l'orange et accélère.
- Au clic, une **gerbe de 36 étincelles** jaillit.
- Il apparaît dès que la souris bouge, et ne se déclenche pas sur écran tactile.
- Il reste actif même si Windows demande de réduire les animations.

### Accueil
- Bandeau « vitrine » : une lampe UV éclaire une boîte vitrée. Des cristaux vert fluo, violets,
  cyan et orange s'y allument tour à tour, à côté d'une pince qui tient une pierre, d'un gant
  et d'une étiquette de spécimen.
- Texte de présentation.
- **Grille de cases-cristaux** : la collection, ses 23 tiroirs, la musique et le lecteur.
  - Dix formes taillées en `clip-path` se succèdent : prisme, éclat, diamant, géode, cerf-volant,
    amas de cristaux, octogone, flèche, étoile et lame.
  - Chaque tiroir montre son premier monstre en miniature, avec la lettre sur une étiquette.
  - Au survol, la case s'allume d'un halo.

### Pages des tiroirs (galeries)
- Grille adaptative de « spécimens » posés sur du velours noir. Au survol, l'image s'éclaire
  et prend un halo de couleur.
- Sous chaque image : titre, format, taille (Ko/Mo), **dimensions** (largeur × hauteur) et lien de téléchargement.
- **Lightbox** : un clic sur une image l'affiche en plein écran.
  - ← et → passent à l'image précédente ou suivante.
  - **Échap** ou un clic à côté de l'image la ferme.
- **Filtre** par nom, sur la page en cours.
- **Quatre présentations** alternent d'une page à l'autre :
  - *vitrine* : boîte de verre à arêtes cyan ;
  - *étiquette* : fiche crème sous chaque spécimen ;
  - *facettes* : coins taillés ;
  - *velours* : grandes cartes avec un halo violet.
- La couleur d'accent et la découpe du bandeau changent aussi d'une page à l'autre.

### Musique
- Une carte par piste : lecteur HTML5, nom, taille, **durée** et lien de téléchargement.
- Rien ne démarre tout seul.
- `musique/lecteur.html` : liste des pistes, boutons Précédente / Suivante, enchaînement automatique.
  Il n'a volontairement **pas** de barre d'outils : un clic sur « Accueil » dans cette fenêtre
  couperait la musique.
- Si le navigateur bloque les fenêtres pop-up, le lecteur s'ouvre dans l'onglet courant.
  Autorisez les pop-up pour ce site, sinon la musique s'arrête quand on change de page.

---

## 4. Ressources externes

Chaque page charge des fichiers hébergés sur `filedn.eu` : favicon, `style.css`, `basedusite.css`,
`script.js` et `menu.js`.

- **Avec Internet :**
  - `menu.js` ajoute le menu principal du site au-dessus de la barre d'outils, centré, sur 2 lignes si besoin ;
  - `script.js` ajoute les icônes au menu des réseaux sociaux.
- **Sans Internet :** ces fichiers ne se chargent pas, et cela ne bloque rien.
  - Le menu des réseaux sociaux garde un style local (fond bleu, centré).
  - Le menu principal n'apparaît pas.
  - Tout le reste fonctionne.
- **Couleurs protégées :** les couleurs de lisibilité sont verrouillées dans `assets/site.css`.
  Les feuilles distantes ne peuvent donc pas créer de texte illisible.
- **Démarrage sans attente :** `assets/site.js` n'attend pas `menu.js`. Si filedn.eu est lent,
  les boutons, la lightbox et le curseur fonctionnent quand même tout de suite.
- **Écouteurs des boutons :** les boutons de la barre d'outils sont gérés par délégation
  d'événements. Ils restent donc actifs après que `menu.js` a réécrit le `<header>`.

---

## 5. Curseurs Windows (.cur / .ani)

Le dossier ne contient aucun fichier de curseur Windows. Le curseur du site est celui décrit en
section 3 : il est dessiné par la page et n'a rien à installer.

Si vous ajoutez un dossier de fichiers `.cur` ou `.ani` puis relancez le script (section 6),
une page dédiée sera créée. Elle contiendra :
- la liste des curseurs ;
- la mention **clic droit → Enregistrer sous** pour télécharger chaque curseur ;
- les instructions d'installation (Paramètres → Souris → onglet Pointeurs) et d'utilisation.

---

## 6. Mettre à jour le site

Les pages sont produites par `generer_site.py` (Python 3, sans dépendance). Après avoir ajouté
ou supprimé des fichiers ou des dossiers, lancez :

```
python generer_site.py
```

Le script :
- parcourt tous les dossiers et sous-dossiers ;
- crée une galerie paginée pour chaque dossier contenant des médias ;
- crée un sommaire (avec la barre A–Z) pour chaque dossier qui ne contient que des sous-dossiers ;
- refait l'accueil ;
- supprime les pages de pagination devenues inutiles ;
- nomme lisiblement les dossiers « Lettrage_Alphabetique_X » : « Lettre X », ou « Signe … »
  pour la ponctuation.

`assets/site.css` et `assets/site.js` sont écrits à la main : le script ne les modifie pas.

---

## 7. Nettoyage effectué

Ces fichiers ont été envoyés à la **Corbeille** de Windows (récupérables) :

| Fichier | Raison |
|---|---|
| `2933_Monstres_PnG/Lettrage_Alphabetique_C/creation_tiroirs_Lettrage_Alphabetique.bat` | Script de création des tiroirs, déjà exécuté ; il se trouvait au milieu des images |
| `curseur voulu.jpg` | Image modèle du curseur, désormais reproduit dans le site |

---

## 8. Contrôles effectués

Les tests ont été faits avec Chrome, en `file://`, avec et sans Internet, à 1280 px puis à 375 px.

- Menu des réseaux sociaux, menu `menu.js` (chaque ligne), barre d'outils et barre A–Z centrés
  sur 7 pages types : accueil, sommaire, tiroirs A, C p.6, M p.32 et Q, musique. Barre d'outils
  sur une seule ligne, aucun débordement horizontal.
- Boutons :
  - Musique, Police (7 polices en boucle), Accueil et Thème fonctionnent ;
  - le thème est mémorisé d'une page à l'autre.
- Lightbox : ouverture, flèches ← →, fermeture par Échap et par clic à côté. Dimensions des images
  et durées des pistes bien affichées.
- Musique : la piste continue après un changement de page et un nouveau clic sur « Musique ».
- Curseur : 2 anneaux, 3 étincelles et la traînée sont présents, y compris dans le lecteur.
- Pages et liens : 76 pages, 0 lien cassé, 0 page orpheline, 0 erreur JavaScript.
- Contraste texte/fond d'au moins 5:1 sur toutes les paires principales, dans les deux thèmes.
- **Non testés :** Firefox et Edge (pas d'automatisation disponible sur ce poste).
