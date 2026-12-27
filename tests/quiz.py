"""Öva, samla, handla, byt spelare och kontrollera alla frågor."""
from bygg import URL
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b=p.chromium.launch()
    errors=[]
    for width,height in [(1024,768),(390,844)]:
        g=b.new_page(viewport=dict(width=width,height=height),has_touch=True)
        g.on('pageerror',lambda e:errors.append(str(e)))
        g.route('**/fonts.g*/**',lambda r:r.abort())
        g.goto(URL)
        g.evaluate("""players=[{id:'1',name:'T',ok:1},{id:'2',name:'U',ok:1}];saveP();playAs('1');S.snd=false;next()""")
        g.tap('#challenge')
        assert g.locator('.answers button').count()==3
        g.screenshot(path=f'/tmp/q{width}.png')
        assert g.evaluate("""()=>{
          if(bank.length!==135||new Set(bank.map(q=>q[0])).size!==135||LOCK.length!==15)return false;
          for(const q of bank)if(q.length!==5||new Set(q.slice(1,4)).size!==3)return false;
          window.solveRound=()=>{
            for(let j=0;j<3;j++){
              const question=bank.find(q=>q[0]===pageQ.querySelector('h2').textContent);
              const buttons=[...pageQ.querySelectorAll('.answers button')];
              const buttonFor=a=>buttons.find(b=>b.lastChild.textContent===a.slice(a.indexOf(' ')+1));
              const before=record().dna;
              buttonFor(question[2]).click();
              if(!pageQ.querySelector('.hint')||record().dna!==before)throw Error('ledtråd');
              buttonFor(question[1]).click();buttonFor(question[1]).click();
              pageQ.lastChild.click()
            }
          };
          solveRound();return record().dna===6&&fossils()===1
        }""")
        g.evaluate("""()=>{
            for(let i=0;i<9;i++)for(let j=0;j<5;j++){roundQ(i);solveRound()}
            roundQ(1);solveRound();changeQ();
            for(let j=0;j<3;j++){
              pageQ.querySelectorAll('.tiles button')[j].click();
              if(record().mutation!==j)throw Error('mutation');
              glowQ(g,25)
            }
            museumQ()
        }""")
        assert g.evaluate("record().dna===270&&record().known.length===135&&fossils()===9")
        g.screenshot(path=f'/tmp/mus{width}.png')
        g.evaluate("""()=>{
          for(let j=0;j<6;j++){museumQ();pageQ.querySelector(':scope > button').click()}
          for(let j=0;j<9;j++){museumQ();pageQ.querySelectorAll('.tiles button')[j].click()}
          storeQ()
        }""")
        g.screenshot(path=f'/tmp/shop{width}.png')
        assert g.evaluate("""()=>{
          for(let i=0;i<7;i++){
            pageQ.querySelectorAll('.tiles button')[i].click();
            const buy=pageQ.querySelector(':scope > button');buy.click();buy.click()
          }
          return record().dna===125&&new Set(record().prizes).size===13&&S.un.length===0
        }""")
        g.tap('#leaveQ')
        g.tap('#lok')
        g.evaluate("""()=>{playAs('2');if(S.quiz)throw Error('profil');playAs('1')}""")
        g.reload()
        assert g.evaluate("""()=>{
         playAs('1');if(record().dna!==125||record().pet!==8||record().mutation!==2)return false;
         S.soup=null;go('build');cr.pat='aurora';
         for(const t in labParts){tab=D[t].k;items();add(t)}
         save();build();go('play');world();return true
        }""")
        g.wait_for_timeout(350)
        g.screenshot(path=f'/tmp/pet{width}.png')
        g.close()
        print(width,errors)
    assert not errors,errors
