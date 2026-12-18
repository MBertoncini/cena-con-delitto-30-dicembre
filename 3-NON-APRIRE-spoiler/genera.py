# -*- coding: utf-8 -*-
"""
Genera:
  ../2-DA-CONDIVIDERE/neve-rossa.html          (app cifrata, offline)
  ./stampe.html  ->  ../2-DA-CONDIVIDERE/stampe-NON-LEGGERE.pdf
Uso:  python genera.py            (tutto)
      python genera.py --no-pdf   (solo app + stampe.html)

Cifratura: chiave = SHA-256 iterato (ITER volte) su parola normalizzata + salt globale;
keystream = SHA-256(chiave || salt_blocco || contatore) in XOR; controllo = SHA-256(chiave||salt||"chk")[:8].
Funziona in puro JS anche da file:// (niente crypto.subtle).
"""
import base64, hashlib, html, json, os, random, re, subprocess, sys, tempfile, time, unicodedata
import contenuto as C
import stampe

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "2-DA-CONDIVIDERE")
APP_OUT = os.path.join(OUT, "neve-rossa.html")
PDF_OUT = os.path.join(OUT, "stampe-NON-LEGGERE.pdf")
PRINT_HTML = os.path.join(HERE, "stampe.html")
ITER = 1500
EDGE = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"]

def headless(args, timeout=90):
    """Browser headless con un profilo temporaneo, separato da quello aperto dall'utente."""
    exe = next((p for p in EDGE if os.path.exists(p)), None)
    if not exe:
        raise RuntimeError("Chrome o Edge non trovato")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        return subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-first-run", "--user-data-dir=" + prof] + args,
                              capture_output=True, timeout=timeout)

def stampa_pdf(html_path, pdf):
    if os.path.exists(pdf):
        os.remove(pdf)
    headless(["--no-pdf-header-footer", "--virtual-time-budget=5000", "--print-to-pdf=" + pdf, "file:///" + html_path.replace("\\", "/")])
    for _ in range(60):                    # alcune versioni di Edge scrivono il file dopo essere uscite
        if os.path.exists(pdf) and os.path.getsize(pdf) > 0:
            return pdf
        time.sleep(0.5)
    raise RuntimeError("PDF non generato: " + pdf)

# ---------------------------------------------------------------- markup
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)([^*]+?)\*(?!\w)", r"<em>\1</em>", s)
    return s

def md(text):
    out = []
    blocks = re.split(r"\n\s*\n", text.strip("\n"))
    for b in blocks:
        b = b.strip("\n")
        if not b.strip():
            continue
        lines = b.split("\n")
        first = lines[0]
        if first.startswith("<"):
            out.append(b)
        elif first.strip() == "---":
            out.append("<hr>")
        elif first.startswith("## "):
            out.append("<h3>%s</h3>" % inline(first[3:]))
            if len(lines) > 1:
                out.append(md("\n".join(lines[1:])))
        elif first.startswith("# "):
            out.append("<h2>%s</h2>" % inline(first[2:]))
            if len(lines) > 1:
                out.append(md("\n".join(lines[1:])))
        elif all(l.startswith("- ") or l.startswith("<") for l in lines):
            items = []
            for l in lines:
                if l.startswith("- "):
                    items.append("<li>%s</li>" % inline(l[2:]))
                else:
                    if items:
                        items[-1] = items[-1][:-5] + l + "</li>"
            out.append("<ul>%s</ul>" % "".join(items))
        elif first.startswith("> "):
            out.append("<blockquote>%s</blockquote>" % "<br>".join(inline(l[2:] if l.startswith("> ") else l) for l in lines))
        elif first[:3] in ("!! ", "!w ", "!g "):
            cls = {"!! ": "box", "!w ": "box warn", "!g ": "box gold"}[first[:3]]
            body = [first[3:]] + lines[1:]
            inner = []
            para = []
            for l in body:
                if l.startswith("- "):
                    if para:
                        inner.append("<p>%s</p>" % "<br>".join(inline(x) for x in para)); para = []
                    inner.append("<li>%s</li>" % inline(l[2:]))
                else:
                    para.append(l)
            if para:
                inner.append("<p>%s</p>" % "<br>".join(inline(x) for x in para))
            h = "".join(inner)
            h = re.sub(r"((?:<li>.*?</li>)+)", r"<ul>\1</ul>", h)
            out.append('<div class="%s">%s</div>' % (cls, h))
        else:
            out.append("<p>%s</p>" % "<br>".join(inline(l) for l in lines))
    return "\n".join(out)

# ---------------------------------------------------------------- crypto
def norm(s):
    s = unicodedata.normalize("NFD", str(s).upper())
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return re.sub(r"[^A-Z0-9]", "", s)

SALT = None
_cache = {}
def derive(s):
    if s in _cache:
        return _cache[s]
    sb = s.encode("utf-8")
    k = hashlib.sha256(("NR26|" + s + "|" + SALT).encode("utf-8")).digest()
    for _ in range(ITER):
        k = hashlib.sha256(k + sb).digest()
    _cache[s] = k
    return k

def b64(b):
    return base64.b64encode(b).decode("ascii")

