# -*- coding: utf-8 -*-
"""Test automatico dell'app: inietta uno script di test nell'HTML generato e lo esegue in Edge headless."""
import json, os, re, subprocess, sys, tempfile, html
import contenuto as C
from genera import APP_OUT, EDGE, norm

TEST_JS = r"""
<script>
window.__errors=[]; window.addEventListener('error',function(e){__errors.push(String(e.message)+' @'+e.lineno);});
window.confirm=function(){return true;}; window.alert=function(m){__errors.push('ALERT '+m);};
try{localStorage.clear();}catch(e){}
</script>
"""

RUNNER = r"""
<script>
(function(){
var EXP=__EXP__, out=[], fails=0;
function ok(c,m){ out.push((c?'PASS ':'FAIL ')+m); if(!c) fails++; }
function txt(){ return document.getElementById('app').innerText; }
function q(s){ return document.querySelector(s); }
function wait(ms){ return new Promise(function(r){ setTimeout(r,ms); }); }
async function run(){
  var D=window.NR_DATA, NR=window.NR;
  ok(/Inserisci il codice/.test(txt()), 'home mostra campo codice');
  // codici
  for (var id in EXP.codes){ var r=NR.findOpen(NR.norm(EXP.codes[id]), D.chars); ok(r && r.id===id && r.name===EXP.names[id], 'codice '+id+' -> '+(r&&r.name)); }
  ok(NR.findOpen(NR.norm('PIPPO-12'), D.chars)===null, 'codice sbagliato rifiutato');
  // capitoli
  for (var i=0;i<D.chapters.length;i++){ var c=D.chapters[i], pw=NR.norm(EXP.pw[c.id]);
    var s=NR.tryOpen(pw,c.shared); ok(!!s && s.html.length>100, 'capitolo '+c.id+' condiviso ('+(s?s.html.length:0)+' car.)');
    ok(NR.tryOpen(NR.norm('SBAGLIATA'),c.shared)===null, 'capitolo '+c.id+' password errata rifiutata');
    if(c.priv){ for (var id2 in EXP.codes){ var p=NR.findOpen(pw+'|'+NR.norm(EXP.codes[id2]), c.priv); ok(p && p.who===id2, 'privato '+c.id+' '+id2); } }
  }
  // reperti
  for (var rk in EXP.rep){ var code=NR.norm(EXP.rep[rk].code), h=NR.hex(NR.sha256(NR.utf8('REP|'+code))).slice(0,16), r=null;
    D.rep.forEach(function(x){ if(x.h===h) r=x; });
    ok(!!r && D.chapters[r.ch].id===EXP.rep[rk].atto, 'reperto '+rk+' atto giusto');
    var o=r && NR.tryOpen(NR.norm(EXP.pw[EXP.rep[rk].atto])+'|'+code, r.blob); ok(!!o, 'reperto '+rk+' decifrato: '+(o&&o.title)); }
  ok(!!NR.tryOpen(NR.norm(EXP.pw.atto3)+'|'+EXP.pin, D.pin.blob), 'PIN giusto apre il telefono');
  ok(!NR.tryOpen(NR.norm(EXP.pw.atto3)+'|123456', D.pin.blob), 'PIN sbagliato rifiutato');
  // ---- flusso UI ----
  q('#code').value='  '+EXP.codes.alex.toLowerCase().replace('-',' ')+' '; q('#go').click(); await wait(300);
  ok(txt().indexOf(EXP.names.alex)>=0, 'UI: login con codice minuscolo/spazi');
  var st=JSON.parse(localStorage.getItem('neve-rossa-2026-v1')||'{}'); ok(st.code===NR.norm(EXP.codes.alex), 'UI: stato salvato in localStorage');
  q('#me').click(); await wait(50); ok(/Da nascondere/.test(txt()), 'UI: scheda base visibile'); q('#bk').click(); await wait(50);
  q('#pw1').value=EXP.pw.atto1; q('[data-un="1"]').click(); await wait(300);
  ok(!!q('[data-sh="1"]'), 'UI: atto 1 sbloccato');
  q('#pw0').value='tormenta'; q('[data-un="0"]').click(); await wait(300);
  ok(!!q('[data-sh="0"]'), 'UI: prologo sbloccato');
  q('[data-sh="0"]').click(); await wait(50); ok(/Da leggere ad alta voce/i.test(txt()) && /valanga/.test(txt()), 'UI: prologo condiviso'); ok(!!document.querySelector('.mappa svg') && /La baita della storia/.test(txt()), 'UI: pianta e percorsi nel prologo');
  q('#bk').click(); await wait(50);
  q('[data-pr="0"]').click(); await wait(50); ok(!!q('#veil') && /Sei innocente/.test(txt()), 'UI: dossier privato coperto + contenuto Alex');
  q('#bk').click(); await wait(50);
  q('#pw2').value=EXP.pw.atto3; q('[data-un="2"]').click(); await wait(300);
  ok(/un altro capitolo/.test(txt()), 'UI: avviso password di altro capitolo');
  q('#pw2').value=EXP.pw.atto2; q('[data-un="2"]').click(); await wait(300); ok(!!q('[data-sh="2"]'), 'UI: atto 2 sbloccato');
  q('[data-sh="1"]').click(); await wait(50); ok(/referto/i.test(txt()) && !q('#prz'), 'UI: atto 1 condiviso senza widget premio'); q('#bk').click(); await wait(50);
  q('#pw3').value=EXP.pw.atto3; q('[data-un="3"]').click(); await wait(300);
  q('[data-sh="3"]').click(); await wait(50); ok(!!q('#pinv'), 'UI: widget PIN');
  for(var k=0;k<3;k++){ q('#pinv').value='111111'; q('#pinb').click(); await wait(80); }
  ok(/bloccato/i.test(q('#pinm').textContent), 'UI: blocco dopo 3 PIN errati');
  window.NR.S().pinLockUntil=0; q('#pinv').value=EXP.pin; q('#pinb').click(); await wait(100);
  ok(/Portafoglio/.test(txt()), 'UI: PIN corretto mostra il telefono');
  q('#bk').click(); await wait(50);
  q('#pw4').value=EXP.pw.finale; q('[data-un="4"]').click(); await wait(300);
  ok(q('[data-pr="4"]')===null, 'UI: rivelazione senza parte privata');
  q('[data-sh="4"]').click(); await wait(50); q('#rvb').click(); await wait(30); ok(/Le prove/.test(txt()), 'UI: rivelazione mostrata');
  q('#bk').click(); await wait(50);
  q('#rep').click(); await wait(50); q('#rc').value=EXP.rep.O1.code.toLowerCase(); q('#rb').click(); await wait(300); ok(/Reperto/.test(txt()), 'UI: reperto O1 da UI');
  q('#bk').click(); await wait(50); q('#bk').click(); await wait(50);
  q('#sf').click(); await wait(30); q('[data-t="60"]').click(); await wait(1500); ok(/00:5/.test(q('#tv').textContent), 'UI: timer parte ('+q('#tv').textContent+')'); q('#ts').click(); q('#bk').click(); await wait(30);
  // reload simulato: nuova istanza legge lo stato
  var st2=JSON.parse(localStorage.getItem('neve-rossa-2026-v1')); ok(Object.keys(st2.unlocked).length===5, 'UI: 5 capitoli salvati ('+Object.keys(st2.unlocked).join(',')+')');
  q('#reset').click(); await wait(80); ok(/Inserisci il codice/.test(txt()), 'UI: ricomincia torna alla home');
  ok(window.__errors.length===0, 'nessun errore JS '+JSON.stringify(window.__errors));
}
run().catch(function(e){ ok(false,'eccezione '+e+' '+(e.stack||'')); }).then(function(){
  var pre=document.createElement('pre'); pre.id='TESTOUT'; pre.textContent='RESULTS '+fails+' FAILS\n'+out.join('\n'); document.body.appendChild(pre);
});
})();
</script>
"""

