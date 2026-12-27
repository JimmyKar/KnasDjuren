"""Livets träd: förgreningen, bläckfiskarnas och leddjurens stadier och vägen till ett färdigt djur."""
from bygg import URL
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();er=[]
    for w,h in((820,1100),(1180,740),(390,760)):
        g=b.new_page(viewport={'width':w,'height':h},has_touch=True);g.set_default_timeout(5000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(URL)
        g.evaluate("players=[{id:'1',name:'T',ok:1}];saveP();playAs('1');S.snd=false")
        ok="validTransfer(decodeGame(localStorage[key('1')]))"
        for gren,st1,st2 in(('black',10,11),('led',20,21),('fisk',1,1.5)):
            g.evaluate("S.soup={...soupNew(),st:.75,lv:5,pk:5,up:['gron','oga','ringm'],ts:{'#e85d9e':9,'#ffc02e':5}};go('cell');next()")
            assert g.locator('#brL button').count()==3
            # omladdning mitt i valet kommer tillbaka till valet
            g.evaluate("playAs('1')");assert g.is_visible('#dBr') and g.evaluate(ok)
            if gren=='black':g.wait_for_timeout(200);g.screenshot(path=f'/tmp/gr{w}-val.png')
            g.click(f'#dBr .{gren}');assert g.evaluate('S.soup.st')==st1;g.wait_for_timeout(150)
            if gren!='fisk':g.screenshot(path=f'/tmp/gr{w}-{st1}k.png')
            g.click('#lok');assert g.evaluate(ok)
            if gren=='fisk':break
            for st in(st1,st2):
                assert g.evaluate('S.soup.st')==st
                n=0
                while not g.is_visible('#land'):
                    g.evaluate("ce.o=[];eatC(FC[5],ce.x,ce.y,need())")
                    if g.is_visible('#pick'):
                        assert g.locator('#pk button').count()==3 and len(g.inner_text('#pkF'))>20;n+=1
                        g.locator('#pk button').first.click()
                assert n==4;g.evaluate(ok)
                if st==st1:g.click('#lok')
            t=g.inner_text('#lp');assert ('Bläckfiskar' if gren=='black' else 'Insekter') in t,t
            g.wait_for_timeout(150);g.screenshot(path=f'/tmp/gr{w}-{gren}.png');g.click('#lok');assert g.evaluate(f"cr.gren==='{gren}'&&!S.soup&&{ok}")
            g.wait_for_timeout(500);g.screenshot(path=f'/tmp/gr{w}-{gren}b.png')
            g.click('#mine');assert g.is_visible('#tree');g.locator('#list button:text-is("Historia")').last.click();t=g.inner_text('#dSaga');assert g.evaluate(f'INF[{st2}][0]') in t and 'Urhavet' not in t;g.click('#sagaX')
            g.click('#tree');assert g.is_visible('#dBr') and '✓' in g.inner_text(f'#dBr .{gren}');g.evaluate("$('dBr').hidden=true;S.soup=null;go('build')")
        # det unika i varje sidostadium
        ut=g.evaluate("""()=>{
          const ny=(st,up,n=0)=>{S.soup={...soupNew(),st,up,n};soupIn();ce.goal=null;ce.sw=999;ce.o=[];ce.f=[];tgt=null;cz=1};
          const stor=(dx,k=1.6)=>{const o={k,r:60,c:FC[0],p:0,a:0,off:0,x:ce.x+dx,y:ce.y};ce.o.push(o);return o};
          const kor=s=>{for(let i=0;i<s*50;i++)cellStep(.02)},tryck=dx=>{ce.press=true;tgt={held:false,x:ce.x+dx,y:ce.y}};
          const r={};let o,x;
          const knuff=(st,up)=>{ny(st,up,10);stor(45);kor(.3);return S.soup.n};
          for(const [st,k] of [[10,'skalg'],[20,'rulla']])r[k]=knuff(st,[])<10&&knuff(st,[k])===10;
          ny(10,['jetk']);o=stor(130);tryck(-900);kor(.1);r.jetk=o.off>1;
          ny(11,['blackm'],10);o=stor(130);kor(.2);r.blackm=o.off>2&&S.soup.n===10;
          ny(11,['kamo'],10);kor(.6);x=stor(200);const x0=x.x;kor(1);r.kamo=ce.hid&&Math.abs(x.x-x0)<90;
          ny(11,['atta']);ce.f=[1,2,3,4].map(i=>({x:ce.x+cR()*(1.5+i*.5),y:ce.y+i*9,c:FC[0],p:0}));cellStep(.02);r.atta=S.soup.n>=3;
          ny(20,['omsa']);for(let i=0;i<18;i++)eatC(FC[1],0,0,.1);cellStep(.02);r.omsa=S.soup.n>8;
          const v=view()[0];ny(20,['fasett']);r.fasett=view()[0]>v*1.2;stor(3000);cellW();
          ny(21,['ving'],10);x=ce.x;stor(200);tryck(3000);kor(.7);r.ving=S.soup.n===10&&ce.x-x>300;
          ny(21,['stack']);const m=mates().length;ce.ate=40;r.stack=m===1&&mates().length===4;
          return r}""")
        fel={k for k,v in ut.items() if not v};assert not fel,fel
        for st,up in((10,['skalg','jetk','rander','taggs']),(11,['atta','sugk','sifon']),(20,['fasett','taggt','kanselt']),(21,['ving','kakar','stack','kans'])):
            g.evaluate("([st,up])=>{S.soup={...soupNew(),st,up,lv:2,pk:2,ts:{'#e85d9e':9,'#ffc02e':5}};go('cell');cz=ZO[2]}",[st,up]);g.wait_for_timeout(500);g.screenshot(path=f'/tmp/gr{w}-s{st}.png')
        g.close();print(w,'ok')
    # pågående resor från tiden före grenarna fortsätter där de var
    g=b.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto(URL)
    for st in(0,.25,.5,.75,1,1.5,2):
        assert g.evaluate("st=>{me=null;localStorage.clear();const d=copy(START);d.saga=['gissel','fena'];localStorage[key('1')]=JSON.stringify({list:[d],cur:'d1',un:[],eggs:[],pals:[],snd:false,evo:[],soup:{st,pk:2,lv:2,n:5,ts:{},up:['gissel'],finds:1}});players=[{id:'1',name:'T',ok:1}];saveP();playAs('1');cellStep(.02);cellW();return S.soup.st===st&&S.soup.n>=5&&hasSaga(cr)&&(saga(cr),true)}",st)
    assert not er,er
    print('Livets träd OK')
