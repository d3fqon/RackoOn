import base64,sys
from playwright.sync_api import sync_playwright
NAME=sys.argv[1] if len(sys.argv)>1 else 'Rackoon'
OUT=sys.argv[2] if len(sys.argv)>2 else '/tmp/p/Rackoon_Manuel_utilisateur.pdf'
def img(n,cap):
    b=base64.b64encode(open(f'/tmp/p/img/{n}.png','rb').read()).decode()
    return f'<figure><img src="data:image/png;base64,{b}"><figcaption>{cap}</figcaption></figure>'
def box(t,k='info'):return f'<div class="box {k}">{t}</div>'
CH=[]
def ch(title,body):CH.append((title,body))
ch('Présentation',f'''
<h2>1.1 À quoi sert {NAME}</h2>
<p>{NAME} est un outil d'équipe pour gérer les baies serveurs : le stock (matériel, consommables, récupération), les équipements suivis par numéro de série, les nomenclatures de baies (recettes) et leurs versions, les retours fournisseur (RMA), le suivi de montage, la conformité « As Built », les étiquettes Brady, les inventaires et l'historique des actions.</p>
<h2>1.2 Principes de fonctionnement</h2>
<ul>
<li><b>Un seul fichier</b> : {NAME}.html. Il s'ouvre dans Google Chrome, sans serveur, sans installation et sans Internet.</li>
<li><b>Une vraie base de données SQLite</b> est embarquée dans le fichier. Les données sont stockées dans une base <code>rackoon.db</code> que l'on peut sauvegarder, copier et interroger.</li>
<li><b>Travail à plusieurs</b> : la base est placée dans un dossier partagé du réseau. Chaque modification est enregistrée automatiquement, une à la fois, sans rien demander.</li>
<li><b>Deux bases possibles</b> : une base commune et une base restreinte, dans un dossier aux droits Windows plus limités. Les personnes autorisées voient les deux fusionnées.</li>
<li><b>Identification par la session Windows</b>, sans mot de passe (un mode mot de passe existe aussi).</li>
</ul>
{box("<b>Important.</b> La protection des données repose sur les <b>droits Windows des dossiers réseau</b>. Les profils et l'identification servent à adapter l'écran et à tracer qui fait quoi ; ils ne remplacent pas les droits du dossier.")}
<h2>1.3 Conventions</h2>
<p>Les boutons sont écrits entre guillemets (« Enregistrer »). Les onglets sont dans le menu de gauche. Les captures d'écran montrent des <b>données fictives</b> de démonstration.</p>''')
ch('Installation et premier démarrage',f'''
<h2>2.1 Prérequis</h2>
<ul><li>Google Chrome (Edge n'est pas pris en charge : {NAME} affiche un écran qui invite à ouvrir Chrome).</li><li>Un dossier sur le lecteur réseau, accessible en lecture et écriture à l'équipe, pour la base commune.</li><li>Facultatif : un second dossier, aux accès restreints, pour la base restreinte.</li></ul>
<h2>2.2 Mise en place</h2>
<ol><li>Copiez <b>{NAME}.html</b> et <b>{NAME}_Chrome.bat</b> dans un dossier du réseau lisible par toute l'équipe. Pour la base restreinte, copiez aussi ces fichiers dans son dossier.</li>
<li>Chacun ouvre {NAME} <b>en double-cliquant sur le lanceur {NAME}_Chrome.bat</b>. Le lanceur ouvre Chrome et transmet le nom de la session Windows, ce qui permet de reconnaître la personne sans mot de passe.</li></ol>
{box("Si le lanceur ne trouve pas Chrome, ouvrez le fichier .bat dans le Bloc-notes et remplacez <code>chrome</code> par le chemin complet de chrome.exe.",'warn')}
<h2>2.3 L'assistant d'installation</h2>
<p>Au premier démarrage d'une base vide, un assistant en 7 étapes configure l'outil. « Configurer plus tard » reprend l'ancien écran de première utilisation. L'assistant se relance à tout moment depuis Réglages > Sécurité et accès.</p>
<ol><li><b>Bienvenue</b> : vérifie Chrome, le dossier partagé, SQLite et la détection de votre session Windows.</li>
<li><b>Dossier partagé</b> : vous choisissez le dossier réseau (ou restez en local). Si ce dossier contient déjà une base configurée, elle est chargée et l'assistant s'arrête.</li>
<li><b>Identification</b> : session Windows, mot de passe ou aucune ; nom de l'administrateur.</li>
<li><b>Équipe</b> : association des sessions Windows aux comptes. Un compte peut avoir plusieurs sessions, séparées par « ; ». Une session ne peut appartenir qu'à un seul compte.</li>
<li><b>Mode de secours</b> : mot de passe d'un accès administrateur indépendant des sessions Windows.</li>
<li><b>Options</b> : constructeurs courants, types de baie courants.</li>
<li><b>Récapitulatif</b> : tout est appliqué en une fois.</li></ol>
{img('set_top','Réglages : comptes (avec leur profil) et profils configurables, puis sécurité et accès.')}''')
ch('Comptes, profils et droits',f'''
<h2>3.1 Comptes</h2>
<p>Un compte correspond à une personne (Camille, Julien) ou à un usage (Technicien 1 à 4, projet OSLO). Il a un identifiant, un nom affiché et un <b>profil</b>. En mode session Windows, chaque session Windows est associée à un compte (Réglages > Utilisateurs, colonne « Session Windows »).</p>
<h2>3.2 Profils configurables</h2>
<p>Dans Réglages > Profils, l'administrateur crée, modifie et supprime des profils. Un profil définit :</p>
<ul><li>le <b>niveau de droits</b> : écriture (stock, équipements, baies, inventaire) ou lecture seule ;</li>
<li>les <b>projets visibles</b> : vide = tous ;</li>
<li>les <b>types de baie (châssis) visibles</b> : vide = tous ;</li>
<li>l'option « <b>projets propres à chaque compte</b> » : chaque compte précise alors ses propres projets (cas des profils « projet »).</li></ul>
<p>Exemples : « Lecteur projet OSLO » (lecture, projet OSLO) ; « Équipe stockage » (écriture, projets LIMA et DUBLIN). Le profil Administrateur a tous les droits et ne peut pas être supprimé. Un profil utilisé par des comptes ne peut pas être supprimé : changez d'abord leur profil.</p>
{box("Le périmètre d'un profil filtre ce qui est affiché (équipements, stock, baies, lots, rétrofits, étiquettes, mouvements). Ce n'est pas une protection technique : seuls les droits des dossiers réseau empêchent de lire un fichier.")}
<h2>3.3 Le mode de secours</h2>
<p>Si l'accès administrateur est perdu (session Windows changée, compte supprimé), le <b>mode de secours</b> permet de reprendre la main : sur l'écran « Session non reconnue », choisissez l'accès de secours et saisissez son mot de passe. Ce n'est pas un compte : il n'apparaît pas dans la liste des utilisateurs et n'est lié à aucune session Windows. Son mot de passe se définit ou se change dans Réglages > Sécurité et accès. Conservez-le en lieu sûr.</p>
<h2>3.4 Modes d'identification</h2>
<table><tr><th>Mode</th><th>Fonctionnement</th></tr>
<tr><td>Session Windows (par défaut)</td><td>Reconnaissance automatique via le lanceur Chrome, sans mot de passe. Une session inconnue est refusée.</td></tr>
<tr><td>Mot de passe</td><td>Identifiant et mot de passe (chiffrés dans la base). Premier accès : activation du compte ; un mot de passe provisoire impose un changement.</td></tr>
<tr><td>Aucune</td><td>Pas d'identification : à éviter en dossier partagé.</td></tr></table>''')
ch('Travailler à plusieurs',f'''
<h2>4.1 Enregistrement automatique</h2>
<p>Dès qu'un dossier partagé est connecté (Réglages > Travail à plusieurs), tout le monde peut consulter et modifier en même temps. Chaque modification est une courte transaction : {NAME} prend un verrou, recharge la base si un collègue l'a modifiée, applique la modification, l'enregistre puis libère le verrou. Si la base est occupée, il réessaie pendant 30 secondes.</p>
<p>La barre du haut indique « Connecté · à jour », « Enregistrement… » ou « X enregistre… », ainsi que la dernière modification (nom et heure). L'écran se rafraîchit seul toutes les 6 secondes quand la base a changé.</p>
{box("<b>Même fiche modifiée par deux personnes</b> : c'est le dernier enregistrement qui l'emporte, sans avertissement. Pour les actions longues (import Excel, restauration), les autres patientent le temps de l'opération.",'warn')}
<h2>4.2 Base commune et base restreinte</h2>
<p>Réglages > Travail à plusieurs > « Connecter une base restreinte… » : choisissez un second dossier, aux droits Windows plus limités, puis indiquez les <b>projets</b> et/ou les <b>types de baie</b> à y placer.</p>
<ul><li>Une baie est restreinte si son projet <b>ou</b> son type de baie est listé. Ce qui s'y rattache la suit : positions, étiquettes, lots, rétrofits et équipements montés dedans.</li>
<li>Les équipements, articles et mouvements d'un projet listé sont aussi dans la base restreinte.</li>
<li>Avec accès aux deux dossiers, tout est fusionné dans la même interface. Sans accès, seule la base commune est visible, sans message d'erreur.</li>
<li>Chaque base a son verrou ; deux personnes peuvent écrire en même temps si elles travaillent dans des bases différentes.</li>
<li>Les actions sur des objets restreints apparaissent dans le journal commun sous « Objet de la base restreinte » ; le détail est dans <code>journal_restreint.log</code>, dans le dossier restreint.</li></ul>
{box("<b>Limites</b> : un équipement qui n'est monté dans aucune baie ne suit que son propre projet. Un numéro de série écrit dans un commentaire, sans le nom de l'équipement, peut apparaître dans le journal commun. Une personne sans accès à la base restreinte qui saisit un projet restreint écrit dans la base commune.",'warn')}''')
ch('Reprendre les données du classeur Excel',f'''
<p>Réglages > « Classeur Excel de gestion des stocks (import / export) » lit directement le classeur « Gestion des Stocks » (.xlsx ou .xlsm, macros ignorées) : inventaire des articles et équipements, journal Entrée / Sortie, nomenclatures, baies installées. L'import fusionne avec l'existant (mise à jour par référence ou par repère) et signale les anomalies. Un export au format Excel recrée les mêmes onglets.</p>
<ol><li>Faites d'abord une sauvegarde (chapitre 8).</li><li>Réglages > « Importer le classeur Excel… », choisissez le fichier, relisez le rapport, validez.</li><li>Contrôlez les totaux dans Stock et Équipements.</li></ol>''')
ch('Utiliser l’application, onglet par onglet',f'''
<h2>6.1 Accueil</h2><p>Tableau de bord : équipements suivis, disponibles, affectés, en RMA, articles sous le seuil, baies suivies ; courbe des mouvements (30 jours, 3 mois, 12 mois) ; liste « À traiter » ; répartition par statut, conformité des baies et stock par nature.</p>{img('home','Accueil.')}
<h2>6.2 Stock</h2><p>Liste des articles avec quantité, seuil, emplacement. Trois natures : <b>matériel</b> (rattaché à un projet), <b>consommable</b> (avec code d'imputation) et <b>récupération</b> (commune, avec un état à tester). Un article est suivi par <b>quantité</b> ou par <b>numéro de série</b> (chaque exemplaire devient un équipement).</p><p>Sous le seuil, la colonne « Seuil » indique aussi <b>quand l'article sera de nouveau disponible</b> : 📦 et la date de livraison de la commande en cours, ou ≈ et la date de retour si l'on commandait aujourd'hui, avec le délai du fournisseur (voir « Approvisionnement »).</p>{img('stock','Stock.')}
<h2>6.3 Équipements</h2><p>Les exemplaires suivis par numéro de série : statut (En stock, Affecté, En RMA, En maintenance…), emplacement, firmware, projet. On les affecte à une baie ou à une personne, on les retourne, on les déplace en lot.</p>{img('equip','Équipements.')}
<h2>6.4 Mouvements</h2><p>Journal des entrées et sorties de stock (date, auteur, article, quantité, destination, projet, code d'imputation). Les mouvements se saisissent ici ou sont créés par les actions sur les équipements. Export CSV disponible.</p>{img('mv','Mouvements.')}
<h2>6.5 RMA</h2><p>Retours fournisseur : ouverture depuis un équipement (motif), envoi (n° de RMA fournisseur), clôture avec résolution (réparé, remplacé, non réparable, avoir). La procédure propre à chaque constructeur est consultable.</p>{img('rma','RMA.')}
<h2>6.6 Baies : recettes et versions</h2>
<p>Un onglet « Baies » contient les <b>recettes</b> (nomenclatures) : la liste du matériel d'une baie. Chaque recette a une <b>version</b> (V1, V2…) et un <b>statut</b> : Actuelle, Ancienne ou Brouillon.</p>
<ul><li><b>Nouvelle version</b> : copie la recette en V+1 (modifiable ensuite) et peut passer la précédente en « Ancienne ». Les versions <b>cohabitent</b> : l'ancienne reste utilisable.</li><li><b>Archiver / Réactiver</b> change le statut.</li><li>Sous la liste, <b>« Parc et besoins par version »</b> indique, par version, le nombre de baies, ce qui reste à monter, les salles, puis les besoins cumulés en matériel face au stock.</li></ul>{img('bays_full','Recettes avec versions, et parc et besoins par version.')}
<h2>6.7 Production</h2><p>« Que peut-on préparer ? » : nombre de baies réalisables selon le stock, facteur limitant, besoins cumulés. « Créer les lots » génère une palette par baie avec sa liste de préparation ; le stock est déduit au picking.</p>{img('prod','Production.')}
<h2>6.8 Suivi des baies</h2><p>Chaque baie physique : repère, recette cible, statut (À monter, En montage, Montée, Testée, Installée, En rétrofit), salle, problème, matériel manquant, commande, transfert en cours. Le bouton <b>« 🚚 Transfert… »</b> prépare un déplacement ou une expédition (voir 6.9). Le bouton <b>« Vers version… »</b> crée un <b>rétrofit vers une autre version</b> : les lignes de matériel sont calculées d'après la différence entre les deux recettes. La baie garde sa recette réelle jusqu'à la fin du rétrofit, puis passe à la nouvelle.</p>{img('suivi','Suivi des baies.')}
<h2>6.9 Transferts</h2><p>Le parcours physique des baies : déplacement pendant l'assemblage, transfert vers un autre bâtiment, livraison à l'emplacement définitif sur le site, expédition à un client à l'étranger. Chaque transfert avance par étapes (Planifié → En attente → Emballage pour l'étranger → En transit → Arrivé) ; à l'arrivée, l'emplacement de la baie est mis à jour. Détails au chapitre « Magasin commun, obsolescence, approvisionnement, transferts ».</p>
<h2>6.10 Conformité (As Built)</h2><p>Compare le matériel prévu par la recette aux équipements affectés à la baie : complet, incomplet, excédent. La recette réelle est comparée à la recette cible.</p>{img('asb','Conformité.')}
<h2>6.11 Vue baie</h2><p>Représentation de la baie en unités (U) : positions, faces avant et arrière, équipements posés et étiquettes imposées.</p>{img('rack','Vue baie.')}
<h2>6.12 Étiquettes</h2><p>Types et formats d'étiquettes (Brady i3300), génération et suivi de pose pour les équipements et les baies. Les formats se règlent dans Réglages.</p>{img('etq','Étiquettes.')}
<h2>6.13 Inventaire</h2><p>Campagnes de comptage : on compte, l'outil calcule les écarts, puis la clôture peut appliquer les corrections au stock.</p>{img('inv','Inventaire.')}
<h2>6.14 Historique</h2><p>Journal de toutes les actions. Filtres par utilisateur, action, dates et texte ; pagination ; export CSV. Chaque ligne porte une empreinte chaînée : « <b>Vérifier l'intégrité</b> » détecte toute modification après coup. « <b>Archiver et purger…</b> » exporte puis retire les anciennes lignes en gardant la chaîne valide. En dossier partagé, des onglets affichent les modifications et les connexions de chacun.</p>{img('log','Historique.')}
<h2>6.15 Réglages</h2><p>Utilisateurs, profils, sécurité et accès (mode d'identification, lanceur, mode de secours, assistant), import/export Excel, formats d'étiquettes, CSV, sauvegarde, dossier partagé et base restreinte, requêtes SQL, remise à zéro.</p>''')
ch('Magasin commun, obsolescence, approvisionnement, transferts',f'''
<h2>Magasin commun</h2>
<p>Quand un projet se termine (ou libère du matériel), son stock peut être <b>versé au magasin commun</b> : il perd son rattachement au projet et devient utilisable par tous.</p>
<ul><li><b>Stock &gt; « Magasin commun… »</b> : choisissez un projet ; ses articles et ses équipements disponibles (en stock / spare) passent au magasin commun.</li>
<li><b>Équipements &gt; « → Magasin commun »</b> : cochez des équipements précis, puis cliquez.</li>
<li>Chaque transfert est tracé (mouvement « Transfert Interne », note « Ex-projet X »). Les filtres « rattachement » du Stock et des Équipements isolent le magasin commun ou un projet.</li></ul>
<h2>Matériel obsolète : les règles</h2>
<p>Dans <b>Réglages &gt; Règles d'obsolescence</b> (administrateur), on définit ce qui est obsolète sans marquer les articles un par un.</p>
<ul><li>Une règle = un <b>niveau</b> (Obsolète, Fin de vie ou Exception) + une condition sur un champ (catégorie, fournisseur, référence, désignation, P/N) avec <i>contient / égal à / commence par / finit par</i>, et une seconde condition facultative (ET).</li>
<li>Exemples : désignation contient « cat. 5 » → câbles obsolètes ; fournisseur égal à HPE <b>et</b> désignation contient « Gen9 » → fin de vie.</li>
<li>« Ajouter des règles types » crée des modèles à adapter. Une règle « Exception » protège un article des autres règles.</li>
<li>Les étiquettes <b>Obsolète</b> / <b>Fin de vie</b> apparaissent dans le Stock, les Équipements et les recettes (alerte si une recette utilise du matériel obsolète). Un article obsolète n'est plus proposé à la commande, et l'Accueil signale les équipements obsolètes encore disponibles.</li></ul>
{img('obs',"Règles d'obsolescence (données fictives)")}
{img('stock_obs','Stock filtré sur le matériel obsolète')}
<h2>Approvisionnement et délais de livraison</h2>
<p>L'onglet <b>Approvisionnement</b> indique <b>quand</b> passer commande et <b>quand</b> un article manquant sera de nouveau disponible. Pour chaque article il combine : le stock disponible, les quantités déjà commandées, le seuil d'alerte, le besoin des baies encore à monter (d'après leurs recettes), la consommation des 90 derniers jours et le <b>délai</b> d'obtention.</p>
<h2>Délais par fournisseur</h2>
<p>Les délais se règlent <b>par fournisseur</b>, en deux parties approximatives, dans le tableau « 🚚 Délais par fournisseur » (bouton « Délais… ») ou dans la fiche du constructeur (onglet RMA) :</p>
<ul><li><b>Délai de commande</b> : du besoin à l'envoi du bon de commande (devis, validation, achat).</li>
<li><b>Délai de livraison</b> : de l'envoi de la commande à la réception.</li>
<li>Leur somme vaut pour tous les articles de ce fournisseur. Un article peut garder un <b>délai propre</b> (colonne « Délai », par exemple un serveur configuré sur mesure) ; sans délai propre ni délai fournisseur, le <b>délai par défaut</b> s'applique (14 jours, modifiable par l'administrateur). Sous le nombre de jours, la colonne indique d'où vient le délai : article, nom du fournisseur ou « par défaut ».</li>
<li>La colonne <b>« Constaté »</b> donne le délai réel moyen des commandes déjà reçues de ce fournisseur (de « commandée le » à « reçue le ») : en rouge s'il dépasse de plus de 20 % le délai annoncé, signe qu'il faut l'ajuster.</li></ul>
{img('appro_lead','Délais par fournisseur et délai constaté (données fictives)')}
<h2>Commander et suivre le retour en stock</h2>
<ul><li>« Commander avant » = date limite pour ne pas passer sous le seuil, compte tenu du délai. Si le stock est déjà sous le seuil ou ne couvre pas le besoin des baies, c'est « maintenant ».</li>
<li>« Commander » enregistre la commande (quantité, livraison prévue, n°). La date de livraison est <b>pré-remplie</b> avec le délai du fournisseur : corrigez-la si le fournisseur annonce autre chose. « Réceptionner » entre la marchandise en stock (ou ouvre la saisie des numéros de série) et clôt la commande. Une commande dont la date est passée est signalée en retard, dans l'onglet et dans le récapitulatif envoyé par e-mail.</li>
<li><b>« De nouveau dispo »</b> et le tableau <b>« Articles en manque »</b> répondent à la question « quand pourra-t-on de nouveau en sortir ? » pour tous les articles au seuil ou en dessous : 📦 = livraison annoncée de la commande en cours (en rouge si elle est dépassée : à relancer) ; ≈ = pas encore de commande, date de retour si l'on commande aujourd'hui. Une commande sans date reçoit une date estimée (commandée le + délai).</li>
<li>La liste « Commandes » montre les commandes en cours puis les 8 dernières reçues ; la case « tout l'historique » affiche les autres.</li>
<li>L'Accueil affiche le nombre d'articles à commander dans les 7 jours.</li></ul>
{img('appro','Onglet Approvisionnement (données fictives)')}
{img('appro_manque','Articles en manque : date de retour prévue (données fictives)')}
{box("La consommation est estimée sur les sorties des 90 derniers jours : pour un article rarement sorti, la suggestion repose surtout sur le seuil et le besoin des baies. Les délais restent des estimations : le délai constaté aide à les garder réalistes.",'info')}
<h2>Transferts de baies : du hall d'assemblage au client</h2>
<p>Une baie vit plusieurs déplacements : elle est <b>assemblée</b> dans une salle (et parfois déplacée pendant l'assemblage), puis souvent <b>mise en attente</b> d'un mouvement vers un autre bâtiment, et enfin <b>livrée</b> à son emplacement définitif sur le site de l'entreprise ou <b>expédiée</b> à un client à l'étranger. L'onglet <b>Transferts</b> suit ce parcours.</p>
<table><tr><th>Type</th><th>Usage</th><th>Étapes</th></tr>
<tr><td>↔️ Déplacement interne</td><td>D'une salle à une autre pendant l'assemblage</td><td rowspan="3">Planifié → En attente → En transit → Arrivé</td></tr>
<tr><td>🏢 Autre bâtiment</td><td>Vers un autre bâtiment de l'entreprise (zone d'attente, salle d'essais…)</td></tr>
<tr><td>📍 Livraison sur site</td><td>Vers l'emplacement définitif sur le site</td></tr>
<tr><td>✈️ Expédition étranger</td><td>Chez un client à l'étranger : client, pays, adresse, société d'emballage, transporteur, n° de suivi</td><td>Planifié → En attente → <b>Emballage</b> → En transit → Arrivé</td></tr></table>
<ul><li>Créer : « + Transfert » dans l'onglet, ou « 🚚 Transfert… » sur la ligne de la baie dans Suivi baies. Le départ est pré-rempli avec l'emplacement actuel. Une baie n'a qu'un transfert en cours à la fois.</li>
<li>Avancer : le bouton bleu passe à l'étape suivante (⏸️ Prête, 📦 Emballage, 🚛 Partie avec transporteur et n° de suivi, 🏁 Arrivée). « 🏁 Arrivée » est aussi proposé directement, pour un simple déplacement.</li>
<li><b>Export</b> : l'étape <b>Emballage</b> correspond à l'intervention de la société qui emballe la baie dans un <b>emballage spécial sous vide</b> ; on note la société, la date prévue et la date réelle d'emballage.</li>
<li>À l'<b>arrivée</b>, l'emplacement de la baie devient la destination (« Client : … » pour l'étranger). Pour une livraison sur site ou une expédition, la baie peut passer en même temps au statut « Installée ».</li>
<li>Un transfert qui n'est pas parti à la date prévue est signalé <b>en retard</b> (onglet, Accueil, récapitulatif par e-mail). « ✕ » annule un transfert en cours (il reste dans l'historique) ; « Tous (historique) » montre le parcours complet de chaque baie ; « Export CSV » sort la liste.</li></ul>
{img('trf','Onglet Transferts : un transfert à chaque étape (données fictives)')}
{img('trf_form',"Expédition à l'étranger : client, emballage sous vide, transport")}
{box("Les anciennes bases qui avaient un « déplacement prévu » sur la fiche d'une baie le retrouvent automatiquement dans l'onglet Transferts, en transfert planifié.",'info')}
''')
ch('Clés de baie, garanties, audits, thème sombre',f'''
<h2>Remise des clés d'une baie</h2>
<p>Dans <b>Suivi baies</b>, le bouton <b>« Clés… »</b> ouvre l'historique des clés de la baie et le formulaire de remise : nom de la personne qui reçoit, équipe, bâtiment, bureau, nombre de clés, date, notes, et une <b>signature tracée à la souris, au stylet ou au doigt</b>.</p>
<ul><li>La remise est enregistrée avec le nom de l'agent qui la fait (« Remis par ») et tracée dans l'historique.</li>
<li>« Bon à imprimer » produit un bon de remise (avec la signature) à imprimer ou à enregistrer en PDF.</li>
<li>« Restituer » enregistre le retour des clés. Une nouvelle remise sur une baie déjà remise fait passer l'ancienne en « Transférée ».</li>
<li>Un badge 🔑 avec le nom du détenteur apparaît sur la ligne de la baie. Les baies de la base restreinte gardent leurs remises dans la base restreinte.</li></ul>
{box("<b>Valeur de la signature tracée.</b> C'est une trace (image de la signature, nom, date, auteur de la remise) : elle n'a pas la valeur d'une signature électronique. Pour une preuve plus forte, faites signer le bon avec la carte à puce (ci-dessous).",'info')}
<h2>Faire signer le bon avec une carte à puce</h2>
<p>Si la personne a une carte professionnelle avec un certificat de l'entreprise, indiquez son <b>e-mail</b> dans le formulaire de remise et laissez le cadre de signature vide. Le circuit est le suivant :</p>
<ol><li><b>« Envoyer pour signature »</b> produit le bon en PDF (avec un champ de signature) et propose un <b>brouillon Outlook (.eml)</b> déjà adressé, le bon en pièce jointe. Le lien « mailto » ouvre aussi la messagerie, mais sans pièce jointe : le PDF est alors téléchargé pour être joint à la main.</li>
<li>La personne ouvre le PDF dans <b>Adobe Acrobat Reader</b>, clique dans le cadre « Signature du destinataire », choisit le certificat de sa carte, saisit son code PIN, enregistre, puis renvoie le PDF signé.</li>
<li><b>« Importer le bon signé… »</b> vérifie le fichier : signature intacte, document non modifié depuis la signature, certificat valable à la date de signature et émis par une autorité déclarée dans <b>Réglages → Signature numérique des bons</b>, et PDF identique au bon émis par Rackoon. Si tout est bon, la remise passe en <b>« Signé (certificat) »</b> et le PDF signé est conservé (« Voir le bon signé »).</li></ol>
{box("<b>À préparer une fois.</b> Un administrateur dépose dans Réglages le certificat de l'autorité racine de l'entreprise (et des autorités intermédiaires), au format .cer, .crt, .pem ou .p7b, fourni par le service informatique. Sans autorité déclarée, une signature intacte est acceptée avec un avertissement. La révocation des certificats n'est pas vérifiée (Rackoon fonctionne hors ligne).",'info')}
{img('keys','Historique et remise des clés (données fictives)')}
<h2>Garanties et achats</h2>
<p>Chaque équipement peut porter une date d'achat, une fin de garantie et un n° de commande d'achat (formulaires d'ajout et de modification). Les filtres « Garantie expirée / expire sous 90 j » et les badges de la liste, ainsi que l'Accueil, signalent les garanties à surveiller.</p>
{img('equip_war','Équipements filtrés sur les garanties à surveiller')}
<h2>Audits planifiés</h2>
<p>« Marquer audité » (Équipements, après sélection) enregistre la date du jour et planifie le prochain audit selon l'intervalle défini dans Réglages (12 mois par défaut, 0 pour désactiver). Les audits échus apparaissent sur l'Accueil et dans le filtre « Audit échu ».</p>
<h2>Thème clair / sombre</h2>
<p>Le bouton « Thème » en haut à droite bascule entre les deux thèmes ; le choix est mémorisé sur le poste.</p>
{img('dark','Thème sombre')}
''')
ch('Scénarios courants',f'''
<h2>7.1 Réceptionner du matériel</h2><ol><li>Stock > créer l'article s'il n'existe pas (suivi par n° de série ou par quantité).</li><li>Matériel à n° de série : « Ajouter des équipements » et saisir les numéros ; sinon enregistrer un mouvement d'entrée.</li></ol>
<h2>7.2 Récupération</h2><p>Créez l'article en nature « Récupération » : il est commun à tous les projets, avec un état (à tester, bon, à réparer).</p>
<h2>7.3 Affecter un équipement à une baie</h2><p>Équipements > « Affecter », destination = repère de la baie. La conformité de la baie se met à jour.</p>
<h2>7.4 Gérer un retour fournisseur</h2><ol><li>RMA > ouvrir depuis l'équipement, avec le motif.</li><li>Renseigner le n° de RMA fournisseur et marquer « envoyé ».</li><li>À la réception : clôturer avec la résolution ; le stock se réajuste.</li></ol>
<h2>7.5 Passer des baies à une nouvelle version</h2><ol><li>Baies > « Nouvelle version » sur la recette, puis modifier ses lignes.</li><li>Suivi baies > « Vers version… » sur chaque baie concernée.</li><li>Réaliser les lignes du rétrofit ; à « Terminé », la baie passe à la nouvelle version.</li><li>Consulter « Parc et besoins par version » pour anticiper le matériel.</li></ol>
<h2>7.6 Ajouter un compte projet en lecture</h2><ol><li>Réglages > Profils > « + Profil » : droits « Lecture seule », projets visibles = le projet.</li><li>Réglages > « + Utilisateur » : identifiant, profil, puis la session Windows.</li></ol>
<h2>7.7 Restreindre un projet</h2><ol><li>Connecter la base restreinte (chapitre 4).</li><li>Indiquer le projet et/ou les types de baie à y placer.</li><li>Vérifier avec un poste sans accès au dossier restreint.</li></ol>
<h2>7.8 Expédier une baie à l'étranger</h2><ol><li>Suivi baies > « 🚚 Transfert… » sur la baie, type « Expédition étranger » : client, pays, adresse, société d'emballage, date d'emballage, date de départ.</li><li>Quand la baie est prête : « ⏸️ Prête ». Quand l'emballeur intervient : « 📦 Emballage ».</li><li>Au départ du camion : « 🚛 Partie », avec le transporteur et le n° de suivi.</li><li>À la réception chez le client : « 🏁 Arrivée » ; la baie passe « Installée » et son emplacement devient le client.</li></ol>
<h2>7.9 Savoir quand un article revient en stock</h2><ol><li>Approvisionnement > « Articles en manque » : date de livraison de la commande en cours, ou date estimée si l'on commande aujourd'hui.</li><li>Commande en rouge : relancer le fournisseur et noter la nouvelle date annoncée.</li><li>Pour fiabiliser les estimations : ajuster les délais du fournisseur d'après la colonne « Constaté ».</li></ol>''')
ch('Données, sauvegarde et SQL',f'''
<h2>8.1 Où sont les données ?</h2><p>En mode local, dans la mémoire du navigateur de ce poste. En mode partagé, dans <code>rackoon.db</code> du dossier partagé (et du dossier restreint). Un cache est conservé dans le navigateur.</p>
<h2>8.2 Sauvegarder / restaurer</h2><p>Réglages > « Sauvegarder dans un fichier » produit un fichier <b>.db</b> (SQLite). « Restaurer depuis un fichier… » le recharge (les anciennes sauvegardes .json sont aussi acceptées). Faites une sauvegarde avant toute opération importante, et rangez-la sur le réseau.</p>
<h2>8.3 Requêtes SQL</h2><p>Réglages > Requêtes SQL (administrateur) : chaque onglet est une table, les colonnes portent le nom des en-têtes. Les requêtes sont en lecture seule (SELECT), exportables en CSV. Exemple : <code>select Projet, Statut, count(*) from Equipements group by 1, 2</code>.</p>
<h2>8.4 Exporter</h2><p>Réglages : exports CSV (stock, équipements, RMA, lots, suivi, transferts, commandes, rétrofits, nomenclatures) et export Excel complet.</p>''')
ch('Dépannage',f'''
<table><tr><th>Symptôme</th><th>Piste</th></tr>
<tr><td>« Ouvrez {NAME} avec Google Chrome »</td><td>Le fichier a été ouvert avec Edge. Utilisez le lanceur {NAME}_Chrome.bat.</td></tr>
<tr><td>« Session non reconnue »</td><td>Demandez à un administrateur d'associer votre session Windows à un compte (Réglages > Utilisateurs), ou utilisez le mode de secours.</td></tr>
<tr><td>« Ouvrir avec le lanceur »</td><td>Le fichier a été ouvert directement. Passez par le fichier .bat.</td></tr>
<tr><td>« Dossier partagé non reconnecté »</td><td>Chrome demande de ré-autoriser le dossier : bouton « Reconnecter ».</td></tr>
<tr><td>« La base est occupée »</td><td>Une autre personne enregistre. Réessayez dans un instant ; un verrou oublié expire seul après 45 secondes.</td></tr>
<tr><td>« Verrou perdu… »</td><td>Connexion lente : la modification n'a pas été enregistrée, recommencez.</td></tr>
<tr><td>« Base restreinte inaccessible »</td><td>Vous n'avez pas les droits Windows sur son dossier, ou il faut le reconnecter.</td></tr>
<tr><td>Données manquantes</td><td>Peut-être un projet ou un type de baie restreint, ou un profil à périmètre limité.</td></tr></table>
<p>Pour toute anomalie, notez le message affiché et l'heure ; l'Historique permet de retrouver l'action.</p>''')
css='''@page{size:A4;margin:18mm 16mm 18mm 16mm}body{font:10.5pt/1.5 "Inter","Helvetica Neue",Arial,sans-serif;color:#1b2430}
h1{font-size:22pt;color:#0f2c5c;border-bottom:3px solid #2a73d6;padding-bottom:6px;margin:0 0 14px;page-break-before:always}
h2{font-size:13pt;color:#16408a;margin:18px 0 6px;page-break-after:avoid}p,li{margin:4px 0}ul,ol{padding-left:20px}
figure{margin:10px 0;page-break-inside:avoid}figure img{width:100%;border:1px solid #cfd8e6;border-radius:6px}figcaption{font-size:9pt;color:#667;text-align:center;margin-top:3px}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:9.5pt}td,th{border:1px solid #cfd8e6;padding:5px 8px;vertical-align:top;text-align:left}th{background:#eef3fb}
code{background:#eef3fb;padding:1px 4px;border-radius:3px;font-size:9.5pt}.box{border-left:4px solid #2a73d6;background:#eef5ff;padding:8px 12px;margin:10px 0;border-radius:3px;page-break-inside:avoid}.box.warn{border-color:#d98a00;background:#fff6e5}
.cover{height:240mm;display:flex;flex-direction:column;justify-content:center;background:linear-gradient(160deg,#0a1a36,#1450b8);color:#fff;padding:0 20mm;margin:-18mm -16mm 0;height:297mm}.cover h1{color:#fff;border:0;font-size:40pt;margin:0;page-break-before:avoid}.cover p{font-size:14pt;margin:6px 0;color:#cfe0ff}
.toc li{margin:6px 0;font-size:11.5pt}'''
toc=''.join(f'<li>{i+1}. {t}</li>' for i,(t,_) in enumerate(CH))
html=f'<html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="cover"><h1>{NAME}</h1><p>Gestion des baies et du stock</p><p>Manuel d\'utilisation</p><p style="margin-top:40px;font-size:11pt">Version alpha 0.1 · décembre 2026<br>© 2026 d3fqon · licence PolyForm Noncommercial 1.0.0 (usage non commercial ; usage en entreprise sur accord écrit de l\'auteur)</p></div><h1>Sommaire</h1><ol class="toc" style="list-style:none;padding:0">{toc}</ol>'
for i,(t,b) in enumerate(CH):
    html+=f'<h1>{i+1}. {t}</h1>'+b.replace('<h2>','<h2>',1)
html+='</body></html>'
open('/tmp/p/manual.html','w',encoding='utf-8').write(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('file:///tmp/p/manual.html');pg.wait_for_timeout(800)
    pg.pdf(path=OUT,format='A4',print_background=True,display_header_footer=True,header_template='<div></div>',footer_template=f'<div style="font-size:8px;width:100%;text-align:center;color:#778">{NAME} · Manuel d\'utilisation · page <span class="pageNumber"></span> / <span class="totalPages"></span></div>',margin={'top':'18mm','bottom':'18mm','left':'16mm','right':'16mm'})
    b.close()
print('ok')
