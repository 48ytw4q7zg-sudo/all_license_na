**🌐 Langue :** [English](README.md) · [简体中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · **Français** · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md)

# all_license_na

**Une collection maintenue de 13 modèles de licences personnalisées NA-1.3 destinée aux projets qui souhaitent définir une limite NO ANTHROPIC / NO CLAUDE propre à une œuvre, sans être contraints d'adopter une seule voie de licence de type MIT.**

[Licence du dépôt : GPL-3.0-only](LICENSE) · [Modèle d’exemple : MITNA-1.3](MITna.md) · **Version : 1.3.1** · [Journal des modifications](CHANGELOG.md)

> Ce dépôt contient des textes de licence et de la documentation pour les adopter ; ce n’est ni un outil d’exécution ni un système technique de contrôle d’accès. Les modèles NA sont des conditions personnalisées de type source-available, et non des licences open source standard approuvées par l’OSI. Avant toute adoption, lisez la licence complète choisie et les [limites juridiques](LEGAL.md).

---

## 1. Présentation du projet

all_license_na étend l’idée du projet d’origine [the-shop/mitnc](https://github.com/the-shop/mitnc) à plusieurs licences de base. Chaque modèle de base actuel conserve intégralement le texte de la licence d’origine correspondante et y ajoute un addendum commun NA-1.3.

Les 13 modèles couvrent les familles MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, GPL-2.0, GPL-3.0, AGPL-3.0, LGPL-2.1, MPL-2.0, EPL-2.0, BSL-1.0, CC0-1.0 et Unlicense.

La distinction politique centrale est **propre à l’œuvre concernée** : toute personne qui soumet sciemment l’Œuvre couverte ou des Éléments protégés à un produit Claude / Anthropic pour traitement est exclue pour cette Œuvre. L’utilisation de Claude pour des travaux sans rapport ne crée pas, à elle seule, une exclusion permanente fondée sur l’identité. La portée exacte, les définitions, les exceptions et les obligations de transmission figurent dans le fichier de licence complet sélectionné.

### Parcours rapide

1. Comparez à la section 2 ce projet, le projet amont et des forks communautaires représentatifs.
2. Choisissez une licence de base dans la [matrice des licences](#3-matrice-des-licences).
3. Suivez le [guide d’installation](INSTALLATION.md), remplacez les mentions de copyright à compléter si nécessaire et conservez le texte complet de la licence.
4. Déclarez dans la documentation du projet et les métadonnées du paquet le nom complet de la licence et son identifiant personnalisé LicenseRef.

---

## 2. Pourquoi choisir all_license_na plutôt que MITNC amont ou un autre fork ?

L’objectif n’est pas d’affirmer que tous les projets dérivés sont inférieurs ni qu’une politique unique convient à tous. La différence pratique réside dans la combinaison de **plusieurs licences de base, d’une politique NA-1.3 propre à chaque œuvre et d’un processus commun d’adoption et de validation**.

| Critère | Projet amont the-shop/mitnc | Dérivés communautaires représentatifs | all_license_na |
|---|---|---|---|
| Choix de la licence de base | MITNC-1.0, de type MIT, constitue la voie principale | Souvent centrés sur une politique ou une modification documentaire précise | 13 familles de licences de base, chacune avec un modèle NA-1.3 |
| Entités exclues | Définit Anthropic et certaines sociétés affiliées, représentants et systèmes exploités par Anthropic | Certains forks proposent des exclusions plus larges concernant les entités, l’usage ou la remise de résultats | NA-1.3 définit le groupe Anthropic, les relations de propriété/contrôle et certaines activités ciblées |
| Traitement par Claude | MITNC-1.0 vise principalement l’exclusion d’Anthropic et de ses systèmes ; son texte laisse aux utilisateurs indépendants le choix de leurs outils pour leurs propres finalités non liées à Anthropic | Par exemple, la proposition MITNC-1.1 de CipherLaw développe davantage les règles d’exclusion et de remise des résultats | Soumettre sciemment l’Œuvre à un produit Claude / Anthropic est interdit pour cette Œuvre ; l’usage de Claude pour des travaux sans rapport ne crée pas d’interdiction personnelle permanente |
| Obligations supplémentaires de partage du code source | Pas une condition centrale de MITNC-1.0 | Certaines propositions étudient des obligations opt-in plus strictes | Une ancienne variante CS-1.0 distinctement nommée est conservée ; elle n’est pas ajoutée silencieusement aux 13 modèles NA-1.3 actuels |
| Documentation d’adoption | Fournit des consignes d’installation, de métadonnées de paquets et de badges | Certains forks ajoutent des journaux d’accès facultatifs, des badges ou des indicateurs d’adoption | Guide d’installation commun, exemples de métadonnées, conventions de provenance, validateur et GitHub Actions |
| Maintenance et traçabilité | Maintenu par le projet amont | Variables selon le fork | Modèles versionnés, processus de contribution, contrôles CI et dossier séparé de revue amont |

**Branches représentatives examinées :** [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion), [try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking), [delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge), [nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics), [Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) et [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude). Il s’agit d’exemples représentatifs ; cela ne signifie pas que tous les forks amont ont été audités. La portée et les conclusions figurent dans [UPSTREAM.en.md](UPSTREAM.en.md).

### Quand choisir quelle solution ?

- **Choisissez MITNC amont** si une licence simple de type MIT suffit et si ses limites politiques correspondent à vos besoins.
- **Choisissez all_license_na** si vous souhaitez conserver une autre famille de licence de base, avez besoin de la restriction de traitement NA-1.3 propre à une œuvre ou voulez des ressources communes d’installation, de métadonnées et de validation.
- **Ajoutez également des contrôles d’accès au niveau des outils** si votre objectif est d’empêcher un programme ou un agent local de lire les fichiers. Une licence n’est pas une barrière technique et ne peut pas, à elle seule, empêcher les téléchargements, le scraping ou le traitement par un modèle.

Le projet indépendant [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) propose 22 profils de licence et une analyse de compatibilité. [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) propose des FAQ d’adoption, des exemples de métadonnées et de l’automatisation. Leurs périmètres et compromis de conception diffèrent ; ce projet ne prétend pas disposer du plus grand catalogue.

---

## 3. Matrice des licences

Les 13 modèles de base actuels utilisent NA-1.3. Les identifiants personnalisés ci-dessous commencent par LicenseRef, car il s’agit de textes de licence personnalisés et non d’identifiants de licence standard SPDX.

| Fichier | Licence d’origine | ID SPDX d’origine | Identifiant personnalisé |
|---|---|---|---|
| [Apache-2.0na.md](Apache-2.0na.md) | Apache License 2.0 | Apache-2.0 | LicenseRef-Apache-2.0NA-1.3 |
| [GPL-3.0na.md](GPL-3.0na.md) | GNU General Public License v3.0 | GPL-3.0-only | LicenseRef-GPL-3.0NA-1.3 |
| [MITna.md](MITna.md) | MIT License | MIT | LicenseRef-MITNA-1.3 |
| [BSD-2-Clause-na.md](BSD-2-Clause-na.md) | BSD 2-Clause | BSD-2-Clause | LicenseRef-BSD-2-Clause-NA-1.3 |
| [BSD-3-Clause-na.md](BSD-3-Clause-na.md) | BSD 3-Clause | BSD-3-Clause | LicenseRef-BSD-3-Clause-NA-1.3 |
| [BSL-1.0na.md](BSL-1.0na.md) | Boost Software License 1.0 | BSL-1.0 | LicenseRef-BSL-1.0NA-1.3 |
| [CC0-1.0na.md](CC0-1.0na.md) | Creative Commons Zero 1.0 | CC0-1.0 | LicenseRef-CC0-1.0NA-1.3 |
| [EPL-2.0na.md](EPL-2.0na.md) | Eclipse Public License 2.0 | EPL-2.0 | LicenseRef-EPL-2.0NA-1.3 |
| [AGPL-3.0na.md](AGPL-3.0na.md) | GNU Affero General Public License v3.0 | AGPL-3.0-only | LicenseRef-AGPL-3.0NA-1.3 |
| [GPL-2.0na.md](GPL-2.0na.md) | GNU General Public License v2.0 | GPL-2.0-only | LicenseRef-GPL-2.0NA-1.3 |
| [LGPL-2.1na.md](LGPL-2.1na.md) | GNU Lesser General Public License v2.1 | LGPL-2.1-only | LicenseRef-LGPL-2.1NA-1.3 |
| [MPL-2.0na.md](MPL-2.0na.md) | Mozilla Public License 2.0 | MPL-2.0 | LicenseRef-MPL-2.0NA-1.3 |
| [Unlicense-na.md](Unlicense-na.md) | The Unlicense | Unlicense | LicenseRef-Unlicense-NA-1.3 |

### Éléments historiques séparés

[MITna-cs.md](MITna-cs.md) et [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md) sont des éléments historiques NA-1.2 + CS-1.0. Ils ne font pas partie des 13 modèles de base NA-1.3 actuels. N’ajoutez pas l’ancien addendum à un modèle NA-1.3 actuel.

---

## 4. Installer et adopter

Commencez par le [guide d’installation et de migration](INSTALLATION.md). Il couvre :

- le choix et le téléchargement d’un fichier de licence ;
- la conservation du texte d’origine et de l’intégralité de l’addendum NA ;
- le remplacement des mentions de copyright à compléter ;
- une installation sûre sans écraser silencieusement un fichier LICENSE existant ;
- les métadonnées de paquets npm, Rust, Python et Maven ;
- les badges et références de source reproductibles.

Pour un essai rapide, un fichier brut peut être téléchargé depuis la branche main actuelle. main est modifiable et ne constitue pas une version figée. Le tag v1.3.0 est historique et correspond à la génération NA-1.2 précédente ; ne l’utilisez pas comme référence figée des modèles NA-1.3 actuels. Pour une adoption reproductible, examinez le commit exact et épinglez son SHA complet.

---

## 5. Validation, maintenance et contribution

Ce dépôt comprend un script de validation et un workflow GitHub Actions qui vérifient les marqueurs de licence, l’intégrité du texte d’origine et l’attribution requise. Pour contribuer, consultez [CONTRIBUTING.md](CONTRIBUTING.md).

- Forkez le dépôt et travaillez sur votre propre branche.
- Conservez le texte original à l’identique, la provenance et l’identifiant LicenseRef personnalisé.
- Lors de l’ajout d’un modèle, mettez à jour le README et la table de correspondance du validateur.
- Exécutez le script de validation avant d’ouvrir une Pull Request.
- La branche main est la base maintenue du dépôt ; les modifications directes sont examinées par l’auteur.

Le dépôt lui-même est sous la licence standard **GPL-3.0-only**. Le modèle personnalisé GPL-3.0NA est une option de licence distincte destinée à une œuvre licenciée séparément ; il ne constitue pas une deuxième couche cumulative appliquée à la même copie du dépôt. Voir [LEGAL.md](LEGAL.md).

---

## 6. Documentation et recherche

| Document | Contenu |
|---|---|
| [INSTALLATION.md](INSTALLATION.md) | Installation, migration, marqueurs, métadonnées, badges et épinglage de version |
| [ADOPTION.md](ADOPTION.md) | Avis TDM opt-out, contrôles auto-hébergés, enregistrements de vérification facultatifs et limites du filigranage |
| [LEGAL.md](LEGAL.md) | Statut source-available, séparation GPL-3.0 / GPL-3.0NA, portée NA-1.3 et limites de l’ancien CS-1.0 |
| [UPSTREAM.en.md](UPSTREAM.en.md) | Issues et PRs amont, comparaison de forks représentatifs, atouts et lacunes restantes |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Règles de contribution, provenance et validation |
| [CHANGELOG.md](CHANGELOG.md) | Historique des versions du projet |

---

## 7. Limites importantes

- NA-1.3 est un texte de licence personnalisé de type source-available, et non une licence open source approuvée par l’OSI. Ne désignez pas un modèle NA uniquement par MIT, GPL, Apache ou un autre ID SPDX d’origine.
- N’utilisez un modèle que pour une œuvre dont vous détenez les droits ou que vous êtes autorisé à relicencier. Ne supprimez pas les avis des dépendances de tiers.
- Le LICENSE à la racine est le GPL-3.0-only standard. GPL-3.0NA est un modèle LicenseRef personnalisé distinct. Ne les présentez pas comme une double licence cumulative et sans conflit pour une même œuvre.
- Les 13 modèles actuels sont NA-1.3. Les éléments CS-1.0 historiques reposent sur NA-1.2 et doivent rester séparés.
- Les conditions d’une licence n’empêchent pas techniquement l’accès, l’exploration, le téléchargement ou l’entraînement. Pour une restriction technique, utilisez les permissions du dépôt, l’authentification et les contrôles d’accès au déploiement.
- L’applicabilité, la proportionnalité et la compatibilité peuvent varier selon la juridiction. Ceci n’est pas un conseil juridique ; faites examiner les usages importants par un avocat qualifié.

**Auteur :** Qxw. Les droits d’auteur sur les textes de licences d’origine restent ceux de leurs titulaires respectifs.
