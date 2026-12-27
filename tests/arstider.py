"""Årstider på Ängen, tre sätt att klara vintern, övning på missade frågor och släktträd."""
from bygg import URL
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();er=[]
    for w,h in((820,1100),(1180,740),(390,760)):
        g=b.new_page(viewport={'width':w,'height':h},has_touch=True);g.set_default_timeout(5000);g.on('pageerror',lambda e:er.append(str(e)));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(URL)
        g.evaluate("players=[{id:'1',name:'T',ok:1}];saveP();playAs('1');S.snd=false;S.soup=null;go('build')")
        ut=g.evaluate("""()=>{const r={},kor=(s,f)=>{for(let i=0;i<s*50;i++){step(.02);if(f&&f())return i/50}return null};
          const djur=(...t)=>{cr=copy(START);cr.id='p';S.list=[cr];cr.ps=[part('paw',1,0,.6),part('paw',3,0,.6),...t.map(x=>part(x,...HOME[D[x].k]))];pl=null;S.vin=[];mode='play';enter(0)};
          // året går runt av sig självt och börjar på sommaren
          djur();const sett=[ar];for(let i=0;i<4;i++){kor(61);sett.push(ar)}r.varv=sett.join('')==='01230';
          // utan skydd: långsam men aldrig fast, och inget sätt räknas
          djur();season(2);const mat=w.fr.filter(q=>!q.vi).length,x=pl.x;tgt={held:false,x:x+4000,y:pl.y};kor(3);r.fryser=WS[0].cold===1&&pl.x-x>150&&mat<w.fr.length/2;kor(30);r.inget=!S.vin.length;
          season(0);r.sommar=!WS[0].cold&&w.fr.every(q=>!q.vi);
          djur('fur');season(2);kor(13);r.pals=S.vin.join()==='pals'&&ar===2;
          djur('drak');season(2);flyS();kor(3.5);r.flytt=S.vin.join()==='flytt'&&ar===3&&!somn;
          djur();season(2);flyS();kor(4);r.ej_flytt=!S.vin.length;
          djur();season(2);pl.x=IDE;kor(4);r.ej_ide=!S.vin.length;
          djur();season(1);for(const q of w.fr.slice(0,6)){pl.x=q.x;pl.y=gh(pl.x);q.y=pl.y-30;pl.vx=0;tgt=null;kor(.1)}r.forrad=forrad>=6;season(2);pl.x=IDE;pl.y=gh(IDE);kor(4);r.ide=S.vin.join()==='ide'&&ar===3;
          S.vin=['pals','flytt','ide'];r.vinge=owned('frost');save();r.spar=validTransfer(decodeGame(localStorage[key('1')]));
          enter(2);r.annan=$('ar').hidden&&WS[2].n==='Månen';
          return r}""")
        fel={k for k,v in ut.items() if v is not True};assert not fel,fel
        g.evaluate("cr=S.list[0]=copy(START);cr.ps.push(part('drak',2,-.2,-.9));mode='build';pl=null;$('newP').hidden=true;go('play',0)")
        for i,n in enumerate(('sommar','host','vinter','var')):
            g.evaluate("i=>{season(i);pl.x=2000;cam[0]=1650}",i);g.wait_for_timeout(500);g.screenshot(path=f'/tmp/ar{w}-{n}.png')
        g.evaluate("season(2)");g.click('#flyS');g.wait_for_timeout(1200);g.screenshot(path=f'/tmp/ar{w}-flytt.png')
        g.evaluate("somn=0;season(0)");g.click('#ar');assert 'Höst' in g.inner_text('#ar')
        # övning: missade frågor kommer tillbaka tills de klaras på första försöket
        assert g.evaluate("""()=>{const svar=ok=>{const q=bank.find(q=>q[0]===pageQ.querySelector('h2').textContent),bs=[...pageQ.querySelectorAll('.answers button')],f=a=>bs.find(b=>b.lastChild.textContent===a.slice(a.indexOf(' ')+1));if(!ok)f(q[2]).click();f(q[1]).click();pageQ.lastChild.click()};
          roundQ(7);for(let i=0;i<3;i++)svar(false);if(record().miss.length!==3)return false;hubQ();if(!$('againQ'))return false;const d=record().dna;$('againQ').click();if(!validRound(record().round))return false;svar(false);svar(true);svar(true);
          if(record().miss.length!==1||record().dna!==d)return false;hubQ();return !$('againQ')&&validTransfer(decodeGame(localStorage[key('1')]))}""")
        g.evaluate("record().miss=[105,120,3,4];hubQ()");g.wait_for_timeout(200);g.screenshot(path=f'/tmp/ar{w}-quiz.png');g.click('#leaveQ')
        # släktträd med en förälder som inte längre finns
        g.evaluate("""()=>{const A=rnd(),B=rnd(),C=rnd();A.id='a';A.name='Anna';B.id='b';B.name='Bo';C.id='c';C.name='Cia';const m=(x,y,id,n)=>{const q=child(x,y).c;q.id=id;q.name=n;return q};const d=m(A,B,'d','Dino'),e=m(d,C,'e','Ella'),f=m(e,A,'f','Frej');S.list=[START,A,C,d,e,f].map(copy);cr=S.list[0];go('build');list();$('dList').hidden=false;tree(S.list.find(k=>k.id==='e'))}""")
        t=g.inner_text('#dSaga');assert all(x in t for x in('Anna och Bo','Dino och Cia','Frej')),t;g.wait_for_timeout(150);g.screenshot(path=f'/tmp/ar{w}-slakt.png')
        g.close();print(w,'ok')
    assert not er,er
    print('Årstider, övning och släktträd OK')
