from playwright.sync_api import sync_playwright
import json
built=json.load(open('/home/claude/88vr/engine/built.json'))
with sync_playwright() as p:
    b=p.chromium.launch();bad={}
    for g,n,name,path in built:
        pg=b.new_page(viewport={'width':390,'height':844});errs=[]
        pg.on('pageerror',lambda e,errs=errs:errs.append(str(e)[:80]))
        pg.on('response',lambda r,errs=errs:(r.status>=400 and 'youtube' not in r.url and 'favicon' not in r.url) and errs.append(f'{r.status} {r.url[-40:]}'))
        pg.goto(f'http://localhost:8811/{path}/');pg.wait_for_timeout(700)
        try:
            btn=pg.locator('#nocam')
            if btn.count(): btn.click();pg.wait_for_timeout(500)
        except Exception as e: errs.append('click '+str(e)[:60])
        if errs: bad[path]=errs
        if path in('jp/08','jp/16'): pg.wait_for_timeout(1500);pg.screenshot(path=f"/tmp/chk_{path.replace('/','_')}.png")
        pg.close()
    print('pages',len(built),'problems',bad);b.close()
