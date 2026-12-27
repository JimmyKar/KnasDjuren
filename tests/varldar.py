from bygg import URL
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();er=[]
    def page(w,h):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort())
        (g.goto(URL),g.evaluate("players=[{id:'1',name:'T',ok:1}];saveP();playAs('1')"));[(g.click('#skip'),g.click('#skip'),g.click('#dBr .fisk') if g.is_visible('#dBr') else None,g.click('#lok')) for _ in range(g.evaluate("SQ.length"))];g.wait_for_timeout(300);return g
    g=page(1080,760)
    # äggtest: utan och med rätt del, simulerat med spelets egen fysik
    res=g.evaluate("""()=>{const out=[];const base=()=>{const q=copy(START);q.ps=[part('paw',1,0,.6),part('paw',3,0,.6),part('small',4,0,-.3)];return q};
     const give={fly:['wing'],horn:['horn'],light:['ant'],swim:['fin'],hopp:['spring','spring'],charm:['hjart','bow'],dig:['grav'],eld:['drake'],varm:['fur']};
     mode='play';S.un=[];for(let i=0;i<5;i++)for(let j=0;j<3;j++)for(const w1 of[0,1]){const n=WS[i].need[j];cr=base();if(w1&&n)for(const t of give[n]){cr.ps.push(part(t,...HOME[D[t].k]))}pl=null;S.eggs=[];enter(i);const e=w.eg[j];pl.x=e.x-300;pl.y=WS[i].sea?e.y-60:gh(pl.x);let ok=false;for(let k=0;k<700;k++){tgt={held:false,x:e.x,y:e.y};step(1/50);if(w1&&n==='eld'&&k===200)power('eld');if(S.eggs.length){ok=true;break}}$('newP').hidden=true;out.push([WS[i].n,n,w1?'med':'utan',ok])}return out}""")
    bad=[r for r in res if r[3]!=(r[2]=='med' or r[1] is None)];print(len(res),'avvikelser:',bad);assert not bad
    res=g.evaluate("""()=>{cr=copy(START);cr.ps.push(part('drake',4,.3,.4),part('skunk',0,-.9,-.3),part('tut',4,.3,.4),part('bolt',4,-.2,-.9),part('bubb',4,.3,.4));pl=null;S.eggs=[];enter(0);pl.x=700;const o={};for(const k of['eld','prutt','sang','blixt','bubbla']){const x=pl.x,gr=pl.gr;power(k);let up=0;for(let i=0;i<120;i++){step(1/50);up=Math.max(up,gh(pl.x)-pl.y)}o[k]=[Math.round(pl.x-x),Math.round(up),+(pl.gr-gr).toFixed(2),w.np[0].x|0]}return o}""");print(res);g.close()
    g=page(1080,760);n=[0]
    def shot(g,k):g.screenshot(path=f'/tmp/g{k}.png')
    g.evaluate("setCr({id:'z',name:'Draki',a:'#e8353f',b:'#ffd9a8',pat:'scale',sp:copy(BODY[2][1]),ps:[part('drak',2,-.2,-.9),part('rain',0,-.9,-.3),part('spid',1,0,.6),part('wheel',2,.5,.6),part('hjart',4,.1,-.2,1.2),part('drake',4,.5,.4),part('hat',4,0,-.95),part('sail',1,.2,-.95),part('crys',2,.4,-.9,.6),part('scarf',4,-.3,.8,.8),{...part('mantel',2,0,-.7,.7),c:'#3f8efc'}]});items()");
    g.click('#tabs [data-k=b]');g.wait_for_timeout(700);shot(g,1)
    g.click('#tabs [data-k=v]');g.click('#items button >> nth=5');g.click('#tabs [data-k=f]');g.click('#items .c >> nth=2');g.wait_for_timeout(700);shot(g,2)
    g.click('#play');g.click('#vw');g.wait_for_timeout(200);shot(g,3);g.click('.w >> nth=3');g.evaluate("pl.x=1350");g.wait_for_timeout(2500);shot(g,4)
    g.evaluate("pl.x=2700;pl.msg=0");g.wait_for_timeout(2500);shot(g,5)
    g.click('#vw');g.click('.w >> nth=4');g.evaluate("pl.x=1330");g.wait_for_timeout(2000);shot(g,6);g.evaluate("pl.x=2750;pl.msg=0");g.wait_for_timeout(1800);g.click('#pw button');g.wait_for_timeout(250);shot(g,7);g.evaluate("$('newP').hidden=true;pl.x=4600;pl.msg=0");g.wait_for_timeout(2200);shot(g,8);g.close()
    g=page(390,760);g.click('#tabs [data-k=r]');g.click('#items button >> nth=3');g.wait_for_timeout(700);shot(g,9);g.click('#play');g.click('#vw');g.wait_for_timeout(200);shot(g,10);g.click('#wx');g.wait_for_timeout(300);shot(g,11);g.close()
    g=page(820,1100);g.wait_for_timeout(500);shot(g,12);g.close()
    print('fel',er)
    assert not er, er
