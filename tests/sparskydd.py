"""Skydda lokala sparningar samt testa Boet och tillväxt utan riktiga spelardata."""
from bygg import URL
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    errors = []
    g = browser.new_page(viewport=dict(width=390, height=844), has_touch=True)
    g.on('pageerror', lambda e: errors.append(str(e)))
    g.route('**/fonts.g*/**', lambda r: r.abort())
    g.goto(URL)
    g.evaluate("""players=[{id:'1',name:'T',ok:1},{id:'2',name:'U'}];saveP();
        localStorage.knasdjur=JSON.stringify(DEF());
        localStorage[bk('1')]=localStorage.knasdjur""")
    original = g.evaluate("localStorage.knasdjur")
    for bad in ('{', '{"list":[{"id":"d1"}]}', '{"list":[]}'):
        g.evaluate("s=>localStorage.knasdjur=s", bad)
        g.reload()
        g.locator('#pg button').first.tap();g.is_visible('#hF') and g.tap('#hF')
        assert g.is_visible('#saveBox')
        assert g.evaluate('localStorage.knasdjur') == bad
        assert g.evaluate("localStorage[bk('1')]") == original
        g.tap('#saveTry')
        assert g.is_visible('#pg')
    g.evaluate("s=>localStorage.knasdjur=s", original)
    g.reload()
    g.locator('#pg button').first.tap();g.is_visible('#hF') and g.tap('#hF')
    assert g.locator('#topB .byt').bounding_box()['width'] >= 44

    # Simulera full lagring och kontrollera att den väntande ändringen sparas.
    g.evaluate("""window.oldSet=Storage.prototype.setItem;
        Storage.prototype.setItem=()=>{throw new DOMException('full','QuotaExceededError')};
        cr.name='Q';save()""")
    assert g.is_visible('#saveBox')
    assert g.evaluate("JSON.parse(localStorage.knasdjur).list[0].name") != 'Q'
    g.screenshot(path='/tmp/sparfel.png')
    g.tap('#saveTry')
    assert g.is_visible('#saveBox')
    g.evaluate("()=>{Storage.prototype.setItem=window.oldSet}")
    g.tap('#saveTry')
    assert not g.is_visible('#saveBox')
    assert g.evaluate("JSON.parse(localStorage.knasdjur).list[0].name") == 'Q'

    # En enda kandidat kan inte fylla två platser, inte heller via ett direkt anrop.
    g.tap('#bob')
    g.locator('#cand button').first.tap()
    assert not g.is_visible('#boG')
    assert g.evaluate("()=>{boEgg();return bo.st==='idle'&&!pairReady()}")
    assert g.evaluate("""()=>{
        go('build');S.snd=false;setCr(rnd());go('bo');
        if(!pairReady())return false;
        boEgg();if(bo.st!=='egg')return false;
        setCr(bo.c);go('play');
        window.feed=()=>{
          w.fr=[{x:pl.x,y:pl.y-20,t:0}];step(.02)
        };
        feed();return cr.ung&&pl.gr>0&&cr.growth===pl.gr
    }""")
    growth=g.evaluate('pl.gr')
    assert g.evaluate("""()=>{
        const baby=cr;go('build');setCr(S.list[0]);go('play');
        if(pl.gr!==0)return false;
        go('build');setCr(baby);playAs('2');playAs('1');go('play');
        return cr.ung===1&&cr.growth===pl.gr
    }""")
    assert g.evaluate('pl.gr') == growth
    g.reload()
    assert g.evaluate("()=>{playAs('1');go('play');return pl.gr}") == growth
    assert g.evaluate("""()=>{
        for(let i=0;i<30&&cr.ung;i++){
          w.fr=[{x:pl.x,y:pl.y-20,t:0}];step(.02)
        }
        const adult=JSON.stringify(cr.sp);playAs('1');go('play');
        return !cr.ung&&pl.gr===1&&JSON.stringify(cr.sp)===adult
    }""")
    g.evaluate("localStorage['knasdjur-sp']='{'")
    g.reload()
    assert g.is_visible('#saveBox')
    assert g.evaluate("localStorage['knasdjur-sp']") == '{'
    assert not errors, errors
    print('Sparskydd, Boet och tillväxt OK')
