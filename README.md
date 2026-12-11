<div align="center">

# 🦝 Rackoon

**La gestion des baies serveurs et du stock, dans un seul fichier HTML.**<br>
Pas de serveur, pas d'installation, pas d'abonnement : juste Chrome et un dossier partagé.

[![Démo en ligne](https://img.shields.io/badge/▶_démo-en_ligne-2f62cf?style=for-the-badge)](https://d3fqon.github.io/Rackoon/)
[![Manuel](https://img.shields.io/badge/📘_manuel-PDF-0b1b4a?style=for-the-badge)](docs/Rackoon_Manuel_utilisateur.pdf)

![Statut](https://img.shields.io/badge/statut-alpha_0.1-orange)
![Un seul fichier](https://img.shields.io/badge/un_seul_fichier-Rackoon.html-informational)
![Hors ligne](https://img.shields.io/badge/fonctionne-hors_ligne-success)
![SQLite](https://img.shields.io/badge/base-SQLite_%28sql.js%29-003B57)
[![Licence](https://img.shields.io/badge/licence-PolyForm_Noncommercial-lightgrey)](LICENSE)

<img src="docs/img/home.png" alt="Tableau de bord de Rackoon (données fictives)" width="860">

</div>

> [!WARNING]
> **Version alpha.** À utiliser pour tester, pas encore pour vos données de production : le format de la base peut changer d'une version à l'autre. Faites des sauvegardes (`.db`) : le raton laveur est malin, mais pas devin.

## ✨ Ce que fait Rackoon

| | |
|---|---|
| 📦 **Stock** | Matériel projet, consommables et récupération ; seuils, emplacements, inventaires, mouvements tracés. |
| 🏷️ **Équipements** | Suivi par n° de série : affectation, firmware, garantie, audits, étiquettes QR et Brady. |
| 🗄️ **Baies** | Recettes versionnées (V1, V2…), lots de production, suivi de montage, rétrofits, conformité *As Built*, vue baie en U. |
| 🚚 **Transferts de baies** | Du hall d'assemblage au client : déplacements, autre bâtiment, livraison sur site, **expédition à l'étranger** avec emballage sous vide, n° de suivi. |
| 🔁 **RMA et achats** | Retours fournisseur, commandes, **délais par fournisseur** (commande + livraison, délai constaté), date de retour en stock des articles en manque, règles d'obsolescence. |
| 🔑 **Remise des clés** | Historique par baie, signature au doigt… **ou avec la carte à puce de l'entreprise** (voir plus bas). |
| 👥 **Comptes et profils** | Rôles configurables, périmètre par projet ou par type de baie, journal de toutes les actions. |
| 🌗 **Confort** | Thème clair ou sombre, recherche universelle (scanner, code, n° de série), export Excel / CSV / SVG. |

## 📸 Aperçu

<table>
<tr>
<td width="50%"><img src="docs/img/suivi.png" alt="Suivi des baies"><br><sub>🗄️ Suivi des baies : recette, statut, salle, problèmes</sub></td>
<td width="50%"><img src="docs/img/equip.png" alt="Équipements"><br><sub>🏷️ Équipements suivis par n° de série</sub></td>
</tr>
<tr>
<td><img src="docs/img/keys.png" alt="Remise des clés"><br><sub>🔑 Historique et remise des clés d'une baie</sub></td>
<td><img src="docs/img/dark.png" alt="Thème sombre"><br><sub>🌙 Le même tableau de bord, en thème sombre</sub></td>
</tr>
<tr>
<td><img src="docs/img/trf.png" alt="Transferts de baies"><br><sub>🚚 Transferts de baies, étape par étape</sub></td>
<td><img src="docs/img/appro.png" alt="Approvisionnement"><br><sub>🛒 Approvisionnement : quand commander, quand ça revient</sub></td>
</tr>
</table>

<sub>Toutes les données affichées sont fictives : projets OSLO, LIMA, ROME et DUBLIN, personnes et numéros de série inventés.</sub>

## 🧭 Comment ça marche

Tout tourne dans le navigateur. La base SQLite vit dans Chrome et se synchronise avec un dossier réseau partagé par l'équipe :

```mermaid
flowchart LR
    subgraph P1["💻 Poste de Camille"]
        A1["🦝 Rackoon.html<br/>dans Chrome"] --> B1[("SQLite<br/>locale")]
    end
    subgraph P2["💻 Poste de Julien"]
        A2["🦝 Rackoon.html<br/>dans Chrome"] --> B2[("SQLite<br/>locale")]
    end
    B1 <-->|"synchronisation"| S
    B2 <-->|"synchronisation"| S
    subgraph S["📁 Dossier réseau partagé"]
        C[("Base commune")]
        R[("Base restreinte<br/>(optionnelle)")]
    end
```

- 🔒 **La sécurité réelle vient des droits Windows du dossier**, pas de l'application : qui ne peut pas lire le dossier ne voit pas la base.
- 🪪 **Identification** par la session Windows (lanceur `Rackoon_Chrome.bat`), par mot de passe, ou aucune.
- 🧳 **Deux bases** possibles : une commune, et une restreinte pour les projets sensibles.

## 🔑 Bon de remise signé avec la carte à puce

Le destinataire des clés signe le bon avec **le certificat de sa carte professionnelle**, dans Adobe Acrobat Reader. Rackoon vérifie ensuite la signature tout seul, hors ligne :

```mermaid
sequenceDiagram
    autonumber
    actor T as 🧑‍🔧 Technicien
    participant R as 🦝 Rackoon
    participant O as ✉️ Outlook
    actor D as 🧑‍💼 Destinataire
    participant A as 📄 Acrobat Reader + 💳 carte
    T->>R: Enregistre la remise (avec l'e-mail)
    R->>O: Brouillon prêt, bon PDF joint
    O->>D: Envoi du bon à signer
    D->>A: Clic dans le cadre, code PIN
    A-->>D: PDF signé
    D->>T: Renvoie le PDF signé
    T->>R: « Importer le bon signé »
    R->>R: Vérifie signature, intégrité,<br/>autorité de l'entreprise, bon d'origine
    R-->>T: ✅ Remise « Signée (certificat) »
```

Rackoon refuse un bon dont la signature est cassée, qui a été modifié après la signature, dont le certificat ne vient pas de l'autorité de l'entreprise déclarée dans les Réglages, ou qui n'est pas le bon qu'il a émis.

## 🚚 Le voyage d'une baie

Une baie ne reste pas sagement là où on l'a montée. L'onglet **Transferts** la suit jusqu'à destination, même quand elle prend l'avion :

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Planifié
    Planifié --> EnAttente: baie prête
    EnAttente --> Emballage: export seulement (sous vide)
    EnAttente --> EnTransit: départ
    Emballage --> EnTransit: départ, n° de suivi
    EnTransit --> Arrivé: emplacement mis à jour
    Arrivé --> [*]
    EnAttente: En attente
    EnTransit: En transit
```

Quatre types de trajet : ↔️ déplacement pendant l'assemblage, 🏢 autre bâtiment, 📍 livraison sur site, ✈️ expédition à l'étranger. Un transfert pas parti à la date prévue remonte en retard sur l'Accueil et dans le récapitulatif par e-mail.

## 🚀 Démarrer

1. **Essayer sans rien installer** : la [démo en ligne](https://d3fqon.github.io/Rackoon/). Vos essais restent dans votre navigateur, et le bouton « Repartir de zéro » recharge les données fictives.
2. **Utiliser pour de vrai** : téléchargez `Rackoon.html` et ouvrez-le dans Google Chrome, ou lancez `Rackoon_Chrome.bat` qui transmet la session Windows. L'assistant d'installation vous guide pour le dossier partagé et les comptes.
3. **Charger la démo sur votre poste** : *Réglages → Données et sauvegarde → Restaurer depuis un fichier…*, puis `demo/Rackoon_demo.db`.
4. **Lire le manuel** : [docs/Rackoon_Manuel_utilisateur.pdf](docs/Rackoon_Manuel_utilisateur.pdf), 38 pages avec captures.

## 🗂️ Contenu du dépôt

| Chemin | Rôle |
|---|---|
| `Rackoon.html` | 🦝 l'application complète, en un seul fichier |
| `Rackoon_Chrome.bat` | 🪟 lanceur Chrome pour poste Windows |
| `index.html` | ▶ page d'entrée de la démo en ligne (ouvre `Rackoon.html#demo=1`) |
| `demo/Rackoon_demo.db` | 🎭 jeu de données de démonstration, entièrement fictif |
| `docs/` | 📘 manuel utilisateur (PDF) et captures d'écran |
| `tools/` | 🛠️ scripts de génération de la démo, des captures et du manuel (Python + Playwright) |
| `CHANGELOG.md`, `VERSION` | 📝 suivi des versions |
| `LICENSE` | ⚖️ licence PolyForm Noncommercial 1.0.0 |
| `THIRD-PARTY-NOTICES.md` | 📦 licences des composants tiers inclus (MIT, domaine public) |

## 🚧 Limites connues (alpha)

- Testé sur une simulation de dossier partagé : **pas encore validé sur un vrai lecteur réseau** ni avec la politique de sécurité d'une entreprise.
- Pas d'alerte de conflit par enregistrement : si deux personnes modifient le même objet en même temps, la dernière écriture l'emporte.
- La révocation des certificats (liste de révocation, OCSP) n'est pas vérifiée, puisque Rackoon fonctionne hors ligne.
- `Rackoon.html` est un fichier généré : les sources d'origine ne sont pas dans ce dépôt. Les scripts de `tools/` utilisent des chemins `/tmp/p/` à adapter.
- Google Chrome uniquement (la démo en ligne accepte tous les navigateurs).

## 🌍 Contrôle des exportations

Rackoon est publié en source ouverte et librement accessible au public. Il ne contient **aucune implémentation de cryptographie qui lui soit propre** et **ne chiffre aucune donnée** : il se sert de l'API cryptographique standard du navigateur (Web Crypto) pour trois usages d'authentification et d'intégrité seulement, à savoir le hachage des mots de passe (PBKDF2), les empreintes SHA-256 des bons et la **vérification** des signatures numériques des bons de remise. La signature elle-même est faite par le logiciel et la carte de l'utilisateur, pas par Rackoon. À la connaissance de l'auteur, ces usages sont exclus des contrôles visant le chiffrement, et Rackoon, publiquement accessible, relève des exemptions prévues pour les logiciels accessibles au public : « Note générale sur le logiciel » de l'annexe I du règlement (UE) 2021/821 ; aux États-Unis, articles 734.3(b)(3) et 734.7 des Export Administration Regulations (EAR). Aucune classification officielle n'a été demandée. Chaque utilisateur reste seul responsable du respect des lois de son pays et des règles de son organisation. Cette mention est informative et ne constitue pas un avis juridique.

## ⚖️ Licence

© 2026 d3fqon. Rackoon est publié sous la licence **[PolyForm Noncommercial 1.0.0](LICENSE)**.

- ✅ **Autorisé** : lire, essayer, utiliser et modifier pour un usage **non commercial** (personnel, étude, association, enseignement, recherche publique, administration).
- ✋ **Sur accord écrit de l'auteur** : toute utilisation par une entreprise ou à des fins commerciales. Ouvrez une *issue* sur ce dépôt pour en discuter.

L'auteur conserve l'ensemble de ses droits sur le logiciel.

📦 Les composants tiers inclus dans `Rackoon.html` (sql.js, SQLite, Emscripten, QR Code Generator) gardent leur propre licence, MIT ou domaine public : la licence PolyForm ne s'applique pas à eux. Détail et textes complets : [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
