import random,base64,json
from playwright.sync_api import sync_playwright
random.seed(7)
def sn(n=10):return ''.join(random.choice('ABCDEFGHJKLMNPQRSTUVWXYZ23456789') for _ in range(n))
ART=[ # ref,nom,mode,cat,fournisseur,nat,qty,proj,u
 ('SRV-2U-A1','Serveur rack 2U calcul','serie','Serveurs','HPE','mat',0,'',2),
 ('SRV-1U-B2','Serveur rack 1U stockage','serie','Serveurs','Dell','mat',0,'',1),
 ('SW-48-C1','Switch 48 ports 10G','serie','Réseau','Cisco','mat',0,'',1),
 ('SW-24-C2','Switch 24 ports 1G','serie','Réseau','Cisco','mat',0,'',1),
 ('FW-2U-D1','Pare-feu 2U','serie','Réseau','Fortinet','mat',0,'',2),
 ('PDU-V-E1','PDU verticale 32 A','serie','Énergie','APC','mat',0,'',0),
 ('UPS-3K-F1','Onduleur 3 kVA','serie','Énergie','APC','mat',0,'',2),
 ('RAIL-2U','Kit de rails 2U','qty','Mécanique','Rittal','mat',40,'',0),
 ('CAB-RJ45-3M','Câble RJ45 cat. 6A 3 m','qty','Câblage','Legrand','mat',180,'',0),
 ('CAB-SFP-1M','Câble DAC SFP+ 1 m','qty','Câblage','Cisco','mat',60,'',0),
 ('CAB-C13','Cordon C13-C14 1,5 m','qty','Câblage','Schneider','mat',90,'',0),
 ('PNL-1U','Panneau de brassage 1U','qty','Câblage','Legrand','mat',14,'',1),
 ('TIE-200','Colliers de serrage 200 mm (sachet)','qty','Consommables','Legrand','conso',35,'',0),
 ('VEL-10','Bande velcro 10 m','qty','Consommables','Legrand','conso',12,'',0),
 ('BRADY-M21','Étiquettes Brady M21-750-499 (rouleau)','qty','Consommables','Brady','conso',18,'',0),
]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('dialog',lambda d:d.accept())
    pg.goto('file:///tmp/p/Rackoon.html#noauth=1&nowizard=1&db=demo_build');pg.wait_for_selector('#nav button',timeout=20000)
    pg.evaluate("()=>{window.C=(f,...a)=>new Promise((ok,ko)=>google.script.run.withSuccessHandler(ok).withFailureHandler(e=>ko(e.message))[f](...a))}")
    def C(f,*a):
        try:return pg.evaluate("([f,a])=>C(f,...a)",[f,list(a)])
        except Exception as e:print('ERR',f,str(e)[:140]);return None
    ch=pg.evaluate("D.chassis.map(c=>c.name)");print('chassis',ch)
    C('api_resetStockAndBays')
    for r,n,m,c,s,nat,q,pj,u in ART:
        C('api_saveItem',{'ref':r,'name':n,'mode':m,'cat':c,'sup':s,'nat':nat,'qty':q,'u':u,'min':5 if m=='qty' else 2,'room':'Magasin','cab':'A'+str(random.randint(1,4)),'loc':'Étagère '+str(random.randint(1,9)),'imp':'IMP-4410' if nat=='conso' else ''})
    C('api_saveItem',{'ref':'REC-SRV','name':'Serveur de récupération (à tester)','mode':'qty','cat':'Récupération','sup':'','nat':'recup','qty':6,'state':'À tester','origin':'Salle B03 — baie démontée','room':'Magasin'})
    PROJ=['OSLO','LIMA','ROME','DUBLIN']
    cnt={'SRV-2U-A1':14,'SRV-1U-B2':10,'SW-48-C1':8,'SW-24-C2':8,'FW-2U-D1':4,'PDU-V-E1':12,'UPS-3K-F1':5}
    tags={}
    for r,k in cnt.items():
        pn='ZQ-'+str(random.randint(1000,9999))+'-'+random.choice('ABCD')
        grp=[]
        for i in range(k):
            pj=PROJ[i%4] if i%3!=2 else ''
            t=C('api_addEquips',{'ref':r,'serials':[sn()],'pn':pn,'proj':pj,'room':'Magasin','fwCur':'v'+str(random.choice([2,3]))+'.'+str(random.randint(0,9)),'fwTgt':'v3.9'})
            if t:grp+=t
        tags[r]=grp
    # recettes + versions
    C('api_saveBay',{'orig':None,'name':'Baie calcul 42U V1','desc':'Baie de calcul, alimentation double','lines':[{'ref':'SRV-2U-A1','qty':6},{'ref':'SW-48-C1','qty':2},{'ref':'PDU-V-E1','qty':2},{'ref':'RAIL-2U','qty':6},{'ref':'CAB-RJ45-3M','qty':24},{'ref':'CAB-C13','qty':14},{'ref':'PNL-1U','qty':2}]})
    n=C('api_newRecipeVersion',{'name':'Baie calcul 42U V1','archive':True})
    C('api_saveBay',{'orig':n,'name':n,'desc':'V2 : ajout du pare-feu, 8 serveurs','lines':[{'ref':'SRV-2U-A1','qty':8},{'ref':'SW-48-C1','qty':2},{'ref':'FW-2U-D1','qty':1},{'ref':'PDU-V-E1','qty':2},{'ref':'RAIL-2U','qty':9},{'ref':'CAB-RJ45-3M','qty':32},{'ref':'CAB-C13','qty':20},{'ref':'PNL-1U','qty':2}]})
    C('api_saveBay',{'orig':None,'name':'Baie stockage 42U V1','desc':'Baie de stockage','lines':[{'ref':'SRV-1U-B2','qty':6},{'ref':'SW-24-C2','qty':2},{'ref':'PDU-V-E1','qty':2},{'ref':'CAB-SFP-1M','qty':12},{'ref':'CAB-C13','qty':12}]})
    C('api_saveBay',{'orig':None,'name':'Baie réseau 24U V1','desc':'Cœur de réseau de site','lines':[{'ref':'SW-48-C1','qty':2},{'ref':'FW-2U-D1','qty':1},{'ref':'PNL-1U','qty':3},{'ref':'UPS-3K-F1','qty':1},{'ref':'CAB-RJ45-3M','qty':20}]})
    # baies suivies
    rooms=['Salle A12','Salle B03','Hall intégration']
    plan=[('OSLO-R01','Baie calcul 42U V1','Installée','OSLO'),('OSLO-R02','Baie calcul 42U V1','Installée','OSLO'),('OSLO-R03','Baie calcul 42U V1','Installée','OSLO'),
          ('LIMA-R01','Baie stockage 42U V1','Installée','LIMA'),('LIMA-R02','Baie stockage 42U V1','Testée','LIMA'),('ROME-R01','Baie réseau 24U V1','Installée','ROME'),
          ('ROME-R02','Baie calcul 42U V2','En montage','ROME'),('DUBLIN-R01','Baie calcul 42U V2','À monter','DUBLIN'),('DUBLIN-R02','Baie stockage 42U V1','À monter','DUBLIN'),('DUBLIN-R03','Baie calcul 42U V2','À monter','DUBLIN')]
    for i,(mk,rc,st,pj) in enumerate(plan):
        C('api_saveMount',{'id':'','mark':mk,'recipe':rc,'status':st,'room':rooms[i%3],'project':pj,'chassis':ch[0] if ch else '','serial':'RK-'+sn(8),'feed':'Feed '+random.choice('AB')+random.choice('12'),'order':'','notes':''})
    pg.evaluate("refresh()");pg.wait_for_timeout(800)
    ms=pg.evaluate("D.mounts.map(m=>[m.id,m.mark])");print('mounts',len(ms))
    # affectations
    for tg in tags['SRV-2U-A1'][:6]:C('api_checkout',{'tag':tg,'who':'OSLO-R01','note':'Montage'})
    for tg in tags['SW-48-C1'][:2]:C('api_checkout',{'tag':tg,'who':'OSLO-R01'})
    for tg in tags['SRV-1U-B2'][:6]:C('api_checkout',{'tag':tg,'who':'LIMA-R01'})
    for tg in tags['SW-24-C2'][:2]:C('api_checkout',{'tag':tg,'who':'LIMA-R01'})
    for tg in tags['PDU-V-E1'][:2]:C('api_checkout',{'tag':tg,'who':'OSLO-R01'})
    for tg in tags['PDU-V-E1'][2:4]:C('api_checkout',{'tag':tg,'who':'LIMA-R01'})
    # RMA
    rm=[]
    for tg,mo in [(tags['SRV-2U-A1'][7],'Alimentation défectueuse'),(tags['SW-48-C1'][3],'Ports 12 à 16 morts'),(tags['PDU-V-E1'][5],'Disjoncteur qui saute'),(tags['SRV-1U-B2'][8],'Disque système en erreur')]:
        rid=C('api_rmaOpen',{'tag':tg,'reason':mo,'supRma':'','contacted':True});rm.append(rid)
    C('api_rmaSend',{'id':rm[0],'date':None,'supRma':'RMA-'+str(random.randint(100000,999999)),'note':'Colis parti'})
    C('api_rmaSend',{'id':rm[1],'date':None,'supRma':'RMA-'+str(random.randint(100000,999999)),'note':''})
    C('api_rmaClose',{'id':rm[1],'resolution':'Remplacé','note':'Remplacé à neuf','date':None})
    # rétrofit vers version
    mid=[m[0] for m in ms if m[1]=='OSLO-R03'][0]
    C('api_retrofitVersion',{'bay':mid,'to':'Baie calcul 42U V2','reason':'Passage à la V2 (pare-feu)','room':'Salle A12'})
    # lot
    C('api_assemble',[{'bay':'Baie stockage 42U V1','n':1}],'Hall intégration')
    # mouvements (entrées/sorties de stock)
    for r,q in [('CAB-RJ45-3M',60),('CAB-SFP-1M',20),('CAB-C13',30),('TIE-200',10),('BRADY-M21',6)]:
        C('api_movement',{'type':'Entrée','ref':r,'qty':q,'dest':'STOCK','comment':'Réception commande','proj':'','imp':'IMP-4410'})
    for r,q,pj in [('CAB-RJ45-3M',24,'OSLO'),('CAB-C13',14,'OSLO'),('CAB-SFP-1M',12,'LIMA'),('TIE-200',4,'ROME'),('BRADY-M21',3,'DUBLIN'),('VEL-10',2,'LIMA')]:
        C('api_movement',{'type':'Sortie','ref':r,'qty':q,'dest':pj+'-R01','comment':'Montage baie','proj':pj,'imp':'IMP-4410'})
    # profils + comptes
    C('api_saveProfile',{'name':'Lecteur projet OSLO','level':'lecture','projects':'OSLO','chassis':'','desc':'Voit uniquement le matériel OSLO'})
    C('api_saveProfile',{'name':'Équipe stockage','level':'ecriture','projects':'LIMA; DUBLIN','chassis':'','desc':'Écrit sur les projets LIMA et DUBLIN'})
    C('api_saveUser',{'email':'oslo','name':'Projet OSLO','role':'lecteur-projet-oslo'})
    C('api_saveUser',{'email':'tech3','name':'Technicien 3','role':'equipe-stockage'})
    # obsolescence, délais, commandes, magasin commun
    C('api_saveItem',{'ref':'CAB-RJ45-5E','name':'Câble RJ45 cat. 5e 3 m','mode':'qty','cat':'Câblage','sup':'Legrand','nat':'mat','qty':40,'min':10,'room':'Magasin','cab':'A2','loc':'Étagère 4'})
    C('api_saveItem',{'ref':'SRV-2U-G9','name':'Serveur rack 2U Gen9 (ancienne génération)','mode':'serie','cat':'Serveurs','sup':'HPE','nat':'mat','room':'Magasin'})
    C('api_addEquips',{'ref':'SRV-2U-G9','serials':[sn(),sn(),sn()],'pn':'ZQ-9012-G','proj':'','room':'Magasin'})
    C('api_seedObsRules')
    for r,d in [('CAB-RJ45-3M',21),('SW-48-C1',45),('SRV-2U-A1',60),('SRV-1U-B2',60),('PDU-V-E1',30)]:C('api_setLead',{'ref':r,'lead':d})
    C('api_saveOrder',{'ref':'CAB-SFP-1M','qty':40,'eta':'2026-12-22','orderNo':'CMD-FOU-2041','notes':'Livraison groupée'})
    C('api_saveOrder',{'ref':'PDU-V-E1','qty':6,'eta':'2027-01-15','orderNo':'CMD-FOU-2057'})
    C('api_toCommon',{'proj':'ROME','allProj':True})
    # garanties, audits, remise de clés
    SIG=open('/tmp/p/sig_demo.txt').read()
    pg.evaluate("window.EQ=D.equips.map(e=>Object.assign({},e))")
    eqs=pg.evaluate("EQ.map(e=>e.tag)")
    for i,t_ in enumerate(eqs[:40]):
        e=pg.evaluate("(t)=>EQ.find(x=>x.tag===t)",t_)
        w=['2025-09-30','2026-12-28','2027-03-15','2028-06-30','2029-01-31'][i%5]
        C('api_saveEquip',{**e,'buy':'2023-0'+str(1+i%9)+'-12','warr':w,'po':'CMD-ACH-'+str(3000+i)})
    C('api_bulkAudit',{'tags':eqs[:12]})
    mt=pg.evaluate("D.mounts.map(m=>m.id)")
    if len(mt)>2:
        C('api_saveKeyHandover',{'bay':mt[0],'who':'Camille Fournier','team':'Intégration','building':'B12','office':'204','qty':2,'sig':SIG})
        C('api_saveKeyHandover',{'bay':mt[1],'who':'Julien Moreau','team':'Essais','building':'B3','office':'110','qty':2,'sig':SIG})
        C('api_saveKeyHandover',{'bay':mt[1],'who':'Nadia Roux','team':'Exploitation','building':'B3','office':'118','qty':1,'sig':SIG,'notes':'Reprise des clés après départ de J. Moreau'})
    # historiser les mouvements sur 12 mois
    pg.evaluate("""()=>{const L=layout_(T_.MVT);const s=L.s;const last=s.getLastRow();if(last<2)return;const n=last-1;const now=Date.now();
      const vals=[];for(let i=0;i<n;i++){const d=new Date(now-(n-i)/n*330*864e5+Math.random()*864e5);vals.push([d]);}
      s.getRange(2,L.map[0],n,1).setValues(vals)}""")
    st=pg.evaluate("({items:D.items.length,eq:D.equips.length,rma:D.rmas.length,mounts:D.mounts.length,lots:D.lots.length,moves:D.moves.length,bays:D.bays.map(b=>b.name)})");print(st)
    pg.evaluate("refresh()");pg.wait_for_timeout(500)
    st=pg.evaluate("({items:D.items.length,eq:D.equips.length,rma:D.rmas.length,mounts:D.mounts.length,lots:D.lots.length,moves:D.moves.length,retros:D.retros.length,users:D.users.map(u=>u.email+':'+u.role)})");print(st)
    b64=pg.evaluate("(async()=>{const b=await __rackoon.dbBytes({by:'demo'});let s='';for(let i=0;i<b.length;i+=30000)s+=String.fromCharCode.apply(null,b.subarray(i,i+30000));return btoa(s)})()")
    open('/tmp/p/Rackoon_demo.db','wb').write(base64.b64decode(b64));print('db',len(b64)*3//4,'errs',errs);b.close()