def enc(keystr, obj, pad_to=0):
    pt = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    if pad_to and len(pt) < pad_to:
        pt += b" " * (pad_to - len(pt))
    key = derive(keystr)
    salt = os.urandom(8)
    chk = hashlib.sha256(key + salt + b"chk").digest()[:8]
    ct = bytearray(len(pt))
    for i in range(0, len(pt), 32):
        ks = hashlib.sha256(key + salt + (i // 32).to_bytes(4, "big")).digest()
        for j in range(min(32, len(pt) - i)):
            ct[i + j] = pt[i + j] ^ ks[j]
    return {"s": b64(salt), "c": b64(chk), "d": b64(bytes(ct))}

def jlen(obj):
    return len(json.dumps(obj, ensure_ascii=False).encode("utf-8"))

# ---------------------------------------------------------------- build app
CHAPTERS = [
    ("prologo", "Prologo", "all'aperitivo"),
    ("atto1", "Atto 1", "quando arriva il primo"),
    ("atto2", "Atto 2", "quando arriva il secondo"),
    ("atto3", "Atto 3", "quando arriva il dolce"),
    ("finale", "Rivelazione", "solo dopo il voto"),
]

def build_data():
    global SALT
    SALT = os.urandom(12).hex()
    code = {c: norm(C.CODES[c]) for c in C.ORDER}
    pw = {k: norm(v) for k, v in C.PASSWORDS.items()}

    # schede base
    base = {c: {"id": c, "name": C.NAMES[c], "tagline": C.TAGLINES[c], "html": md(C.BASE[c])} for c in C.ORDER}
    mx = max(jlen(o) for o in base.values()) + 16
    chars = [enc(code[c], base[c], mx) for c in C.ORDER]
    random.shuffle(chars)

    shared = {
        "prologo": {"title": "Prologo", "html": md(C.PROLOGO_SHARED)},
        "atto1": {"title": "Atto 1. La cantina", "html": md(C.ATTO1_SHARED)},
        "atto2": {"title": "Atto 2. Dieci anni dopo", "html": md(C.ATTO2_SHARED)},
        "atto3": {"title": "Atto 3. Prima di mezzanotte", "html": md(C.ATTO3_SHARED)},
        "finale": {"title": "Rivelazione", "html": md(C.FINALE_SHARED), "reveal": md(C.FINALE_REVEAL)},
    }
    chapters = []
    for cid, title, when in CHAPTERS:
        ch = {"id": cid, "title": title, "when": when, "shared": enc(pw[cid], shared[cid]), "priv": None}
        if cid in C.PRIV:
            objs = {c: {"who": c, "title": "%s, parte privata" % title, "html": md(C.PRIV[cid][c])} for c in C.ORDER}
            mx = max(jlen(o) for o in objs.values()) + 16
            lst = [enc(pw[cid] + "|" + code[c], objs[c], mx) for c in C.ORDER]
            random.shuffle(lst)
            ch["priv"] = lst
        chapters.append(ch)
    idx = {cid: i for i, (cid, _, _) in enumerate(CHAPTERS)}

    rep = []
    for k, r in C.REPERTI.items():
        rc = norm(C.REPERTI_CODES[k])
        rep.append({"h": hashlib.sha256(("REP|" + rc).encode()).hexdigest()[:16], "ch": idx[r["atto"]],
                    "blob": enc(pw[r["atto"]] + "|" + rc, {"title": r["title"], "html": md(r["html"])})})
    random.shuffle(rep)
    pin = {"blob": enc(pw["atto3"] + "|" + norm(C.PIN), {"html": md(C.PHONE)})}

    return {
        "title": C.TITLE, "subtitle": C.SUBTITLE, "salt": SALT, "iter": ITER,
        "rules": md(C.RULES), "howto": md(C.HOWTO),
        "chars": chars, "chapters": chapters, "rep": rep, "pin": pin,
    }

def build_app():
    data = build_data()
    tpl = open(os.path.join(HERE, "app_template.html"), encoding="utf-8").read()
    js = "window.NR_DATA = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";"
    out = tpl.replace("/*__DATA__*/", js)
    os.makedirs(OUT, exist_ok=True)
    with open(APP_OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    return APP_OUT

# ---------------------------------------------------------------- spoiler check
SPOILER_WORDS = ["Ludo", "Sasha", "Moretti", "Bitcoin", "cantina", "capsula", "speck", "BaitBot", "Torta della Nonna",
                 "Neve a dicembre", "ferro da stiro", "Fondo", "palo santo", "colpevole: ", "SEI TU", "TORMENTA",
                 "VALANGA", "SCHELETRI", "MEZZANOTTE", "DISGELO", "301216", "LARICE", "PIUMINO"]
def spoiler_check(path):
    txt = open(path, encoding="utf-8").read()
    txt = re.sub(r"[A-Za-z0-9+/=]{60,}", "", txt)   # blocchi cifrati: lettere casuali, possono formare una parola per caso
    hits = [w for w in SPOILER_WORDS if w.lower() in txt.lower()]
    return hits

# ---------------------------------------------------------------- stampe + pdf
def build_print(pdf=True):
    order = list(C.ORDER)
    random.shuffle(order)                 # ordine delle pagine personaggio casuale
    C.ORDER_PRINT = order
    saved = C.ORDER
    C.ORDER = order
    try:
        doc, n = stampe.build()
    finally:
        C.ORDER = saved
    with open(PRINT_HTML, "w", encoding="utf-8") as f:
        f.write(doc)
    if not pdf:
        return n, None
    return n, stampa_pdf(PRINT_HTML, PDF_OUT)

if __name__ == "__main__":
    app = build_app()
    print("App:", app, os.path.getsize(app), "byte")
    hits = spoiler_check(app)
    print("Parole sensibili in chiaro nell'app:", hits if hits else "nessuna")
    n, pdf = build_print(pdf="--no-pdf" not in sys.argv)
    print("Stampe:", n, "pagine HTML", "| PDF:", pdf)
    if "--no-pdf" not in sys.argv:
        import stampe_carta
        tot, ln, _ = stampe_carta.build_all()
        print("Versione carta:", stampe_carta.CARTA_PDF, tot, "pagine")
