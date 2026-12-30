"""Builds index.html and thanks/index.html from shop.json.

Run from the repo root:  python3 tools/build_site.py
Download links for the books are NOT kept in this repo. They live only in the
payment links' return addresses, so nobody can find them by browsing GitHub.
"""
import html, json, pathlib
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "shop.json").read_text(encoding="utf-8"))
if S.get("gateway") and S.get("gateways"):
    _g = S["gateways"][S["gateway"]]
    S["buy_links"] = dict(_g["links"])
    PAY_METHODS = _g["methods"]
else:
    PAY_METHODS = "online banking (FPX)"
E = S["editions"]
ORDER = ["imaan", "raeed"]
IG = S["instagram"]
EMAIL = S["email"]
esc = lambda t: html.escape(t, quote=True)


def fill(text, ed):
    e = E[ed]
    return (text.replace("{Name}", e["name"]).replace("{he}", e["he"])
            .replace("{his}", e["his"]).replace("{him}", e["him"]))


def notice():
    if not S.get("pay_notice"):
        return ""
    wa = S.get("whatsapp")
    walink = (f'<a href="https://wa.me/{wa}?text=' + quote("Salam, I'd like to buy the Imaan & Raeed Stories ebook: ") +
              f'">WhatsApp us</a> or ') if wa else ""
    return (f'<p class="pay-note">⚠️ Online payment is down for now. To buy, {walink}message '
            f'<a href="https://instagram.com/{S["instagram"]}">@{S["instagram"]}</a> on Instagram, and we’ll sort it out for you.</p>')

def buy(pid, label):
    link = S["buy_links"].get(pid, "").strip()
    if link and S.get("shop_open", False):
        return f'<a class="btn" href="{esc(link)}">{label}</a>'
    return '<span class="btn soon" aria-disabled="true">Coming soon</span>'


def products():
    """Public product list for the thank-you page (titles and covers only)."""
    out = {}
    for ed in ORDER:
        for b in S["books"]:
            out[f"{ed}-{b['number']}"] = {"edition": ed, "titles": [b["title"][ed]], "covers": [f"{ed}-{b['number']}"]}
        out[f"{ed}-set"] = {"edition": ed, "titles": [b["title"][ed] for b in S["books"]],
                            "covers": [f"{ed}-{b['number']}" for b in S["books"]]}
    return out


WAVE = ('<svg class="hero-wave" viewBox="0 0 1440 64" preserveAspectRatio="none" aria-hidden="true">'
        '<path d="M0 34 C 317 66, 691 4, 1037 28 S 1368 44, 1440 22 L1440 64 L0 64 Z" fill="#fff"/></svg>')

PICK_SCRIPT = """<script>
(function () {
  var ok = { imaan: 1, raeed: 1 }, ed = "imaan";
  try {
    var h = location.hash.slice(1);
    if (ok[h]) ed = h; else { var s = localStorage.getItem("edition"); if (ok[s]) ed = s; }
  } catch (e) {}
  document.body.setAttribute("data-edition", ed);
})();
</script>"""

TOGGLE_SCRIPT = """<script>
(function () {
  var btns = document.querySelectorAll("[data-pick]");
  function show(ed, save) {
    document.body.setAttribute("data-edition", ed);
    btns.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-pick") === ed ? "true" : "false"); });
    if (save) {
      try { localStorage.setItem("edition", ed); } catch (e) {}
      try { history.replaceState(null, "", "#" + ed); } catch (e) {}
    }
  }
  btns.forEach(function (b) { b.addEventListener("click", function () { show(b.getAttribute("data-pick"), true); }); });
  show(document.body.getAttribute("data-edition"), false);
})();
</script>"""


def head(title, desc, rel, extra=""):
    url = S["site_url"]
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="Imaan &amp; Raeed Stories">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{url}assets/og.jpg">
<meta property="og:url" content="{url}">
<meta name="theme-color" content="#1D2B4F">
<link rel="icon" href="{rel}assets/favicon.png">
<link rel="apple-touch-icon" href="{rel}assets/apple-touch-icon.png">
<link rel="preload" href="{rel}assets/fonts/fredoka-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{rel}assets/fonts/andika-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{rel}assets/style.css">
{extra}</head>"""


def header(rel):
    B = S["business"]
    return f"""<div class="company-bar"><div class="wrap">{esc(B['name'])} <span class="nw">(SSM: {esc(B['reg_no'])})</span></div></div>
