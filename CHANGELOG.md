# Changelog

Version **alpha** : fonctionnalités en cours de construction, non validées en production. Format des données susceptible d'évoluer entre deux versions alpha.

## En cours
- **Démo renouvelée** : projets aux noms de villes (OSLO, LIMA, ROME, DUBLIN), baies OSLO-R01…, clients fictifs « Andes Minería » et « Fjord Data », serveur de temps NTP/PTP ; liste pré-remplie des constructeurs allégée ; textes de l'import Excel rendus génériques. Chaîne d'intégrité du journal de la démo recalculée (de nouveau valide). Captures du README et manuel régénérés.
- **Transferts de baies** (nouvel onglet 🚚) : déplacement pendant l'assemblage, transfert vers un autre bâtiment, livraison à l'emplacement définitif sur le site, expédition à un client à l'étranger. Étapes Planifié → En attente → Emballage (export : société d'emballage sous vide) → En transit (transporteur, n° de suivi) → Arrivé (l'emplacement de la baie est mis à jour, passage « Installée » au choix). Historique complet, export CSV, retards sur l'Accueil et dans le récapitulatif par e-mail. Le « déplacement prévu » de l'ancienne fiche baie est repris automatiquement en transfert planifié.
- **Délais par fournisseur** : délai de commande + délai de livraison approximatifs, réglables dans Approvisionnement ou la fiche constructeur ; ils remplacent le délai par défaut pour tous les articles du fournisseur (un article peut garder son délai propre). Délai **constaté** sur les commandes reçues. La commande pré-remplit la date de livraison.
- **Date de retour en stock** : pour chaque article au seuil ou en dessous, livraison de la commande en cours (en rouge si dépassée) ou date estimée si l'on commande aujourd'hui ; tableau « Articles en manque » dans Approvisionnement, rappel dans le Stock et sur l'Accueil. Commandes de stock en retard ajoutées au récapitulatif par e-mail.
- **Démo enrichie** (`tools/demo_logistique.py`, après `demo.py` et `demo_plus.py`) : délais de 14 fournisseurs, 12 articles de plus avec seuils (dont une rupture), 40 commandes (historique reçu, en cours, en retard, sans date), parcours de baies à chaque étape dont deux expéditions à l'étranger. Clients et prestataires fictifs.
- **Interface** : un emoji par onglet dans le menu, par carte et par ligne « À traiter » du tableau de bord ; cartes chiffrées en dégradé ; courbes des mouvements remplies.
- **Démo plus complète** (`tools/demo_plus.py`) : chaque alerte du tableau de bord a au moins un cas (retours en retard, audits dus, matériel obsolète, baies en problème ou incomplètes, déplacement prévu, étiquettes à imprimer, inventaire en cours…), tous les statuts d'équipement, un an de mouvements. Graphique de la démo sur 12 mois. Les visiteurs déjà venus reçoivent la nouvelle démo automatiquement.

## 0.1.0-alpha — 2026-12-10
Premier dépôt de l'état actuel du projet.

- **Signature des bons de remise de clés avec une carte à puce** : bon PDF avec champ de signature, brouillon Outlook (.eml) avec le bon joint ou lien mailto, import du PDF signé dans Acrobat Reader avec vérification (signature CMS RSA/ECDSA, intégrité, autorité de l'entreprise déclarée dans Réglages, correspondance avec le bon émis).
- **Grands écrans** : la page occupe toute la largeur (plus de limite à 1 360 px) ; le graphique des mouvements garde sa hauteur et la taille de son texte.
- **Licence** : PolyForm Noncommercial 1.0.0, © 2026 d3fqon (usage en entreprise ou commercial sur accord écrit).
- **Démo en ligne** (`#demo=1`, https://d3fqon.github.io/Rackoon/) : jeu de données fictif chargé dans une base à part du navigateur, sans connexion ni assistant, bouton « Repartir de zéro ».

- Stock (matériel projet / consommables / récupération), équipements suivis par n° de série, mouvements, RMA, inventaire, étiquettes QR et Brady.
- Recettes de baies avec **versions** (V1, V2…), rétrofits, suivi de montage, conformité As Built, vue baie.
- Comptes et **profils configurables** (périmètre projets / types de baie).
- **Deux bases** (commune + restreinte) fusionnées dans une seule interface, rattachement par projet ou type de baie.
- Écriture automatique en dossier partagé (verrou court, sans « bâton relais »).
- **Magasin commun** (versement du matériel d'un projet) et **règles d'obsolescence**.
- **Approvisionnement** : délais de livraison, commandes, date « commander avant ».
- **Garanties / achats** et **audits planifiés** sur les équipements (inspiré de Snipe-IT).
- **Remise des clés de baie** avec signature, bon imprimable et restitution.
- Thème clair / sombre.
- Jeu de données de démonstration fictif et manuel utilisateur (PDF).
