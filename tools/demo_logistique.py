# Troisième étape de la démo (après demo.py puis demo_plus.py) : délais par fournisseur, articles et seuils en plus,
# historique de commandes (reçues, en cours, en retard) et transferts de baies (déplacements, autre bâtiment,
# livraison sur site, expédition à l'étranger avec emballage sous vide). Toutes les sociétés clientes et prestataires sont fictives.
# Usage : python3 tools/demo_logistique.py <Rackoon.html> <demo.db entrée> <demo.db sortie>   (Selenium + Chromium)
import sys, time, base64, random, datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
HTML, DB_IN, DB_OUT = sys.argv[1:4]
T0 = datetime.date.today()
def j(n): return (T0 + datetime.timedelta(days=n)).isoformat()
def start():
    o = webdriver.ChromeOptions(); o.binary_location = "/usr/bin/chromium"
    for a in ("--headless=new", "--no-sandbox", "--window-size=1366,900"): o.add_argument(a)
    o.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    d = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=o); d.set_script_timeout(120); return d
d = start()
d.get(f'file://{HTML}#noauth=1&nowizard=1&db=logist')
for _ in range(60):
    if d.execute_script("return !!document.querySelector('#nav button')"): break
    time.sleep(.5)
b = base64.b64encode(open(DB_IN, 'rb').read()).decode()
d.execute_async_script("""const done=arguments[1];(async(b)=>{const bin=atob(b),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);await __rackoon.dbLoad(u);window.setup();await __rackoon.saveNow();await refresh();window.C=(f,...a)=>new Promise((ok,ko)=>google.script.run.withSuccessHandler(ok).withFailureHandler(e=>ko(e.message))[f](...a))})(arguments[0]).then(()=>done(1),e=>done('ERR '+e))""", b)
def C(f, *a):
    r = d.execute_async_script("const done=arguments[2];C(arguments[0],...arguments[1]).then(r=>done({ok:r===undefined?null:r}),e=>done({err:String(e)}))", f, list(a))
    if 'err' in r: print('ERR', f, r['err'][:200]); return None
    return r['ok']
def J(js): return d.execute_script("return " + js)
random.seed(23)

# 1. Délais approximatifs par fournisseur (commande = devis + validation + bon ; livraison = de la commande à la réception)
LEAD = {'Cisco': (5, 35), 'Dell': (5, 21), 'HPE': (7, 42), 'APC': (3, 14), 'Fortinet': (5, 28), 'Rittal': (3, 10), 'Legrand': (2, 5),
        'Schneider': (2, 7), 'Brady': (2, 4), 'Micron': (4, 18), 'ATEN': (3, 12), 'StarTech': (2, 6), 'Schroff': (4, 21), 'Meinberg': (10, 45)}
for n, (c, l) in LEAD.items(): C('api_setVendorLead', {'name': n, 'cmdDays': c, 'shipDays': l})
# délais propres : seul le serveur configuré sur mesure garde le sien ; les autres suivent leur fournisseur
for ref in ['SRV-1U-B2', 'SW-48-C1', 'PDU-V-E1', 'CAB-RJ45-3M']: C('api_setLead', {'ref': ref, 'lead': 0})
C('api_setLead', {'ref': 'SRV-2U-A1', 'lead': 70})

