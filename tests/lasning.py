"""Uppläsning med en låtsasröst: rätt text, per spelare, och tystnar när den ska."""
from bygg import URL
from playwright.sync_api import sync_playwright as P
ROST="""window.sagt=[];const S0={getVoices:()=>[{lang:'sv-SE',name:'Test'}],cancel(){window.q=[]},speak(u){sagt.push(u.text);setTimeout(()=>{u.onstart&&u.onstart();setTimeout(()=>u.onend&&u.onend({}),30)},5)}};
Object.defineProperty(window,'speechSynthesis',{value:S0});window.SpeechSynthesisUtterance=function(t){this.text=t};"""
with P() as p:
    b=p.chromium.launch();er=[]
    for w,h in((1180,740),(820,1100),(390,760)):
        c=b.new_context(viewport={'width':w,'height':h});c.add_init_script(ROST);g=c.new_page();g.set_default_timeout(5000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(URL)
        sagt=lambda:g.evaluate("sagt.splice(0).join(' | ')")
        g.fill('#pn','Alfa');g.click('#po');g.wait_for_timeout(300);assert sagt()=='','av från början'
        g.click('#talk');t=sagt();assert 'Ursörjan' in t and '0 av 3' in t,t;g.screenshot(path=f'/tmp/las{w}a.png')
        g.click('#talkA');assert 'läser jag allt' in sagt()
        g.evaluate("S.soup.lv=1;choose()");g.wait_for_timeout(300);t=sagt();assert 'Välj en del' in t and t.count('|')==4,t
        g.evaluate("speakAll(whatNow())");g.wait_for_timeout(15);assert g.locator('.reading').count()>=1;g.screenshot(path=f'/tmp/las{w}b.png')
        g.click('#pk button >> nth=0');g.wait_for_timeout(100);sagt()
        g.evaluate("S.soup.st=2;next()");g.wait_for_timeout(300);t=sagt();assert 'Upp på land' in t,t
        g.click('#lok');g.wait_for_timeout(300);sagt();g.click('#items button >> nth=0');t=sagt();assert t=='Rund: Syn plus 2',t
        g.wait_for_function("!$('talk').classList.contains('on')");g.click('#talk');assert 'Det här är' in sagt();g.wait_for_timeout(700);g.screenshot(path=f'/tmp/las{w}c.png')
        g.click('#labOpen');g.wait_for_timeout(500);assert 'Knopp' in sagt();g.click('#leaveQ')
        g.click('#topB .byt');g.wait_for_timeout(300);t=sagt();assert 'Fortsätt' in t and 'Nytt djur' in t and 'Mina djur' in t,t;g.click('#hB');g.click('#pg button >> nth=1');g.fill('#pn','Beata');g.click('#po');g.wait_for_timeout(300);sagt();g.evaluate("say('Hej')");assert sagt()=='','ny spelare ska ha uppläsning av'
        g.reload();g.click('#pg button >> nth=0');g.click('#hF');g.wait_for_timeout(200);assert g.evaluate('S.read') is True
    assert not er,er
    print('Uppläsning OK')