<header class="top"><div class="wrap">
  <a class="brand" href="{rel or './'}"><img src="{rel}assets/logo.png" alt="" width="52" height="52">Imaan &amp; Raeed Stories</a>
  <a class="top-link" href="https://instagram.com/{IG}">Instagram</a>
</div></header>"""


def footer(rel):
    B = S["business"]
    wa = S.get("whatsapp", "")
    wa_txt = f"+{wa[:2]} {wa[2:4]}-{wa[4:7]} {wa[7:]}" if wa else ""
    pol = "".join(f'<a href="{rel}policies/{slug}/">{name}</a>' for slug, name in POLICY_LINKS)
    return f"""<footer class="foot"><div class="wrap">
  <img src="{rel}assets/logo.png" alt="" width="56" height="56">
  <div class="foot-text">
  <p><b>{esc(B['name'])}</b><br>SSM: <span class="nw">{esc(B['reg_no'])}</span><br>{esc(B['address'])}</p>
  <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a><br>{f'WhatsApp <a href="https://wa.me/{wa}">{wa_txt}</a><br>' if wa else ''}Instagram <a href="https://instagram.com/{IG}">@{IG}</a></p>
  <p class="foot-links">{pol}</p>
  <p class="foot-small">Stories by {esc(S['author'])}. Text &copy; 2026 {esc(S['author'])}. All rights reserved.</p>
  </div>
</div></footer>"""


POLICY_LINKS = [("terms", "Terms of Sale"), ("refund", "Refund Policy"), ("delivery", "Delivery Policy"), ("privacy", "Privacy Policy")]


def policy_page(slug, title, body):
    B = S["business"]
    rel = "../../"
    return f"""{head(title + ': Imaan & Raeed Stories', title + ' for Imaan & Raeed Stories ebooks.', rel)}
<body data-edition="imaan">
{header(rel)}
<main class="policy"><div class="wrap">
<p class="policy-back"><a href="{rel}">&larr; Back to the shop</a></p>
<h1>{esc(title)}</h1>
<p class="policy-meta">{esc(B['name'])} ({esc(B['reg_no'])}) · Last updated 24 December 2026</p>
{body}
</div></main>
{footer(rel)}
</body>
</html>
"""


def index():
    ps, pset = S["price_single"], S["price_set"]
    separate = f"{float(ps) * len(S['books']):.2f}"
    fans = "".join(
        f'<div class="fan ed-{ed}" aria-hidden="true">'
        + "".join(f'<img src="assets/covers/{ed}-{n}.jpg" alt="" width="600" height="800">' for n in (2, 1, 3))
        + "</div>" for ed in ORDER)
    books = []
    for ed in ORDER:
        for b in S["books"]:
            pid = f"{ed}-{b['number']}"
            t = b["title"][ed]
            books.append(f"""<article class="book ed-{ed}" id="{pid}">
  <div class="book-cover"><img src="assets/covers/{pid}.jpg" alt="Cover of {esc(t)}" width="600" height="800" loading="lazy"></div>
  <div>
    <span class="book-num">Book {b['number']}</span>
    <h3>{esc(t)}</h3>
    <p class="blurb">{esc(fill(b['blurb'], ed))}</p>
    <div class="dua">
      <p class="dua-label">{esc(b['dua_label'])}</p>
      <p class="dua-ar" lang="ar" dir="rtl">{b['dua_ar']}</p>
      <p class="dua-tr">{esc(b['dua_tr'])}</p>
      <p class="dua-en">{esc(b['dua_en'])}</p>
    </div>
    <div class="buy-row"><span class="price">RM{ps}</span><span class="price-note">Ebook download<br>PDF and EPUB</span>{buy(pid, 'Buy the ebook')}</div>{notice()}
  </div>
