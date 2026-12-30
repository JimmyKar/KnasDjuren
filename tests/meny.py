"""Startskärmen och spelarens meny: fortsätta, nytt djur, mina djur och en resa som ligger kvar."""
from bygg import URL
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();er=[]
    for w,h in((820,1100),(1080,760),(390,760)):
        g=b.new_page(viewport={'width':w,'height':h},has_touch=True);g.set_default_timeout(5000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(URL)
        g.evaluate("""()=>{for(const[id,n,s]of[['1','Alfa',0],['9','Beata',1]]){const l=[1,2,3].map(i=>({...rnd(seed(i+9+s*7)),id:'x'+id+i,name:'Djur'+i}));localStorage[key(id)]=JSON.stringify({...DEF(),snd:false,list:l,cur:l[1].id,soup:s?{...soupNew(),st:.5,lv:2,pk:2,n:7,ts:{'#e85d9e':5}}:null});players.push({id,name:n,ok:1})}saveP()}""")
        g.reload();g.wait_for_timeout(200)
        # barnens skärm visar bara spelarna, vuxenvalen är undangömda
        assert g.locator('#pg button').count()==3 and not g.is_visible('#pe') and not g.is_visible('#newImport');g.screenshot(path=f'/tmp/me{w}-1.png')
        g.click('#vux');assert g.is_visible('#pe');g.screenshot(path=f'/tmp/me{w}-1v.png')
        # utan pågående resa: fortsätt med senaste djuret
        g.click('#pg button >> nth=0');assert 'Hej Alfa!'==g.inner_text('#hh') and 'Djur2' in g.inner_text('#hF');g.screenshot(path=f'/tmp/me{w}-2.png')
        g.click('#hF');assert g.is_visible('#tray') and g.input_value('#name')=='Djur2'
        # nytt djur utan resa går direkt till ursörjan
        g.click('#topB .byt');g.click('#hN');assert g.inner_text('#ct')=='Ursörjan' and not g.is_visible('#dH')
        # byt spelare: Beata är mitt i manethavet
        g.click('#cellB .byt');g.click('#hB');g.click('#pg button >> nth=1');assert 'manethavet' in g.inner_text('#hF');g.wait_for_timeout(100);g.screenshot(path=f'/tmp/me{w}-3.png')
        a=g.evaluate('S.soup.n+ce.x');g.wait_for_timeout(300);assert g.evaluate('S.soup.n+ce.x')==a,'resan ska stå still bakom menyn'
        # leka med ett färdigt djur mitt i resan, och komma tillbaka
        g.click('#hM');assert g.is_visible('#dList');g.click('#list .o >> nth=0');assert g.input_value('#name')=='Djur1'
        g.click('#play');g.wait_for_timeout(300);g.click('#back');assert g.evaluate("S.soup.st===.5&&S.soup.lv===2&&S.soup.n>=7")
        g.reload();g.click('#pg button >> nth=1');assert 'manethavet' in g.inner_text('#hF')
        g.click('#hF');assert g.inner_text('#ct')=='Manethavet' and g.evaluate('S.soup.lv')==2
        # nytt djur mitt i en resa frågar först
        g.click('#cellB .byt');g.click('#hN');assert 'manethavet' in g.inner_text('#hq') and g.evaluate('S.soup.st')==.5;g.screenshot(path=f'/tmp/me{w}-4.png')
        g.click('#hql button >> nth=0');assert g.inner_text('#ct')=='Manethavet'
        g.click('#cellB .byt');g.click('#hN');g.click('#hT');assert g.is_visible('#hF')
        g.evaluate("S.grenar=['black']");g.click('#hN');g.click('#hql button >> nth=1');assert g.locator('#hql button').count()==2 and g.evaluate('S.soup.st')==.5
        g.click('#hql button >> nth=1');assert g.is_visible('#dBr') and g.evaluate('S.soup.fork')==1
        # även knappen i Mina djur frågar
        g.evaluate("$('dBr').hidden=true;go('build')");g.click('#mine');g.click('#nyt');assert g.is_visible('#hq');g.click('#hql button >> nth=1');assert g.inner_text('#ct')=='Ursörjan'
        # fullt stall
        g.evaluate("S.soup=null;S.list=Array.from({length:30},(_,i)=>({...copy(START),id:'q'+i}));cr=S.list[0];go('build')");g.click('#topB .byt');g.click('#hN');assert 'fullt' in g.inner_text('#hq');g.click('#hql button');assert g.is_visible('#dList') and g.evaluate('S.list.length')==30
        for i in g.evaluate("[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>[b.id||b.textContent,b.offsetWidth,b.offsetHeight])"):assert i[1]>=44 and i[2]>=44 or i[0] in('',),i
        # spelet stängdes mitt i ett val: valet hör till resan och får inte följa med till något annat
        for o,ruta in(("{st:.5,lv:3,pk:2}",'#pick'),("{st:.75,lv:5,pk:5,fork:1}",'#dBr')):
            for knapp in('#hF','#hM','#hN'):
                g.evaluate("S.grenar=[];S.list=S.list.slice(0,3);cr=S.list[0];S.soup={...soupNew(),ts:{'#e85d9e':5},..."+o+"};save()");g.reload();g.click('#pg button >> nth=1');assert not g.is_visible(ruta)
                fore=g.evaluate('JSON.stringify(S.soup)');g.click(knapp)
                if knapp=='#hF':assert g.is_visible(ruta) and g.evaluate('mode')=='cell'
                elif knapp=='#hM':
                    assert not g.is_visible(ruta) and g.is_visible('#dList');g.click('#list .o >> nth=0');assert g.evaluate('JSON.stringify(S.soup)')==fore
                    g.click('#topB .byt');g.click('#hF');assert g.is_visible(ruta)
                else:
                    g.click('#hT');g.click('#hF');assert g.is_visible(ruta)
                    g.evaluate('hem()');g.click('#hN');g.click('#hql button >> nth=1');assert not g.is_visible(ruta) and g.evaluate('S.soup.st===0&&S.soup.pk===0&&!S.soup.fork')
        g.close();print(w,'ok')
    # liggande mobil: alla val ska synas utan att rulla
    for w,h in((844,390),(667,375)):
        g=b.new_page(viewport={'width':w,'height':h},has_touch=True);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(URL)
        g.evaluate("()=>{players.push({id:'1',name:'Alfa',ok:1});saveP();localStorage[key('1')]=JSON.stringify({...DEF(),snd:false,soup:{...soupNew(),st:.5,lv:2,pk:2}})}");g.reload();g.click('#pg button >> nth=0');g.wait_for_timeout(150);g.screenshot(path=f'/tmp/me{w}-l.png')
        for i in('hF','hN','hM','hB'):
            q=g.evaluate("i=>{const r=$(i).getBoundingClientRect(),t=$('talk').getBoundingClientRect();return[r.top,r.bottom,r.height,r.right<t.left||r.left>t.right||r.bottom<t.top||r.top>t.bottom]}",i);assert q[0]>=0 and q[1]<=h and q[2]>=44 and q[3],(w,i,q)
        g.close()
    assert not er,er
    print('Meny OK')
