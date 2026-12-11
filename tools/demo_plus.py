# Complète demo/Rackoon_demo.db (créée par demo.py) : au moins un cas pour chaque alerte du tableau de bord, tous les statuts, de l activité sur 12 mois.
# Usage : python3 tools/demo_plus.py <Rackoon.html> <demo.db entrée> <demo.db sortie>   (Selenium + Chromium)
import sys, time, base64, random
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
HTML, DB_IN, DB_OUT = sys.argv[1:4]
def start():
    o = webdriver.ChromeOptions(); o.binary_location = "/usr/bin/chromium"
    for a in ("--headless=new", "--no-sandbox", "--window-size=1366,900"): o.add_argument(a)
    o.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    d = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=o); d.set_script_timeout(120); return d
def ouvrir(db=None, nom='enrich'):
    d=start(); d.set_script_timeout(120)
    d.get(f'file://{HTML}#noauth=1&nowizard=1&db={nom}')
    for _ in range(60):
        if d.execute_script("return !!document.querySelector('#nav button')"): break
        time.sleep(.5)
    b=base64.b64encode(open(db or DB_IN,'rb').read()).decode()
    d.execute_async_script("""const done=arguments[1];(async(b)=>{const bin=atob(b),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);await __rackoon.dbLoad(u);window.setup();await __rackoon.saveNow();await refresh();window.C=(f,...a)=>new Promise((ok,ko)=>google.script.run.withSuccessHandler(ok).withFailureHandler(e=>ko(e.message))[f](...a))})(arguments[0]).then(()=>done(1),e=>done('ERR '+e))""",b)
    return d
def C(d,f,*a):
    r=d.execute_async_script("const done=arguments[2];C(arguments[0],...arguments[1]).then(r=>done({ok:r===undefined?null:r}),e=>done({err:String(e)}))",f,list(a))
    if 'err' in r: print('ERR',f,r['err'][:200]); return None
    return r['ok']
def J(d,js): return d.execute_script("return "+js)
random.seed(11)
d = ouvrir()
eq = lambda: J(d, "equips_().map(e=>Object.assign({},e))")
dispo = lambda ref: [e['tag'] for e in eq() if e['ref'] == ref and e['status'] in ('En stock', 'Spare')]
# 1. Retours en retard (prêts dont la date de retour est passée)
for ref, who, due in [('SRV-2U-A1', 'Labo essais', '2026-11-20'), ('SW-24-C2', 'Technicien 2', '2026-12-01'), ('UPS-3K-F1', 'Salle B03', '2026-11-28')]:
    C(d, 'api_checkout', {'tag': dispo(ref)[0], 'who': who, 'due': due, 'note': 'Prêt pour essais'})
for ref, who, due in [('FW-2U-D1', 'ROME-R02', '2027-02-15'), ('SRV-1U-B2', 'Technicien 1', '2027-01-10')]:
    C(d, 'api_checkout', {'tag': dispo(ref)[0], 'who': who, 'due': due})
# 2. Tous les statuts représentés
for ref, st, note in [('SRV-2U-A1', 'En maintenance', 'Remplacement de la carte mère'), ('SW-48-C1', 'Hors service', 'Châssis tordu au transport'),
                      ('PDU-V-E1', 'Introuvable', 'Non retrouvé lors du dernier inventaire'), ('SRV-1U-B2', 'Spare', 'Pièce de secours site'), ('SW-24-C2', 'Spare', '')]:
    e = [x for x in eq() if x['tag'] == dispo(ref)[0]][0]; e.update({'status': st, 'notes': note}); C(d, 'api_saveEquip', e)
# 3. Une RMA de plus, ouverte
C(d, 'api_rmaOpen', {'tag': dispo('UPS-3K-F1')[0], 'reason': 'Batteries gonflées', 'supRma': '', 'contacted': False})
# 4. Articles sous le seuil (sorties de stock)
for ref, q, pj in [('VEL-10', 9, 'LIMA'), ('PNL-1U', 11, 'OSLO'), ('RAIL-2U', 37, 'ROME'), ('TIE-200', 38, 'DUBLIN'), ('BRADY-M21', 19, 'OSLO')]:
    C(d, 'api_movement', {'type': 'Sortie', 'ref': ref, 'qty': q, 'dest': pj + '-R01', 'comment': 'Montage baie', 'proj': pj, 'imp': 'IMP-4410'})
# 5. Activité étalée sur 12 mois (entrées et sorties de câbles et consommables)
n0 = J(d, "D.moves.length")
for k in range(70):
    ref = random.choice(['CAB-RJ45-3M', 'CAB-SFP-1M', 'CAB-C13', 'CAB-RJ45-5E'])
    if k % 3 == 0: C(d, 'api_movement', {'type': 'Entrée', 'ref': ref, 'qty': random.choice([20, 30, 40, 60]), 'dest': 'STOCK', 'comment': 'Réception commande', 'proj': '', 'imp': 'IMP-4410'})
    else:
        pj = random.choice(['OSLO', 'LIMA', 'ROME', 'DUBLIN'])
        C(d, 'api_movement', {'type': 'Sortie', 'ref': ref, 'qty': random.choice([4, 6, 8, 12]), 'dest': pj + '-R0' + str(random.randint(1, 3)), 'comment': 'Montage baie', 'proj': pj, 'imp': 'IMP-4410'})