# 2. Articles en plus, avec seuils d'alerte (certains sous le seuil, un en rupture)
NEW = [  # ref, désignation, catégorie, fournisseur, nature, qté, seuil, salle, armoire, emplacement, unité
    ('SFP-10G-SR', 'Module optique SFP+ 10G SR', 'Réseau', 'Cisco', 'mat', 24, 10, 'Magasin', 'Armoire C', 'Tiroir 2', ''),
    ('SSD-960', 'SSD 960 Go 2,5" (serveurs)', 'Serveurs', 'Micron', 'mat', 6, 8, 'Magasin', 'Armoire B', 'Bac 4', ''),
    ('RAM-32G', 'Barrette mémoire 32 Go DDR4', 'Serveurs', 'Micron', 'mat', 40, 16, 'Magasin', 'Armoire B', 'Bac 5', ''),
    ('PSU-800', 'Alimentation serveur 800 W', 'Énergie', 'HPE', 'mat', 4, 4, 'Magasin', 'Armoire B', 'Étagère 3', ''),
    ('KVM-1U', 'Console KVM 1U 8 ports', 'Réseau', 'ATEN', 'mat', 2, 1, 'Magasin', 'Armoire D', 'Étagère 1', ''),
    ('OPT-LC-2M', 'Jarretière optique LC-LC 2 m', 'Câblage', 'StarTech', 'mat', 120, 50, 'Magasin', 'Armoire C', 'Bac 1', ''),
    ('CAB-RJ45-1M', 'Câble RJ45 cat. 6A 1 m', 'Câblage', 'Legrand', 'mat', 0, 40, 'Magasin', 'Armoire C', 'Bac 3', ''),
    ('VIS-M6', 'Écrous cage + vis M6 (sachet de 50)', 'Consommables', 'Rittal', 'conso', 7, 10, 'Magasin', 'Armoire A', 'Tiroir 1', 'sachet'),
    ('BLANK-1U', 'Obturateur 1U', 'Mécanique', 'Rittal', 'mat', 60, 30, 'Magasin', 'Armoire A', 'Étagère 2', ''),
    ('ROOF-FAN', 'Toit ventilé pour baie 42U', 'Mécanique', 'Schroff', 'mat', 1, 2, 'Hall intégration', '', 'Zone mécanique', ''),
    ('GAINE-20', 'Gaine tressée 20 mm (rouleau 10 m)', 'Consommables', 'Legrand', 'conso', 9, 4, 'Magasin', 'Armoire A', 'Tiroir 3', 'rouleau'),
    ('NTP-PTP', 'Serveur de temps NTP/PTP 1U', 'Réseau', 'Meinberg', 'mat', 1, 1, 'Magasin', 'Armoire D', 'Étagère 2', ''),
]
for r, n, cat, sup, nat, qty, mn, room, cab, loc, unit in NEW:
    C('api_saveItem', {'orig': '', 'ref': r, 'name': n, 'cat': cat, 'room': room, 'cab': cab, 'loc': loc, 'sup': sup, 'proj': '', 'imp': 'IMP-4410' if nat != 'conso' else '',
                       'nat': nat, 'unit': unit, 'qty': qty, 'min': mn, 'mode': 'qty', 'fwTarget': ''})
# seuils revus sur les articles existants (un stock de sécurité réaliste par famille)
for ref, mn in [('CAB-RJ45-3M', 60), ('CAB-SFP-1M', 40), ('CAB-C13', 80), ('CAB-RJ45-5E', 40), ('UPS-3K-F1', 1), ('SW-24-C2', 1)]:
    it = J(f"Object.assign({{}},D.items.find(i=>i.ref==='{ref}'))")
    it.update({'orig': ref, 'min': mn}); C('api_saveItem', it)
# sorties récentes : les nouveaux articles ont une consommation (pour la date limite de commande)
for ref, q, pj in [('SFP-10G-SR', 6, 'ROME'), ('SSD-960', 4, 'DUBLIN'), ('RAM-32G', 8, 'DUBLIN'), ('OPT-LC-2M', 30, 'OSLO'), ('BLANK-1U', 12, 'LIMA'), ('VIS-M6', 3, 'DUBLIN'), ('GAINE-20', 2, 'ROME')]:
    C('api_movement', {'type': 'Sortie', 'ref': ref, 'qty': q, 'dest': pj + '-R01', 'comment': 'Montage baie', 'proj': pj, 'imp': 'IMP-4410'})

