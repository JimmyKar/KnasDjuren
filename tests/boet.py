from bygg import URL
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();er=[]
    for w,h,n in((1080,760,'h'),(390,760,'k')):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort());g.set_default_timeout(5000)
        (g.goto(URL),g.evaluate("players=[{id:'1',name:'T',ok:1}];saveP();playAs('1')"));[(g.click('#skip'),g.click('#skip'),g.click('#dBr .fisk') if g.is_visible('#dBr') else None,g.click('#lok')) for _ in range(g.evaluate("SQ.length"))]
        g.evaluate("setCr({id:'z',name:'Draki',a:'#e8353f',b:'#ffd9a8',pat:'scale',sp:copy(BODY[2][1]),ps:[part('drak',2,-.2,-.9),part('club',0,-.9,-.3),part('spid',1,0,.6),part('wheel',3,-.2,.6),part('hjart',4,.1,-.2,1.2),part('drake',4,.5,.4),part('hat',4,0,-.95)]});S.pals=['0-0','3-1','1-2'];")
        k=[0]
        def shot():
            k[0]+=1;g.screenshot(path=f'/tmp/{n}{k[0]}.png')
        g.click('#bob');g.wait_for_timeout(600);shot();print('vänner stämmer:',g.evaluate("(()=>{const a=npcs(3)[1];const m=mode;enter(3);const s=JSON.stringify([a.name,a.ps])===JSON.stringify([w.np[1].k.name,w.np[1].k.ps]);mode=m;return s})()"))
        g.click('#boG');g.wait_for_timeout(700);g.click('#boG');g.mouse.click(w/2,h*.8);g.wait_for_timeout(500);shot()
        for i in range(3):g.click('#boG');g.wait_for_timeout(60)
        g.wait_for_timeout(1300);shot();print(g.inner_text('#boI'))
        g.click('#boG');g.wait_for_timeout(900);shot();g.click('#play');g.mouse.move(w-30,h*.6);g.mouse.down();g.wait_for_timeout(2600);shot();g.mouse.up()
        print('unge',g.evaluate('[cr.ung,fa.map(k=>k.name)]'));g.evaluate("pl.gr=.98;w.fr[5].t=0;pl.x=w.fr[5].x;w.fr[5].y=pl.y-30");g.wait_for_timeout(600);print('vuxen',g.evaluate("[cr.ung,pl.gr,$('toast').textContent]"))
        print('ny del-ruta:',g.is_visible('#newP'));g.click('#nok') if g.is_visible('#newP') else None;g.click('#back');g.wait_for_timeout(700);shot();g.click('#mine');g.wait_for_timeout(200);shot()
        (g.reload(),g.evaluate("playAs('1')"));g.wait_for_timeout(300);print('kvar',g.input_value('#name'),g.evaluate('S.list.length'));g.close()
        # många ungar ska rymma båda arven och kunna ritas
    g=b.new_page();(g.goto(URL),g.evaluate("players=[{id:'1',name:'T',ok:1}];saveP();playAs('1')"))
    print(g.evaluate("""()=>{let bad=0,nan=0,inv=0;const c=document.createElement('canvas').getContext('2d');for(let i=0;i<600;i++){const A=rnd(),B=rnd(),q=child(A,B);if(!q.got[0].length||!q.got[1].length)bad++;const o=JSON.stringify(q.c.sp);grow(q.c,0);drawC(c,q.c,{t:1});if(JSON.stringify(stats(q.c)).includes('null'))nan++;grow(q.c,1);if(Math.abs(q.c.sp[2].r-JSON.parse(o)[2].r)>.001)inv++}return{bad,nan,inv}}"""))
    print('fel',er)
    assert not er, er