def main():
    src = open(APP_OUT, encoding="utf-8").read()
    exp = {"codes": C.CODES, "names": C.NAMES, "pw": C.PASSWORDS, "pin": C.PIN,
           "rep": {k: {"code": C.REPERTI_CODES[k], "atto": v["atto"]} for k, v in C.REPERTI.items()}}
    page = src.replace("<head>", "<head>" + TEST_JS, 1).replace("</body>", RUNNER.replace("__EXP__", json.dumps(exp)) + "</body>")
    tmpdir = sys.argv[1] if len(sys.argv) > 1 else tempfile.gettempdir()
    path = os.path.join(tmpdir, "neve-rossa-TEST.html")
    open(path, "w", encoding="utf-8").write(page)
    exe = next(p for p in EDGE if os.path.exists(p))
    r = subprocess.run([exe, "--headless=new", "--disable-gpu", "--virtual-time-budget=60000", "--dump-dom",
                        "file:///" + path.replace("\\", "/")], capture_output=True, timeout=240)
    dom = r.stdout.decode("utf-8", "replace")
    m = re.search(r'<pre id="TESTOUT">(.*?)</pre>', dom, re.S)
    print(html.unescape(m.group(1)) if m else "NESSUN RISULTATO\n" + dom[-2000:] + r.stderr.decode("utf-8", "replace")[-2000:])

if __name__ == "__main__":
    main()