# 3. Commandes : un historique reçu (pour le « délai constaté »), des commandes en cours, en retard, sans date
O = []  # ref, qté, commandée (j), prévue (j), reçue (j ou None), n° fournisseur, notes
for ref, sup in [('CAB-RJ45-3M', 'Legrand'), ('CAB-C13', 'Schneider'), ('TIE-200', 'Legrand'), ('BRADY-M21', 'Brady'), ('RAIL-2U', 'Rittal'),
                 ('SW-48-C1', 'Cisco'), ('CAB-SFP-1M', 'Cisco'), ('SRV-1U-B2', 'Dell'), ('PDU-V-E1', 'APC'), ('UPS-3K-F1', 'APC'), ('RAM-32G', 'Micron'), ('SSD-960', 'Micron'), ('FW-2U-D1', 'Fortinet'), ('PSU-800', 'HPE'), ('BLANK-1U', 'Rittal')]:
    c, l = LEAD[sup]
    for k in range(random.choice([1, 2, 2, 3])):
        od = -random.randint(40, 330); real = l + random.randint(-2, max(3, l // 3))
        O.append((ref, random.choice([5, 10, 20, 40]) if l < 15 else random.choice([2, 4, 6]), od, od + l, od + real, 'CMD-FOU-%d' % random.randint(1500, 1990), ''))
O += [
    ('CAB-RJ45-1M', 200, -3, 2, None, 'CMD-FOU-2061', 'Rupture : prioritaire pour ROME'),
    ('SSD-960', 12, -10, 9, None, 'CMD-FOU-2052', ''),
    ('VIS-M6', 20, -1, 9, None, '', 'Bon de commande en signature'),
    ('PSU-800', 4, -50, -8, None, 'CMD-FOU-2011', 'Relance faite le ' + j(-3) + ' : nouvelle date annoncée la semaine prochaine'),
    ('ROOF-FAN', 2, -5, None, None, 'CMD-FOU-2058', 'Date de livraison non communiquée'),
    ('SRV-2U-A1', 4, -20, 50, None, 'CMD-FOU-2045', 'Configuration sur mesure (CTO)'),
    ('SFP-10G-SR', 20, -12, 28, None, 'CMD-FOU-2049', ''),
]
J("""(()=>{const L=orders_();window.__o=L.length;return 1})()""")
rows = []
n0 = J("orders_().map(o=>o.id).sort().slice(-1)[0]||'CMD-0000'"); k0 = int(n0.split('-')[1])
for i, (ref, q, od, eta, rec, no, notes) in enumerate(sorted(O, key=lambda x: x[2])):
    rows.append({'id': 'CMD-%04d' % (k0 + 1 + i), 'ref': ref, 'qty': q, 'eta': j(eta) if eta is not None else '', 'orderNo': no, 'status': 'Reçue' if rec is not None else 'Commandée',
                 'ordered': j(od), 'notes': notes, 'by': random.choice(['Administrateur', 'Technicien 1', 'Technicien 2']), 'received': j(rec) if rec is not None else ''})
J("(()=>{const L=orders_().concat(%s);writeOrders_(L);PropertiesService.getScriptProperties().setProperty('cnt_CMD','%d');return L.length})()" % (__import__('json').dumps(rows, ensure_ascii=False), k0 + len(rows)))

# 4. Transferts de baies (le déplacement repris de l'ancienne fiche est remplacé par des parcours complets)
for t in J("D.transfers.map(t=>t.id)"): C('api_deleteTransfer', t)
J("PropertiesService.getScriptProperties().setProperty('cnt_TRF','0')")
J("refresh()"); time.sleep(1)
mid = {m['mark']: m['id'] for m in J("D.mounts.map(m=>({mark:m.mark,id:m.id}))")}
def trf(mark, **p):
    p.setdefault('status', 'Planifié'); p['bay'] = mid[mark]; p['id'] = ''
    for k in ['from', 'to', 'planned', 'client', 'country', 'address', 'packer', 'packPlanned', 'packed', 'carrier', 'tracking', 'notes']: p.setdefault(k, '')
    r = C('api_saveTransfer', p); J("refresh()"); time.sleep(.4); return r
def step(tid, st, **p):
    p.update({'id': tid, 'status': st}); C('api_transferStep', p); J("refresh()"); time.sleep(.3)
PACK, FRET = 'Emballages Sous-Vide Atlantique (fictif)', 'Horizon Fret International (fictif)'
# historique : baies déjà arrivées
t = trf('OSLO-R01', type='Livraison sur site', **{'from': 'Hall intégration'}, to='Salle A12', planned=j(-160), carrier='Manutention interne'); step(t, 'En transit', date=j(-158)); step(t, 'Arrivé', date=j(-158))
t = trf('OSLO-R02', type='Autre bâtiment', **{'from': 'Hall intégration'}, to='Bâtiment C — zone d\'attente', planned=j(-120), carrier='Manutention interne'); step(t, 'En attente'); step(t, 'En transit', date=j(-118)); step(t, 'Arrivé', date=j(-118))
t = trf('OSLO-R02', type='Livraison sur site', **{'from': 'Bâtiment C — zone d\'attente'}, to='Salle B03', planned=j(-95), carrier='Manutention interne'); step(t, 'En transit', date=j(-94)); step(t, 'Arrivé', date=j(-94))
t = trf('ROME-R01', type='Expédition étranger', **{'from': 'Hall intégration'}, client='Client démo Andes Minería', country='Chili', address='Ruta 5 km 1 200, Antofagasta (adresse fictive)',
        packer=PACK, packPlanned=j(-75), planned=j(-72), carrier=FRET, notes='Caisse bois + housse sous vide, déshydratant, indicateurs de choc')
step(t, 'En attente'); step(t, 'Emballage', packer=PACK); step(t, 'En transit', date=j(-72), carrier=FRET, tracking='HFI-CL-448120'); step(t, 'Arrivé', date=j(-41))
# en cours : un de chaque étape
trf('ROME-R02', type='Déplacement interne', **{'from': 'Salle A12'}, to='Hall intégration', planned=j(6), notes='Câblage final et recette dans le hall')
trf('DUBLIN-R01', type='Déplacement interne', **{'from': 'Salle B03'}, to='Hall intégration', planned=j(-4), notes='Libérer la salle B03 pour la recette LIMA')
t = trf('DUBLIN-R04', type='Déplacement interne', **{'from': 'Hall intégration'}, to='Salle A12', planned=j(0), carrier='Manutention interne', notes='Châssis vide vers la salle de montage'); step(t, 'En transit', date=j(0))
r = J("Object.assign({},D.retros.find(r=>r.bay==='%s'))" % mid['OSLO-R03'])
if r: C('api_saveRetro', {'id': r['id'], 'reason': r['reason'], 'status': 'Terminé', 'planned': r['planned'], 'room': r['room'], 'ticket': r['ticket'], 'notes': r['notes']})
C('api_mountStatus', mid['OSLO-R03'], 'Testée')
t = trf('OSLO-R03', type='Autre bâtiment', **{'from': 'Hall intégration'}, to='Bâtiment C — zone d\'attente', planned=j(2), carrier='Manutention interne', notes='Rétrofit terminé ; quai 2, prévoir le transpalette électrique'); step(t, 'En attente')
t = trf('LIMA-R02', type='Expédition étranger', **{'from': 'Salle B03'}, client='Client démo Fjord Data', country='Norvège', address='Havnegata 12, Tromsø (adresse fictive)', packer=PACK,
        packPlanned=j(-1), planned=j(3), carrier=FRET, notes='Emballage sous vide sur place, documents douaniers (facture pro forma, liste de colisage) à joindre')
step(t, 'En attente'); step(t, 'Emballage', packer=PACK)
trf('DUBLIN-R05', type='Expédition étranger', **{'from': 'Hall intégration'}, client='Client démo Sakura Labs', country='Japon', address='2-1 Minato, Tokyo (adresse fictive)', packer=PACK,
    packPlanned=j(55), planned=j(60), carrier=FRET, notes='Fret aérien : vérifier les dimensions de la caisse')
# les dates « parti le » et « modifié le » suivent le parcours (et non le jour de génération)
J("""(()=>{const L=transfers_();L.forEach(t=>{if(t.status==='Arrivé'){t.updated=t.done}});writeTransfers_(L);return 1})()""")
J("refresh()"); time.sleep(1.5)
print(J("(()=>{const h=vHome();const t=document.createElement('div');t.innerHTML=h;return [...t.querySelectorAll('.todo .tr')].map(x=>x.innerText.replace(/\\n/g,' '))})()"))
print('transferts', J("D.transfers.map(t=>t.id+' '+t.bay+' '+t.type+' '+t.status).join(' | ')"))
print('commandes', J("D.orders.length"), 'articles', J("D.items.length"), 'sous seuil', J("D.items.filter(i=>i.min>0&&i.qty<=i.min).length"))
b64 = d.execute_async_script("const done=arguments[0];(async()=>{const b=await __rackoon.dbBytes({by:'demo'});let s='';for(let i=0;i<b.length;i+=30000)s+=String.fromCharCode.apply(null,b.subarray(i,i+30000));return btoa(s)})().then(done)")
open(DB_OUT, 'wb').write(base64.b64decode(b64)); print('db', len(b64) * 3 // 4, [l['message'][:200] for l in d.get_log('browser') if l['level'] == 'SEVERE'])
d.quit()