# 6. Commande en retard et commande reçue
C(d, 'api_saveOrder', {'ref': 'RAIL-2U', 'qty': 30, 'eta': '2026-12-01', 'orderNo': 'CMD-FOU-2033', 'notes': 'Relancer le fournisseur'})
oid = C(d, 'api_saveOrder', {'ref': 'BRADY-M21', 'qty': 10, 'eta': '2026-11-15', 'orderNo': 'CMD-FOU-2019'})
if oid: C(d, 'api_receiveOrder', oid if isinstance(oid, str) else oid.get('id'))
# 7. Baies : problème ouvert, matériel manquant, déplacement prévu, rétrofits, lots
M = J(d, "D.mounts.map(m=>Object.assign({},m))"); bym = {m['mark']: m for m in M}
def mount(mark, **kw): m = dict(bym[mark]); m.update(kw); C(d, 'api_saveMount', m)
mount('LIMA-R02', problem='Ventilateur bruyant en U12', probState='Ouvert')
mount('ROME-R02', missing='2 câbles DAC SFP+ 1 m', order='Commandé', orderNo='CMD-FOU-2041', eta='2026-12-22')
mount('DUBLIN-R01', missing='1 PDU verticale', order='À commander')
# (les déplacements de baies sont créés par demo_logistique.py, onglet Transferts)
mount('ROME-R01', problem='Alarme température porte arrière', probState='En cours')
mid = {m['mark']: m['id'] for m in M}
C(d, 'api_saveRetro', {'bay': mid['LIMA-R01'], 'status': 'Planifié', 'reason': 'Remplacement des switchs 1G par du 10G', 'planned': '2027-01-12', 'ticket': 'CHG-1187', 'room': 'Salle B03'})
C(d, 'api_saveLot', {'bay': 'Baie calcul 42U V2', 'qty': 2, 'room': 'Hall intégration', 'notes': 'Deux baies de calcul de plus pour DUBLIN'})
L = J(d, "D.lots.map(l=>Object.assign({},l))")
if L: l = dict(L[0]); l.update({'status': 'En préparation', 'pallet': 'PAL-07'}); C(d, 'api_saveLot', l)
for m, mk, pj in zip([m for m in J(d, "mounts_().map(m=>Object.assign({},m))") if not m['mark']], ['LIMA-R03', 'DUBLIN-R04', 'DUBLIN-R05'], ['LIMA', 'DUBLIN', 'DUBLIN']):
    m.update({'mark': mk, 'project': pj, 'room': 'Hall intégration'}); C(d, 'api_saveMount', m)
# 8. Étiquettes à imprimer
C(d, 'api_genLabels', {'kind': 'Baie complète', 'obj': mid['DUBLIN-R02']}) or C(d, 'api_genLabels', {'kind': 'Baie', 'obj': mid['DUBLIN-R02']})
for t in dispo('SRV-2U-A1')[:2]: C(d, 'api_genLabels', {'kind': 'Équipement', 'obj': t})
# 9. Obsolescence : l'ancienne génération de serveurs
C(d, 'api_saveObsRule', {'name': 'Serveurs Gen9', 'field': 'Désignation', 'op': 'contient', 'value': 'Gen9', 'level': 'Obsolète', 'why': 'Fin de support constructeur : ne plus monter dans une nouvelle baie.'})
# 10. Audits : intervalle de 12 mois, une partie du parc audité il y a plus d'un an
C(d, 'api_setAuditInterval', 12)
J(d, """(()=>{const l=equips_();l.forEach((e,i)=>{if(i%4===0){e.audLast='2025-10-0'+(1+i%8);e.audNext='2026-10-0'+(1+i%8)}else if(i%4===1){e.audLast='2026-06-15';e.audNext='2027-06-15'}});writeEquips_(l);return 1})()""")
# 11. Inventaire en cours, quelques comptages
C(d, 'api_invStart')
# dates des nouveaux mouvements étalées sur un an
J(d, """(()=>{const L=layout_(T_.MVT);const s=L.s;const last=s.getLastRow();const n0=%d,n=last-1-n0;if(n<1)return 0;const now=Date.now();const v=[];for(let i=0;i<n;i++)v.push([new Date(now-(n-i)/n*360*864e5+Math.random()*864e5)]);s.getRange(2+n0,L.map[0],n,1).setValues(v);return n})()""" % n0)
J(d, "refresh()"); time.sleep(1.5)
print(J(d, "(()=>{const h=vHome();const t=document.createElement('div');t.innerHTML=h;return [...t.querySelectorAll('.todo .tr')].map(x=>x.innerText.replace(/\\n/g,' '))})()"))
b64 = d.execute_async_script("const done=arguments[0];(async()=>{const b=await __rackoon.dbBytes({by:'demo'});let s='';for(let i=0;i<b.length;i+=30000)s+=String.fromCharCode.apply(null,b.subarray(i,i+30000));return btoa(s)})().then(done)")
open(DB_OUT, 'wb').write(base64.b64decode(b64)); print('db', len(b64) * 3 // 4, [l['message'][:150] for l in d.get_log('browser') if l['level'] == 'SEVERE'])
d.quit()
