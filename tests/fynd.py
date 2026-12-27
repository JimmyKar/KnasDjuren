"""Testa uppdragen, sparad vän och nya val i båda skärmstorlekarna."""
from bygg import URL
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    errors = []
    for w, h in [(1024, 768), (390, 844)]:
        g = browser.new_page(viewport=dict(width=w, height=h), has_touch=True)
        g.on('pageerror', lambda e: errors.append(str(e)))
        g.route('**/fonts.g*/**', lambda r: r.abort())
        g.goto(URL)
        g.evaluate("players=[{id:'1',name:'T',ok:1}];saveP();playAs('1');S.snd=false")
        for st in g.evaluate("SQ"):
            g.evaluate("""st=>{S.soup={...soupNew(),st};soupIn();save()}""", st)
            g.wait_for_timeout(160)
            if st in (.25, 1.5):
                g.screenshot(path=f'/tmp/fynd-{w}-{st}.png')
            g.tap('#trail')
            assert g.is_visible('#guide')
            g.tap('#resume')
            assert g.evaluate("""()=>{
                ce.f=[];ce.o=[];
                for(let i=0;i<3;i++){
                    Object.assign(ce.goal,{x:ce.x,y:ce.y});
                    for(let j=0;j<50&&!(S.soup.finds>i);j++)cellStep(.02);
                    if(S.soup.finds!==i+1)return false
                }
                return !ce.goal&&mates().length===1
            }""")
            g.evaluate("playAs('1')")
            assert g.evaluate("S.soup.finds===3&&!ce.goal&&mates().length===1")
            if st in (.25, 1.5):
                for i in range(4):
                    g.evaluate("eatC(FC[0],0,0,need())")
                    assert g.locator('#pk button').count() == 3
                    g.locator('#pk button').first.tap()
                assert g.evaluate('new Set(S.soup.up).size') == 4
            g.evaluate('next()')
            if g.is_visible('#dBr'): g.tap('#dBr .fisk')
            assert g.evaluate('!S.soup||!S.soup.finds')
            g.tap('#lok')
        g.close()
    assert not errors, errors
    print('Fynd och val OK')