</article>""")
    sets = []
    for ed in ORDER:
        n = E[ed]["name"]
        covers = "".join(f'<img src="assets/covers/{ed}-{b["number"]}.jpg" alt="" width="600" height="800" loading="lazy">' for b in S["books"])
        sets.append(f"""<div class="set ed-{ed}" id="{ed}-set">
  <div class="set-covers" aria-hidden="true">{covers}</div>
  <div>
    <h3>All three {n} ebooks</h3>
    <p>The whole starting-school set: Big First Day, At the Canteen and Needs the Toilet, for RM{pset} instead of RM{separate}. Three ebook downloads, no printed books.</p>
    <div class="buy-row"><span class="price">RM{pset}</span>{buy(f'{ed}-set', 'Buy all three ebooks')}</div>{notice()}
  </div>
</div>""")
    U = S.get("upcoming")
    soon = ""
    if U:
        cards = []
        for ed in ORDER:
            for b in U["books"]:
                t = b["title"][ed]
                cards.append(f"""<article class="soon-book ed-{ed}">
  <img src="assets/covers/{ed}-{b['number']}.jpg" alt="Cover of {esc(t)}" width="600" height="800" loading="lazy">
  <span class="book-num">Book {b['number']}</span>
  <h3>{esc(t)}</h3>
  <p>{esc(fill(b['blurb'], ed))}</p>
  <p class="soon-dua">{esc(b['dua_label'])}</p>
</article>""")
        intros = "".join(f'<p class="section-intro ed-{ed}">{esc(fill(U["intro"], ed))}</p>' for ed in ORDER)
        soon = f"""
<section class="section soon" id="coming-soon"><div class="wrap">
  <h2>{esc(U['title'])}</h2>
  {intros}
  <p class="soon-when">{esc(U['when'])}. Not on sale yet.</p>
  <div class="soon-books">
{chr(10).join(cards)}
  </div>
  <p class="soon-follow">Want to know when they’re out? Follow <a href="https://instagram.com/{IG}">@{IG}</a> on Instagram or <a href="https://wa.me/{S['whatsapp']}?text={quote('Assalamualaikum, please tell me when the Ramadan & Raya books are out.')}">WhatsApp us</a>.</p>
</div></section>
"""
    desc = "Read-along Islamic picture ebooks for young children. Each story follows one everyday moment and teaches one du’a. Ebooks only: a PDF and EPUB download, paid by online banking."
    return f"""{head('Imaan & Raeed Stories: read-along picture ebooks for young children', desc, '')}
<body data-edition="imaan">
{PICK_SCRIPT}
<a class="visually-hidden" href="#books">Skip to the books</a>
{header('')}
<section class="hero">
  <div class="wrap">
    <div>
      <h1>Read-along stories for young children</h1>
      <p class="lede">Islamic picture ebooks for parents to read with their child. Each story follows one everyday moment, teaches one du’a, and ends with questions to talk about together.</p>
      <p class="ebook-note"><b>Ebooks only.</b> You download each book and read it on a phone, tablet or computer. There are no printed books yet, and nothing is sent by post.</p>
      <div class="picker" role="group" aria-labelledby="pick-q">
        <p class="picker-q" id="pick-q">Choose your child’s edition</p>
        <div class="picker-btns">
          <button type="button" data-pick="imaan" aria-pressed="true">Imaan<small>for girls</small></button>
          <button type="button" data-pick="raeed" aria-pressed="false">Raeed<small>for boys</small></button>
        </div>
        <p class="picker-note">Both editions tell the same stories. Only the main character and their friends change.</p>
      </div>
    </div>
    {fans}
  </div>
  {WAVE}
</section>

<section class="section" id="books"><div class="wrap">
  <h2>First set: starting school</h2>
  <p class="section-intro">Three stories for children who are new to school. Each ebook has 19 full-colour pages, and you get both a PDF and an EPUB of every book you buy.</p>
  <div class="books">
{chr(10).join(books)}
  </div>
{chr(10).join(sets)}
</div></section>
{soon}
<section class="section get"><div class="wrap">
  <h2>What you get</h2>
  <ul class="get-list">
    <li><b>Ebooks, not printed books</b>Each book is a download: a PDF that opens on any phone, tablet or computer, and an EPUB for Apple Books and Google Play Books. Nothing is posted to you.</li>
    <li><b>Made to read aloud</b>Short pages for a parent to read while your child follows the pictures.</li>
    <li><b>A page for talking together</b>Every book ends with three questions to ask your child, and the du’a in Arabic, transliteration and meaning.</li>
    <li><b>Reading on Kindle</b>Send the PDF to your Kindle. The EPUB is made for Apple Books and Google Play Books, and doesn’t display properly on Kindle.</li>
  </ul>
