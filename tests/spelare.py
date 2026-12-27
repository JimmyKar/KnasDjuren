from bygg import URL
from playwright.sync_api import sync_playwright as P
with P() as p:
    b = p.chromium.launch(); er = []
    def ny():
        g = b.new_context(viewport={'width': 1080, 'height': 760}).new_page(); g.set_default_timeout(5000)
        g.on('pageerror', lambda e: er.append(str(e))); g.route('**/fonts.g*/**', lambda r: r.abort()); g.goto(URL); return g
    spara = """v=>{me=null;localStorage.clear();for(const p of v){const c=rnd();c.id='x'+p.id;c.name='Djur'+p.name;
      localStorage[key(p.id)]=JSON.stringify({list:[copy(START),c],cur:c.id,un:[],eggs:['0-0'],pals:[],snd:false})}
      localStorage['knasdjur-sp']=JSON.stringify(v)}"""
    # två spelare har skilda djur
    g = ny(); g.evaluate(spara, [{'id': '1', 'name': 'Alfa', 'ok': 1}, {'id': '9', 'name': 'Beata'}]); g.reload()
    g.click('#pg button >> nth=1'); g.click('#hF'); assert g.input_value('#name') == 'DjurBeata'
    # börja om, och hämta tillbaka
    g.click('#topB .byt'); g.click('#hB'); g.click('#vux'); g.click('#pe'); g.click('#pg button >> nth=1'); g.click('#pz'); g.click('#pz'); g.wait_for_timeout(200)
    assert g.inner_text('#ct') == 'Ursörjan'
    g.click('#cellB .byt'); g.click('#hB'); g.click('#vux'); g.click('#pe'); g.click('#pg button >> nth=1'); g.click('#pb'); g.click('#applyGame'); g.wait_for_timeout(200)
    assert g.input_value('#name') == 'DjurBeata'
    g.reload(); g.click('#pg button >> nth=0'); g.click('#hF'); assert g.input_value('#name') == 'DjurAlfa'
    # sparfil utan bekräftad ägare: frågan flyttar djuren till rätt spelare
    g = ny(); g.evaluate(spara, [{'id': '1', 'name': 'Beata'}]); g.reload(); g.click('#wn'); g.fill('#pn', 'Alfa'); g.click('#po'); g.wait_for_timeout(200)
    assert g.inner_text('#ct') == 'Ursörjan' and g.evaluate("players.find(p=>p.id==='1').name") == 'Alfa'
    g.click('#cellB .byt'); g.click('#hB'); g.click('#vux'); g.click('#fs'); g.wait_for_timeout(300); assert g.evaluate('!!document.fullscreenElement')
    assert not er, er
    print('spelare ok')
