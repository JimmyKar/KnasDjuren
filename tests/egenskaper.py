"""Egenskaper som bara finns i ett stadium, celldelning, pulssimning, stadiets del och djurets historia."""
from bygg import URL
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();er=[]
    for w,h in((820,1100),(1180,740)):
        g=b.new_page(viewport={'width':w,'height':h},has_touch=True);g.set_default_timeout(5000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(URL)
        g.evaluate("players=[{id:'1',name:'T',ok:1}];saveP();playAs('1');S.snd=false")
        ut=g.evaluate("""()=>{
          const ny=(st,up,n=0)=>{S.soup={...soupNew(),st,up,n};soupIn();ce.goal=null;ce.sw=999;ce.o=[];ce.f=[];tgt=null;cz=1};
          const stor=(dx,k=1.6)=>{const o={k,r:60,c:FC[0],p:0,a:0,off:0,x:ce.x+dx,y:ce.y};ce.o.push(o);return o};
          const kor=(s,f)=>{for(let i=0;i<s*50;i++){cellStep(.02);if(f&&f())return i/50}return null};
          const tryck=(dx,dy=0)=>{ce.press=true;tgt={held:false,x:ce.x+dx,y:ce.y+dy}};
          const r={};let o,a;
          ny(0,[]);kor(3);a=S.soup.n;ny(0,['gron']);kor(3);r.gron=a===0&&S.soup.n>=3;
          ny(0,[],10);stor(60);kor(2);a=S.soup.n;ny(0,['kapsel'],10);kor(.5);stor(60);kor(2);r.kapsel=a<10&&S.soup.n===10;
          ny(.25,[]);for(let i=0;i<9;i++)eatC(FC[1],0,0,.1);cellStep(.02);r.redo=ce.ready>0;tryck(4);cellStep(.02);r.delning=S.soup.cells===1&&!ce.ready;
          for(let i=0;i<9;i++)eatC(FC[1],0,0,.1);kor(10.5);r.delar_sig_sjalv=S.soup.cells===2;
          ny(.25,['delsn']);for(let i=0;i<5;i++)eatC(FC[1],0,0,.1);cellStep(.02);r.delsn=ce.ready>0;
          ny(.25,['ringd']);S.soup.cells=5;r.ringd=mates().length===3;
          const strack=(up,tid,hand)=>{ny(.5,up);const x=ce.x;for(let i=0;i<tid*50;i++){if(hand&&i%25===0)ce.press=true;tgt={held:false,x:ce.x+4000,y:ce.y};cellStep(.02)}return ce.x-x};
          const lugn=strack([],4),takt=strack([],4,true),glid=strack(['glid'],4);r.puls=lugn>400&&takt>lugn*1.3&&glid>lugn*1.2;r.stracka=[lugn,takt,glid].map(Math.round);
          ny(.5,['nassel'],10);o=stor(50);kor(.2);r.nassel=o.stun>4&&S.soup.n===10;
          ny(.75,['gravh']);ce.f=Array.from({length:6},(_,i)=>({x:500+i*20,y:0,c:FC[0],p:0}));a=S.soup.n;kor(4);r.gravh=S.soup.n>=3;
          const start=(st,up)=>{ny(st,up);const x=ce.x;tryck(3000);kor(.5);return ce.x-x};
          r.ringm=start(.75,['ringm'])>start(.75,[])*1.4;r.hoppb=start(2,['hoppb'])>start(2,[])*1.6;
          const sedd=up=>{ny(1,up);o=stor(view()[1]*.36);kor(.5);return ce.x+view()[1]*.36-o.x>20};r.skugg=sedd([])&&!sedd(['skugg']);
          ny(1,['sidol']);stor(3000);cellW();r.sidol=true;
          ny(1.5,['armb'],10);o=stor(110);kor(2);r.armb=S.soup.n===10;
          ny(1.5,['lung']);kor(1.2);r.lung=ce.air>4;
          ny(2,['tung']);ce.f=[{x:ce.x+cR()*5,y:ce.y,c:FC[0],p:0}];cellStep(.02);r.tung=S.soup.n>=1&&!!ce.tong;
          // varje val innehåller något eget, och alla går att välja
          r.val=ALL.every(st=>{ny(st,[]);S.soup.lv=1;for(let i=0;i<8;i++){choose();const t=$('pk').textContent;if(!UNI[st].some(k=>t.includes(OPT()[k][0]))||$('pkF').textContent.length<20)return false}$('pick').hidden=true;return true});
          return r}""")
        fel={k:v for k,v in ut.items() if v is False};print(w,ut['stracka'],'fel:',fel);assert not fel
        # stadiets del låses upp av tre fynd och följer med i sparning och export
        assert g.evaluate("""()=>{for(const st of ALL){S.soup={...soupNew(),st,finds:2};soupIn();ce.f=[];ce.o=[];ce.goal.x=ce.x;ce.goal.y=ce.y;for(let i=0;i<60&&S.soup.finds<3;i++)cellStep(.02)}
          save();return S.evo.length===11&&Object.keys(evoParts).every(owned)&&validTransfer(decodeGame(localStorage[key('1')]))}""")
        for st,up in((.25,['delsn','ringd','band']),(.5,['nassel','glid','trad']),(1,['sidol','skugg','fena'])):
            g.evaluate("([st,up])=>{S.soup={...soupNew(),st,up,lv:3,pk:3,cells:5,ts:{'#e85d9e':9,'#ffc02e':5}};soupIn();cz=ZO[3];ce.ready=st===.25?.1:0}",[st,up]);g.wait_for_timeout(500);g.screenshot(path=f'/tmp/eg{w}-{st}.png')
        g.evaluate("S.soup.up=['gron'];S.soup.lv=2;S.soup.st=.5;choose()");g.wait_for_timeout(200);g.screenshot(path=f'/tmp/eg{w}-val.png');g.evaluate("$('pick').hidden=true")
        # vägen upp på land med alla ritade egenskaper aktiva får inte stanna spelet
        assert g.evaluate("()=>{S.soup={...soupNew(),st:2,up:['tung','hoppb','sidol'],lv:5,pk:5};soupIn();ce.tong={x:9,y:9,t:9};ce.star={k:'jatte',x:0,y:0};ce.pu={k:'jatte',t:5};next();return !S.soup}")
        a=g.evaluate('time');g.wait_for_timeout(200);assert g.evaluate('time')>a;g.click('#lok')
        # ett enstaka ritfel stannar inte heller spelet
        g.evaluate("window._b=build;build=()=>{build=_b;throw Error('prov')};0");g.wait_for_timeout(150);a=g.evaluate('time');g.wait_for_timeout(150);assert g.evaluate('time')>a;er[:]=[e for e in er if e!='prov']
        # historien
        g.evaluate("S.soup={...soupNew(),st:2,up:['gron','gissel','delsn','nassel','glid','gravh','ringm','sidol','fena','armb','lung','tung','hoppb'],ts:{'#e85d9e':9,'#3f8efc':5}};soupIn();land()");g.click('#lok')
        g.evaluate("for(const k in evoParts)add(k);tab='r';tabs();items()");g.wait_for_timeout(600);g.screenshot(path=f'/tmp/eg{w}-bygg.png')
        g.click('#mine');g.locator('#list button:text-is("Historia")').last.click();t=g.inner_text('#dSaga');assert 'gröna korn' in t and 'Sumpen' in t;g.wait_for_timeout(200);g.screenshot(path=f'/tmp/eg{w}-historia.png');g.click('#sagaX')
        assert g.evaluate("validTransfer(decodeGame(localStorage[key('1')]))")
        g.close()
    assert not er,er
    print('Egenskaper, delar och historia OK')
