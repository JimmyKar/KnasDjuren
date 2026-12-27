"""Från Safari till hemskärmsappen: alla spelare följer med och inget skrivs över."""
from bygg import URL
from playwright.sync_api import sync_playwright as P
UA='Mozilla/5.0 (iPad; CPU OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'
with P() as p:
    b=p.chromium.launch();er=[]
    def ny(app=False,url=URL,copy=True):
        c=b.new_context(viewport={'width':820,'height':1100},user_agent=UA,has_touch=True)
        if copy:c.grant_permissions(['clipboard-read','clipboard-write'])
        if app:c.add_init_script("Object.defineProperty(navigator,'standalone',{get:()=>true})")
        g=c.new_page();g.set_default_timeout(5000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(url);g.wait_for_timeout(250);return g
    g=ny();assert g.locator('#fs').is_hidden()
    g.evaluate("""()=>{for(const [id,name,n] of [['1','Alfa',30],['9','Åsa',3]]){const list=Array.from({length:n},(_,i)=>({...rnd(seed(i+5)),id:'x'+id+i,name:'Djur'+i}));
      localStorage[key(id)]=JSON.stringify({...DEF(),list,cur:list[1].id,eggs:['0-0'],un:[LOCK[0]],soup:id==='9'?soupNew():null});players.push({id,name,ok:1})}saveP();pShow()}""")
    g.click('#vux');g.click('#appGo');g.wait_for_selector('#mvCopy');url=g.url;assert '#flytt=1' in url;print('adressens längd med 33 djur:',len(url))
    g.screenshot(path='/tmp/flytt1.png');g.click('#mvCopy');g.wait_for_timeout(200);kod=g.evaluate('navigator.clipboard.readText()');assert kod==url
    g.click('#vaultClose');g.wait_for_timeout(100);assert '#' not in g.url
    facit=g.evaluate("players.map(p=>[p.name,localStorage[key(p.id)]])")
    lika="players.map(p=>[p.name,localStorage[key(p.id)]])"
    # ikonen öppnar adressen med djuren
    h=ny(True,url);assert h.evaluate(lika)==facit;assert '#' not in h.url;h.screenshot(path='/tmp/flytt2.png')
    assert h.locator('#appGo').is_hidden()
    # samma ikon igen: inget dubbleras, och nytt spelande skrivs inte över
    h.click('#pg button >> nth=0');h.click('#hF');h.fill('#name','Nytt namn');h.goto('about:blank');h.goto(url);h.wait_for_timeout(300)
    assert h.evaluate('players.length')==2 and 'Nytt namn' in h.evaluate("localStorage[key('1')]")
    # reservvägen: tom app, klistra in
    k=ny(True,copy=False);assert k.locator('#pf .fetchAll').is_visible();k.screenshot(path='/tmp/flytt3.png');k.click('#pf .fetchAll');k.fill('#mvText','skräp');k.click('#mvTake');k.wait_for_timeout(100);assert 'gick inte' in k.inner_text('#mvErr')
    k.fill('#mvText',kod);k.click('#mvTake');k.wait_for_timeout(300);assert k.evaluate(lika)==facit
    # en gång till lägger till nya spelare, de gamla är orörda
    k.click('#vux');k.click('#pv .fetchAll');k.fill('#mvText',kod);k.click('#mvTake');k.wait_for_timeout(300);assert k.evaluate('players.length')==4 and k.evaluate(lika)[:2]==facit
    # trasig adress stör inte starten
    t=ny(True,URL+'#flytt=1abc');assert t.evaluate('players.length')==0 and t.locator('#pn').is_visible()
    assert not er,er
    print('Flytt till hemskärmen OK')
