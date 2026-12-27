"""Kontrollera arv och slump med fast frö samt prova vyerna i två storlekar."""
from bygg import URL
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b=p.chromium.launch()
    errors=[]
    for width,height in [(390,844),(1024,768)]:
        g=b.new_page(viewport=dict(width=width,height=height),has_touch=True)
        g.on('pageerror',lambda e:errors.append(str(e)))
        g.route('**/fonts.g*/**',lambda r:r.abort())
        g.goto(URL)
        assert g.evaluate("""()=>{
            const parents=Object.freeze(Array.from({length:12},(_,i)=>i%2===0)),r=seed(42);
            const counts=new Set();let summer=0,fall=0;
            for(let i=0;i<500;i++){
                const a=offspring(parents,true,r),b=offspring(parents,false,r);
                if(a.length!==12||b.length!==12||a.some(x=>!parents.includes(x)))return false;
                counts.add(a.filter(Boolean).length);summer+=a.filter(Boolean).length;fall+=b.filter(Boolean).length;
            }
            return summer>3000&&fall<3000&&counts.size>3&&
              offspring(Array(12).fill(true),false,r).every(Boolean)
        }""")
        g.evaluate("""()=>{
            players=[{id:'1',name:'T',ok:1}];saveP();playAs('1');S.snd=false;
            S.soup.st=.5;soupIn();next()
        }""")
        assert 'gren' in g.inner_text('#lh')
        g.screenshot(path=f'/tmp/trad{width}.png')
        g.tap('#lok')
        g.tap('#trail')
        g.tap('#learn')
        g.tap('#meadowOpen')
        assert '6 gröna · 6 bruna' in g.inner_text('.counts')
        g.screenshot(path=f'/tmp/ang{width}.png')
        g.get_by_text('Byt till höst',exact=False).tap()
        assert '6 gröna · 6 bruna' in g.inner_text('.counts')
        g.get_by_text('🟤 Brun',exact=True).tap()
        assert 'Förut · 6 gröna · 6 bruna' in g.inner_text('#pageQ')
        assert 'Ingen fjäril bytte färg' in g.inner_text('#pageQ')
        g.screenshot(path=f'/tmp/host{width}.png')
        g.get_by_text('Gissa igen').tap()
        g.get_by_text('🟢 Grön',exact=True).tap()
        assert '3' in g.inner_text('#pageQ h2')
        g.get_by_text('Börja om',exact=True).tap()
        assert '6 gröna · 6 bruna' in g.inner_text('.counts')
        g.tap('#leaveQ')
        assert g.is_visible('#guide')
        g.close()
    assert not errors,errors
    print('Arv, miljö och slump OK')
