# regression guard for the special cards: run after EVERY change
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':390,'height':844})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8811/jp/08/');pg.wait_for_timeout(600);pg.click('#nocam');pg.mouse.click(30,820);pg.wait_for_timeout(2500)
    r=pg.evaluate("""({sky:document.querySelectorAll('#gsky .sk').length, zero:document.querySelectorAll('#zfly img.v').length, drifters:document.querySelectorAll('.drf').length,
      posters:document.querySelectorAll('[data-open=gal]').length, sound:!!window.ZSRC, gluc:typeof window.gluc, chirp:typeof window.chirp, qc:!!document.getElementById('qcb'), btn:(document.getElementById('zsnd')||{}).textContent})""")
    pg.locator('.dos').dispatch_event('click');pg.wait_for_timeout(1500);r['flyby']=pg.evaluate("document.querySelectorAll('.flyby').length")
    pg.screenshot(path='/tmp/guard.png');print(r,errs)
    pg.goto('http://localhost:8811/jp/16/#garden');pg.wait_for_timeout(1200)
    print('mutsuhito eggs',pg.evaluate("document.querySelectorAll('.eggimg').length"),errs);b.close()