</div></section>

<section class="section"><div class="wrap">
  <h2>How buying works</h2>
  <ol class="steps">
    <li><b>Tap Buy</b>Pay on a secure payment page with {PAY_METHODS}.</li>
    <li><b>Get your download page</b>After paying, you go straight to the page with your book. Bookmark it to download again later.</li>
    <li><b>Read together</b>Download the PDF or EPUB, open it on your phone or tablet, and read it with your child.</li>
  </ol>
</div></section>

<section class="section help"><div class="wrap">
  <h2>Help</h2>
  <div class="help-grid">
    <div><h3>Didn’t get your book?</h3>
      <p>If the download page didn’t open after you paid, send your payment receipt to <a href="https://instagram.com/{IG}">@{IG}</a> on Instagram or to <a href="mailto:{EMAIL}">{EMAIL}</a>, and we’ll send your book.</p></div>
    <div><h3>File won’t open?</h3>
      <p>Try the PDF first: it opens on every device. If it still won’t open, message us and we’ll help.</p></div>
    <div><h3>Refunds</h3>
      <p>These are digital books, so we can’t take them back once downloaded. If you bought the wrong edition, message us and we’ll swap it. <a href="policies/refund/">Read the refund policy</a>.</p></div>
    <div><h3>Is there a printed book?</h3>
      <p>Not yet. For now these are ebooks only, so there is nothing to post. Follow <a href="https://instagram.com/{IG}">@{IG}</a> to hear if printed books come later.</p></div>
    <div><h3>Your details</h3>
      <p>Your payment goes through a secure payment gateway. We only use the details from your payment to help with your order.</p></div>
  </div>
</div></section>
<section class="section company" id="company"><div class="wrap">
  <h2>Company info</h2>
  <dl class="company-info">
    <dt>Registered business name</dt><dd>{esc(S['business']['name'])}</dd>
    <dt>SSM registration number</dt><dd>{esc(S['business']['reg_no'])}</dd>
    <dt>Location</dt><dd>{esc(S['business']['address'])}</dd>
    <dt>Contact</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a>{f' · WhatsApp <a href="https://wa.me/' + S['whatsapp'] + '">+' + S['whatsapp'][:2] + ' ' + S['whatsapp'][2:4] + '-' + S['whatsapp'][4:7] + ' ' + S['whatsapp'][7:] + '</a>' if S.get('whatsapp') else ''}</dd>
  </dl>
  <p class="company-pol"><a href="policies/terms/">Terms of Sale</a> · <a href="policies/refund/">Refund Policy</a> · <a href="policies/delivery/">Delivery Policy</a> · <a href="policies/privacy/">Privacy Policy</a></p>
</div></section>

