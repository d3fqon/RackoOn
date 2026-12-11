import base64
from playwright.sync_api import sync_playwright
db=base64.b64encode(open('/tmp/p/Rackoon_demo.db','rb').read()).decode()
tabs=['appro','home','stock','equip','mv','rma','bays','prod','suivi','trf','asb','rack','etq','inv','log','set']
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':860});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('dialog',lambda d:d.accept())
    pg.goto('file:///tmp/p/Rackoon.html#noauth=1&nowizard=1&db=shots');pg.wait_for_selector('#nav button',timeout=20000)
    pg.evaluate("""async(b)=>{const bin=atob(b),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);await __rackoon.dbLoad(u);window.setup();await __rackoon.saveNow();await refresh()}""",db)
    pg.wait_for_timeout(1000)
    pg.evaluate("hrange='12m'")   # graphique du tableau de bord sur l'année, comme dans la démo en ligne
    for t in tabs:
        pg.click(f'[data-tab={t}]');pg.wait_for_timeout(700);pg.screenshot(path=f'img/{t}.png')
    # réglages complet (utilisateurs + profils)
    pg.click('[data-tab=set]');pg.wait_for_timeout(600);pg.screenshot(path='img/set_top.png')   # haut des réglages : comptes et profils
    pg.click('[data-tab=set]');pg.wait_for_timeout(600);pg.screenshot(path='img/set_full.png',full_page=True)
    # fiche : baie vue U, bays editor
    pg.click('[data-tab=bays]');pg.wait_for_timeout(500);pg.screenshot(path='img/bays_full.png',full_page=True)
    pg.click('[data-tab=suivi]');pg.wait_for_timeout(500);pg.screenshot(path='img/suivi_full.png',full_page=True)
    pg.click('[data-tab=set]');pg.wait_for_timeout(500)
    pg.locator('.card:has(h2:text-is("Règles d\'obsolescence"))').screenshot(path='img/obs.png')
    pg.click('[data-tab=stock]');pg.wait_for_timeout(400);pg.select_option('#stObs','obs');pg.wait_for_timeout(300);pg.screenshot(path='img/stock_obs.png')
    pg.click('[data-tab=suivi]');pg.wait_for_timeout(400);pg.evaluate("mst='all';render()");pg.wait_for_timeout(400);bid=pg.evaluate("D.keys.find(k=>k.status==='Transférée').bay");pg.click(f'[data-act=key-open][data-id="{bid}"]');pg.wait_for_timeout(500);pg.screenshot(path='img/keys.png');pg.click('#kClose')
    pg.click('[data-tab=equip]');pg.wait_for_timeout(400);pg.select_option('#eqWar','any');pg.wait_for_timeout(300);pg.screenshot(path='img/equip_war.png')
    # approvisionnement : délais par fournisseur, articles en manque ; transferts : formulaire d'expédition
    pg.click('[data-tab=appro]');pg.wait_for_timeout(500)
    pg.locator('.card:has(h3:text-is("🚚 Délais par fournisseur"))').screenshot(path='img/appro_lead.png')
    pg.locator('.card:has(h3:text-is("📅 Articles en manque : quand seront-ils de nouveau disponibles ?"))').screenshot(path='img/appro_manque.png')
    pg.click('[data-tab=trf]');pg.wait_for_timeout(500)
    pg.evaluate("trfForm(D.transfers.find(t=>t.type==='Expédition étranger'&&t.status==='Emballage').id)");pg.wait_for_timeout(500);pg.screenshot(path='img/trf_form.png');pg.evaluate("document.querySelector('dialog[open]').close()")
    pg.click('[data-act=theme]');pg.click('[data-tab=home]');pg.wait_for_timeout(500);pg.screenshot(path='img/dark.png')
    print(errs);b.close()
