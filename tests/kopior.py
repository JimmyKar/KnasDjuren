"""Filflödet, äldre profil, gränsfall och quiz med ändrad ordning."""
from bygg import URL, page
from playwright.sync_api import sync_playwright
import json

with sync_playwright() as p:
    b = p.chromium.launch()
    errors = []
    def tab(width, height):
        g = b.new_page(viewport=dict(width=width,height=height),has_touch=True)
        g.on('pageerror',lambda e:errors.append(str(e)))
        g.route('**/fonts.g*/**',lambda r:r.abort())
        g.goto(URL)
        return g

    def choose_file(g, selector, data):
        with g.expect_file_chooser() as f:
            g.tap(selector)
        f.value.set_files(dict(name='spel.json', mimeType='application/json', buffer=data))

    def targets(g):
        assert not g.evaluate("""()=>[...document.querySelectorAll('button')].filter(b=>
         (!document.querySelector('dialog[open]')||b.closest('dialog[open]'))&&b.offsetWidth>0&&
         (b.offsetHeight<44||b.offsetWidth<44)).map(b=>[b.id,b.textContent,b.offsetWidth,b.offsetHeight])""")

    g = tab(390,844)
    g.evaluate("""()=>{
        players=[{id:'1',name:'T',ok:1}];saveP();
        S=DEF();S.snd=false;S.quiz={known:[35],dna:2,prizes:[],pet:-1};
        localStorage.knasdjur=JSON.stringify(S);localStorage[bk('1')]='manual';
        playAs('1');roundQ(0);
        window.answer=()=>{
           const r=S.quiz.round,correct=questions.get(r.ids[r.turn])[1];
           [...pageQ.querySelectorAll('.answers button')].find(b=>b.lastChild.textContent===correct.slice(correct.indexOf(' ')+1)).click()
        }
    }""")
    targets(g)
    g.evaluate("answer();pageQ.lastChild.click();answer()")
    state=g.evaluate('S.quiz')
    assert state['dna']==6 and state['round']['turn']==2
    expected=g.evaluate('questions.get(S.quiz.round.ids[2])[0]')
    # Byt ordning i källfilen innan den läses in igen.
    before,block=page.split(b'const bank=`\n')
    rows,end=block.split(b'\n`.trim()',1)
    modified=before+b'const bank=`\n'+b'\n'.join(reversed(rows.splitlines()))+b'\n`.trim()'+end
    g.route(URL,lambda route:route.fulfill(body=modified,content_type="text/html; charset=utf-8"))
    g.reload()
    g.locator('#pg button').first.tap()
    if g.is_visible('#hF'): g.tap('#hF')
    g.tap('#labOpen')
    g.tap('#continueQuiz')
    assert g.inner_text('#pageQ h2')==expected
    g.tap('#leaveQ')
    g.tap('#topB .byt')
    g.tap('#hB')
    g.tap('#vux')
    g.tap('#pe')
    g.locator('#pg button').first.tap()
    if g.is_visible('#hF'): g.tap('#hF')
    g.tap('#files')
    targets(g)
    with g.expect_download() as result:
        g.tap('#exportGame')
    data=result.value.path().read_bytes()
    saved=json.loads(data)
    assert saved['game']['quiz']==state
    assert 'players' not in saved and 'name' not in saved
    old=g.evaluate("localStorage.knasdjur")
    g.tap('#autoGame')
    assert g.is_visible('#applyGame')
    g.tap('#vaultClose')
    assert g.evaluate("localStorage.knasdjur")==old
    g.tap('#files')
    choose_file(g,'#replaceGame',b'{')
    g.wait_for_selector('#vaultTitle:text("Ingen ändring")')
    assert g.evaluate('localStorage.knasdjur')==old
    g.tap('#vaultClose')
    g.evaluate("localStorage.knasdjur='broken'")
    g.tap('#files')
    g.tap('#autoGame')
    g.tap('#applyGame')
    assert g.evaluate("localStorage[rawKey('1')]==='broken'&&localStorage[bk('1')]==='manual'&&!!readP('1')")
    print('Kopior, avbryt och skadat original OK')

    h=tab(1024,768)
    bad=json.loads(data)
    bad['game']['list'][0]['ps'][0]['t']='missing'
    choose_file(h,'#firstImport',json.dumps(bad).encode())
    h.wait_for_selector('#vaultTitle:text("Ingen ändring")')
    assert h.evaluate('localStorage.length')==0
    h.tap('#vaultClose')
    choose_file(h,'#firstImport',data)
    h.fill('#vaultBody input','U')
    h.screenshot(path='/tmp/kopia-ipad.png')
    targets(h)
    h.tap('#applyGame')
    assert h.evaluate('S.quiz')==state
    h.tap('#labOpen')
    h.tap('#continueQuiz')
    assert h.inner_text('#pageQ h2')==expected
    assert h.evaluate("""()=>{
        const correct=questions.get(S.quiz.round.ids[2])[1];
        const b=[...pageQ.querySelectorAll('.answers button')].find(b=>b.lastChild.textContent===correct.slice(correct.indexOf(' ')+1));
        b.click();b.click();pageQ.lastChild.click();
        return S.quiz.dna===8&&!S.quiz.round&&S.quiz.known.length===4
    }""")
    print('Import i ny profil, stabila id:n och poäng OK')
    h.tap('#leaveQ')
    assert h.evaluate("""()=>{
       const a=rnd();a.ps=Array.from({length:40},()=>part('eye',4,0,0));
       const other=rnd();other.ps=Array.from({length:40},()=>part('oldWing',1,0,0));
       const v=DEF();v.list.push(other);localStorage[key('2')]=JSON.stringify(v);
       players.push({id:'2',name:'V'});saveP();setCr(a);go('bo');
       const guest=bo.all.find(k=>k.ow);
       if(!guest||guest.ps.length!==40)return false;
       for(let i=0;i<50;i++){
        const z=child(a,guest);
        if(z.c.ps.length>40||z.got[1].includes('vingar')!==z.c.ps.some(p=>p.t==='oldWing'))return false
       }
       go('build');if(add('eye')!==null||cr.ps.length!==40)return false;
       while(S.list.length<30)S.list.push({...copy(START),id:'k'+S.list.length});
       const ids=S.list.map(k=>k.id);
       $('nyt').click();if(S.soup)return false;
       go('bo');boEgg();if(bo.st!=='idle')return false;
       S.soup={...soupNew(),st:2};go('cell');next();
       return S.list.length===31&&ids.every(id=>S.list.some(k=>k.id===id))&&validTransfer(readP(me))
    }""")
    assert not errors,errors
    print('Fullt stall, 40 delar och arv mellan profiler OK')