{footer('')}
{TOGGLE_SCRIPT}
</body>
</html>
"""


THANKS_SCRIPT = """<script>
(function () {
  var P = __PRODUCTS__;
  var IG = "__IG__", EMAIL = "__EMAIL__";
  var href = location.href;
  function grab(name) { var m = href.match(new RegExp("[?&#]" + name + "=([^&#?]*)")); return m ? decodeURIComponent(m[1]) : ""; }
  var pid = grab("p"), keys = grab("k").split("~").filter(function (k) { return /^[A-Za-z0-9_-]{20,}$/.test(k); });
  var status = grab("status_id");
  var prod = P[pid];
  var app = document.getElementById("app");
  if (prod) document.body.setAttribute("data-edition", prod.edition);
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
  function helpLine() {
    var p = el("p", "ty-help");
    p.innerHTML = 'Something not working? Message <a href="https://instagram.com/' + IG + '">@' + IG + '</a> on Instagram or email <a href="mailto:' + EMAIL + '">' + EMAIL + '</a>.';
    return p;
  }
  if (status === "3") {
    app.appendChild(el("h1", "", "Your payment didn’t go through"));
    app.appendChild(el("p", "lede", "No book was bought. You can go back to the shop and try again."));
    var back = el("a", "btn", "Back to the shop"); back.href = "../#" + (prod ? prod.edition : "books");
    var row = el("div", "buy-row"); row.appendChild(back); app.appendChild(row);
    app.appendChild(helpLine());
    return;
  }
  if (!prod || !keys.length || keys.length !== prod.titles.length) {
    app.appendChild(el("h1", "", "Your download appears here after you pay"));
    app.appendChild(el("p", "lede", "If you’ve already paid and landed here without your book, send us your payment receipt and we’ll send it to you."));
    app.appendChild(helpLine());
    var shop = el("a", "btn", "Go to the shop"); shop.href = "../";
    var r2 = el("div", "buy-row"); r2.appendChild(shop); app.appendChild(r2);
    return;
  }
  var many = prod.titles.length > 1;
  app.appendChild(el("h1", "", many ? "Your books are ready" : "Your book is ready"));
  app.appendChild(el("p", "lede", "JazakAllahu khairan! Tap the button to open your download folder, then download the file you need."));
  var fol = el("p", "ty-help");
  fol.innerHTML = 'Thank you for supporting Imaan &amp; Raeed Stories. Follow <a href="https://instagram.com/' + IG + '">@' + IG + '</a> on Instagram to be the first to hear about our next series.';
  app.appendChild(fol);
  if (status === "2") app.appendChild(el("p", "ty-save", "Your bank is still confirming the payment, but you can download now."));
  var list = el("div", "ty-books");
  prod.titles.forEach(function (t, i) {
    var card = el("div", "ty-book");
    var img = el("img"); img.src = "../assets/covers/" + prod.covers[i] + ".jpg"; img.alt = ""; img.width = 84; img.height = 112;
    var box = el("div"); box.appendChild(el("h2", "", t));
    var a = el("a", "btn", "Open download folder");
    a.href = "https://drive.google.com/drive/folders/" + keys[i]; a.target = "_blank"; a.rel = "noopener";
    box.appendChild(a); card.appendChild(img); card.appendChild(box); list.appendChild(card);
  });
  app.appendChild(list);
  var how = el("div", "ty-how");
  how.appendChild(el("h2", "", "Which file should I download?"));
  var ul = el("ul");
  [["PDF: ", "opens on any phone, tablet or computer. Choose this if you’re not sure."],
   ["EPUB: ", "for Apple Books on iPhone and iPad, or Google Play Books on Android."],
   ["Kindle: ", "email the PDF to your Kindle address."],
   ["In the folder, ", "tap a file, then tap the download arrow at the top."]].forEach(function (x) {
    var li = el("li"); li.appendChild(el("b", "", x[0])); li.appendChild(document.createTextNode(x[1])); ul.appendChild(li);
  });
  how.appendChild(ul); app.appendChild(how);
  app.appendChild(el("p", "ty-save", "Bookmark this page or copy its link, so you can download your " + (many ? "books" : "book") + " again later."));
  app.appendChild(helpLine());
})();
</script>"""


def thanks():
    script = (THANKS_SCRIPT.replace("__PRODUCTS__", json.dumps(products(), ensure_ascii=False))
              .replace("__IG__", IG).replace("__EMAIL__", EMAIL))
    return f"""{head('Your download: Imaan & Raeed Stories', 'Your Imaan & Raeed Stories download page.', '../', '<meta name="robots" content="noindex">' + chr(10))}
<body data-edition="imaan">
{header('../')}
<main class="ty"><div class="wrap" id="app" aria-live="polite"></div></main>
{footer('../')}
{script}
<noscript><p class="wrap">Please turn on JavaScript to see your download, or message @{IG} on Instagram.</p></noscript>
</body>
</html>
"""


(ROOT / "index.html").write_text(index(), encoding="utf-8")
(ROOT / "thanks").mkdir(exist_ok=True)
(ROOT / "thanks" / "index.html").write_text(thanks(), encoding="utf-8")
from policies_text import POLICIES
for slug, title, body in POLICIES(S):
    (ROOT / "policies" / slug).mkdir(parents=True, exist_ok=True)
    (ROOT / "policies" / slug / "index.html").write_text(policy_page(slug, title, body), encoding="utf-8")
print("Built index.html, thanks/index.html and", len(POLICIES(S)), "policy pages")
