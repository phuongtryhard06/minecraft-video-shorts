<div align="center">

[🇺🇸 EN](README.en.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [**🇫🇷 FR**](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md)

# 🎬 3D Minecraft Video Director

**Transformez n’importe quelle histoire, article ou prémisse de jeu en courts métrages animés et vidéos cinématiques 3D Minecraft virales.**

[![GitHub Stars](https://img.shields.io/github/stars/kaomei/minecraft-video-director?style=flat-square)](https://github.com/kaomei/minecraft-video-director/stargazers)
![Licence MIT](https://img.shields.io/badge/License-MIT-16a34a?style=flat-square)

Partez d’un sujet, d’un article ou d’un script. Orchestrez automatiquement des mondes de voxels 3D, le gréement des personnages, la chorégraphie des caméras, les dialogues parlés, les effets sonores natifs et les sous-titres cinétiques en prompts prêts pour la production.

**⚡ 100 % gratuit et open-source. Pas de suites d’animation 3D coûteuses, pas de poses clés manuelles, prêt en quelques minutes.**

Optimisé pour **YouTube Shorts (9:16 vertical)**, **TikTok**, **Instagram Reels** et le **Widescreen Cinématique (16:9)** sur les modèles modernes de diffusion vidéo IA (Gemini Omni Flash, Sora, Runway Gen-3, Kling, Hailuo et Veo).

</div>

---

<table width="100%">
<tr>
<td width="33%" align="center">
<strong>Style M1 · Aventure Voxel Classique</strong><br>
<em>Steve & Creeper canoniques / Cabane rustique Overworld / Face-à-face OTS / Soleil éclatant</em>
</td>
<td width="33%" align="center">
<strong>Style M2 · Comédie de Personnages Expressive</strong><br>
<em>JJ & Chat Smoking / Membres pliables / Cheveux extrudés 3D / Zoom choc rapide / Sous-titres pop cinétiques</em>
</td>
<td width="33%" align="center">
<strong>Style M3 · Parabole d'Action Cyberpunk</strong><br>
<em>BatPunkGirl / Iris cyan émissifs / Fusil de précision à énergie / Plan héroïque hollandais / Pluie néon</em>
</td>
</tr>
</table>

<div align="center">

[Démarrage rapide](#démarrage-rapide--installation) · [Matrice de styles visuels 3D](#matrice-de-styles-visuels-3d) · [Architecture de réalisation](#architecture-de-réalisation--capacités-clés) · [Contrat de travail en deux phases](#contrat-de-réalisation-en-deux-phases) · [Kit de miniatures & publication](#kit-de-miniatures-3d-minecraft--publication-à-fort-taux-de-clic) · [FAQ](#foire-aux-questions-faq)

</div>

---

## 🌟 Présentation : Qu'est-ce que le 3D Minecraft Video Director ?

Le **3D Minecraft Video Director** est une compétence d'IA autonome pour réalisateurs conçue pour les créateurs de contenu, animateurs et chaînes YouTube sans visage. Plutôt que de passer des heures sur Blender avec le gréement et les poses clés manuelles, ce directeur virtuel agit comme votre équipe de tournage complète.

Il convertit tout concept source selon un **Contrat de réalisation en deux phases** :
1. **Phase A (Proposition de storyboard du réalisateur)** : Établit l'arc narratif grâce au moteur Heartbeat en 5 étapes, verrouille l'ADN des personnages, garantit la continuité de la voix off et chorégraphie les angles de caméra dans un tableau à 9 colonnes.
2. **Porte d'approbation explicite de l'utilisateur** : L'exécution s'arrête strictement jusqu'à ce que vous validiez la proposition.
3. **Phase B (Prompts de production autonomes en 5 niveaux)** : Assemble des prompts complets pour les modèles de diffusion vidéo (Gemini Omni Flash, Runway Gen-3, Sora, Kling, Hailuo), incluant le découpage temporel (`[0–3s]`, `[3–7s]`, `[7–10s]`), le verrouillage audio et les contraintes négatives anti-artefacts.

---

<a id="matrice-de-styles-visuels-3d"></a>
## 🎨 Matrice de styles visuels 3D

| Dimension | Style M1 · Aventure Voxel Classique | Style M2 · Comédie Expressive | Style M3 · Parabole d'Action Cyberpunk |
|---|---|---|---|
| **Ton narratif** | Survie nostalgique, face-à-face contre les monstres, défense de base. | Humour burlesque, dilemmes de joueurs, bêtises d'animaux de compagnie (esthétique Maizen / Aphmau). | Science-fiction rythmée, infiltrations tactiques, conspirations de redstone. |
| **Héros** | Steve canonique & Creeper. | JJ / garçon stylisé & chat de compagnie. | BatPunkGirl (cheveux bicolores, veste noire, chemise à carreaux nouée). |
| **Gréement** | Articulations rigides à 90°, géométrie cubique authentique 8×8×8. | Articulations lisses déformables, cheveux extrudés en relief 3D (0,5–1,0 voxel). | Gréement tactique articulé, iris cyan lumineux, fusil de précision énergétique 3D. |
| **Monde Voxel** | Grille stricte d'1 mètre, bois écorcé, pierre moussue, plaines ou taïga. | Intérieur douillet, parquet en chêne poli, gâteaux et accessoires. | Allée urbaine cyberpunk, briques rouges altérées, reflets sous la pluie. |
| **Lumière** | Esthétique Shaders, soleil zénithal ou torches chaleureuses avec ombres détaillées. | Occlusion ambiante douce de studio, lumière clé chaleureuse, léger flou d'arrière-plan. | Contraste néon noir élevé, reflets de lumière sur voxels mouillés. |
| **Caméra principale** | Plan par-dessus l'épaule (OTS) (objectif 35mm, inclinaison 20°–25° vers le bas). | Plan moyen expressif (50mm) + Zoom choc rapide en 4 images (85mm). | Plan héroïque en angle hollandais (24mm grand-angle, inclinaison 25°–35° vers le haut). |

---

<a id="architecture-de-réalisation--capacités-clés"></a>
## 📐 Architecture de réalisation & Capacités clés

### 1. Le Moteur Heartbeat de rétention en 5 étapes
- **Étape 1 · Crochet d'or (0–3s)** : Crise immédiate in media res ou déclencheur audio (sifflement de mèche de Creeper `ssssss...`, fiole brisée). Zéro intro lente.
- **Étape 2 · Rupture d'hypothèses (3–10s)** : La logique habituelle de survie Minecraft échoue de façon inattendue.
- **Étape 3 · Chaos croissant (10–20s)** : Pression décuplée, renforts d'ennemis ou réactions en chaîne de redstone.
- **Étape 4 · Climax burlesque ou tactique (20–25s)** : Explosion narrative ou triomphe tactique maximal.
- **Étape 5 · Élévation & Question interactive (25–30s)** : Paradoxe humoristique ou dilemme engageant pour faire débattre les spectateurs dans les commentaires.

### 2. Format vertical 9:16 et Sous-titres cinétiques
- Format vertical 9:16 pour YouTube Shorts / TikTok / Reels avec changements de plan toutes les 1,5 à 2,5 secondes.
- Zone de sécurité des sous-titres placée dans le tiers supérieur (`y = 18%–30%`) pour ne jamais masquer les éléments d'interface mobiles.
- Typographie percutante (**Lilita One** / **Montserrat Black**) en blanc ou jaune avec contour noir et animation pop dynamique.
- Voix off calibrée à un débit rigoureux de **18–25 mots pour 10 secondes**.

---

<a id="contrat-de-réalisation-en-deux-phases"></a>
## 🎬 Contrat de réalisation en deux phases

1. **Porte de configuration** : Confirmation de la prémisse, du format (9:16 ou 16:9), de la durée (multiples de 10s) et du style visuel (M1, M2 ou M3).
2. **Phase A (Proposition de storyboard)** : Tableau détaillé à 9 colonnes (Plan, Horodatage, Étape, Mise en scène Voxel, Placement des personnages, Chorégraphie caméra, Dialogue, Sous-titres, SFX).
3. **Porte d'approbation explicite** : Pause impérative pour validation par l'utilisateur.
4. **Phase B (Prompts de production autonomes)** : Génération des prompts complets en 5 niveaux avec micro-beats temporels et contraintes négatives.

---

<a id="démarrage-rapide--installation"></a>
## 🚀 Démarrage rapide & Installation

Indiquez simplement cette instruction à votre assistant de code IA (Codex, Claude Code, Cursor, Antigravity) :

```text
Installe cette compétence pour moi :
https://github.com/kaomei/minecraft-video-director

Une fois installée, lis immédiatement le fichier SKILL.md.
Explique-moi les styles visuels 3D Minecraft (M1, M2, M3), le flux en deux phases et le moteur Heartbeat.
Demande-moi mon sujet, le format d'image, la durée et le style souhaité pour démarrer.
```

---

<a id="kit-de-miniatures-3d-minecraft--publication-à-fort-taux-de-clic"></a>
## 🖼️ Kit de miniatures 3D Minecraft & Publication à fort taux de clic

Après la Phase B, le directeur génère un package complet de publication :
1. **Prompt de miniature 3D** à fort contraste avec visèmes faciaux expressifs et éclairage volumétrique.
2. **5 variantes de titres à fort taux de clic (CTR)** conçues selon les archétypes viraux.
3. **Description optimisée & Mots-clés SEO** avec chapitrage horodaté.
4. **Accroche de commentaire épinglé** pour stimuler les interactions.
5. **Liste de vérification de qualité pré-publication** (zones de sécurité mobile, lisibilité à 100px, fidélité voxel).

---

<a id="foire-aux-questions-faq"></a>
## ❓ Foire aux questions (FAQ)

### Q1 : Le 3D Minecraft Video Director est-il vraiment 100 % gratuit et open-source ?
**Oui.** Le projet est publié sous licence MIT, sans abonnement ni frais cachés.

### Q2 : Comment garantissez-vous la cohérence des personnages entre les plans IA ?
Grâce au **Verrouillage ADN du personnage** qui redéclare dans chaque prompt les proportions voxel exactes, les couches extrudées et les repères visuels distinctifs.

### Q3 : Faut-il de l'expérience sur Blender ?
**Non.** Toute la mise en scène est pilotée par les prompts IA structurés. Aucun équipement haut de gamme ni logiciel 3D complexe n'est requis.

---

## 📄 Licence

Distribué sous la licence **MIT**. Voir le fichier `LICENSE` pour plus de détails.
Conçu avec passion pour la communauté mondiale des créateurs 3D Minecraft.
