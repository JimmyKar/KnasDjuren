from bygg import URL
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();er=[]
    for w,h in((1180,820),(820,1180)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort());(g.goto(URL),g.evaluate("players=[{id:'1',name:'T',ok:1}];saveP();playAs('1')"));g.wait_for_timeout(300)
        # speltid: snabb spelare (jagar närmaste) och ett barn (siktar om sällan, slumpvis)
        for bot in('snabb','barn'):
            print(w,bot,g.evaluate("""bot=>{const out=[];for(let n=0;n<4;n++){for(const st of ALL){S.soup=soupNew();S.soup.st=st;soupIn();let t=0,aim=0;S.snd=false;while(t<1500){t+=1/50;time+=1/50;if(aim<=0){let q;if(bot==='snabb'){q=ce.f.slice().sort((a,b)=>Math.hypot(a.x-ce.x,a.y-ce.y)-Math.hypot(b.x-ce.x,b.y-ce.y))[0];aim=.25}else{q=pick(ce.f.filter(f=>Math.hypot(f.x-ce.x,f.y-ce.y)<700*cz));aim=1.3+Math.random()*.9}if(q)tgt={held:false,x:q.x,y:q.y}}aim-=1/50;cellStep(1/50);if(!$('pick').hidden)$('pk').children[Math.floor(Math.random()*$('pk').children.length)].click();if(!$('dBr').hidden){$('dBr').hidden=true;break}if(!$('land').hidden){$('land').hidden=true;break}}out.push(({10:'skal ',11:'rev ',20:'trilobit ',21:'mossa ',0:'cell ',.25:'flock ',1.5:'vik ',.5:'manet ',.75:'botten ',2:'sump ',1:'hav '})[st]+Math.round(t)+'s')}}S.soup=soupNew();mode='cell';soupIn();return out.join(', ')}""",bot))
        g.evaluate("S.soup={st:0,pk:4,lv:4,n:10,ts:{'#e85d9e':9,'#ffc02e':5},up:['cil','mage','oga','gissel']};soupIn();cz=ZO[4]");g.wait_for_timeout(600);g.screenshot(path=f'/tmp/m{w}a.png')
        g.evaluate("S.soup={st:1,pk:4,lv:4,n:10,ts:{'#e85d9e':9,'#ffc02e':5},up:['cil','oga','skal','segel','horn','lampa']};soupIn();cz=ZO[4];ce.y=1000");g.wait_for_timeout(600);g.screenshot(path=f'/tmp/m{w}b.png')
        g.evaluate("choose()");g.wait_for_timeout(200);g.screenshot(path=f'/tmp/m{w}c.png');g.close()
    print('fel',er)
    assert not er, er
