from bygg import URL
from playwright.sync_api import sync_playwright as P
import math
with P() as p:
    b=p.chromium.launch();er=[]
    for last in('small','dot'):
      for st in(0,.25,.5,.75,1,1.5,2):
        g=b.new_page(viewport={'width':1080,'height':760});g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort())
        (g.goto(URL),g.evaluate("players=[{id:'1',name:'T',ok:1}];saveP();playAs('1')"))
        # sista tuggan: tvinga fram via sparat läge
        g.evaluate("""st=>{me=null;const v=JSON.parse(localStorage.knasdjur||'null')||{list:[{id:'a',name:'A',a:'#22b8b0',b:'#ffc02e',pat:'dots',sp:[0,1,2,3,4].map(i=>({x:i*40-80,y:0,r:50})),ps:[]}],cur:'a',un:[],eggs:[],pals:[],snd:false};v.soup={st,pk:5,lv:[.25,.5,1.5].includes(st)?4:5,n:({0:45,.25:43,1.5:53,.5:45,.75:53,1:55,2:57})[st],ts:{'#22b8b0':9},up:['gissel','mun']};localStorage.knasdjur=JSON.stringify(v)}""",st)
        (g.reload(),g.evaluate("playAs('1')"))
        if last=='small': g.evaluate("ce.f=[];ce.o.forEach(o=>{if(o.k<1){o.x=ce.x+5;o.y=ce.y}})")
        g.mouse.move(800,300);g.mouse.down()
        for i in range(1500):
            if g.is_visible('#dBr'): g.mouse.up();g.click('#dBr .fisk')
            if g.is_visible('#land'):break
            g.mouse.move(540+math.cos(i*.09)*380,380+math.sin(i*.09)*230);g.wait_for_timeout(100)
        print(i,g.evaluate('[S.soup,ce.x,ce.y,ce.f.length,ce.f.slice(0,3),ce.o.length]') if not g.is_visible('#land') else 'ok');g.mouse.up();t=g.inner_text('#lh');g.click('#lok');g.wait_for_timeout(700)
        a=g.evaluate('time');g.wait_for_timeout(300);print(last,st,t,'spelet lever:',g.evaluate('time')>a,g.evaluate('mode'));
        if last=='dot' and st==2:
            g.click('#play');g.wait_for_timeout(500);print('värld',g.is_visible('#hud'));g.click('#back');g.click('#mine');g.click('#nyt');print(g.inner_text('#ct'));g.wait_for_timeout(1500);g.screenshot(path='/tmp/z.png')
        g.close()
    # gammalt sparat djur ska finnas kvar
    print('fel:',er)
    assert not er, er
