from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
phase=sys.argv[1]
out=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/tmp/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    for width,height,label in [(1440,900,'desktop'),(390,844,'mobile')]:
        page=browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
        def route(r):
            if r.request.url.startswith('http://127.0.0.1:3500/'): r.continue_()
            elif '/api/' in r.request.url: r.fulfill(status=200,content_type='application/json',body='{}')
            else: r.abort()
        page.route('**/*',route)
        page.goto('http://127.0.0.1:3500/about',wait_until='domcontentloaded',timeout=60000)
        nav=page.locator('main > nav')
        nav.wait_for(timeout=60000)
        page.evaluate('document.fonts.ready')
        page.wait_for_timeout(500)
        page.evaluate('window.scrollTo({top: 700, behavior: "instant"})')
        page.wait_for_timeout(300)
        rect=nav.bounding_box()
        print(phase,label,'scrollY=',page.evaluate('scrollY'),'nav=',rect,'position=',nav.evaluate('(e)=>getComputedStyle(e).position'))
        page.screenshot(path=str(out/f'{phase}-{label}.png'))
        page.close()
    browser.close()
