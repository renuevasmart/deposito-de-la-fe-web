import html, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
O = "https://eldepositodelafe.com"
e = html.escape

NAV = [("index.html", "Inicio"), ("libros-catolicos-gratis.html", "Libros católicos"),
       ("donaciones.html", "Donaciones"), ("quienes-somos.html", "Quienes somos"),
       ("contacto.html", "Contacto"), (O + "/noticias-y-articulos/", "Noticias y Artículos")]

ICONS = {
 "youtube": '<svg class="ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>',
 "telegram": '<svg class="ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/></svg>',
 "x": '<svg class="ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>',
 "instagram": '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none"/></svg>',
 "facebook": '<svg class="ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/></svg>',
 "tiktok": '<svg class="ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg>',
 "playbooks": '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M5 3.5h12.5a1.5 1.5 0 0 1 1.5 1.5v15H6.5A1.5 1.5 0 0 1 5 18.5z"/><path d="M5 18.5A1.5 1.5 0 0 1 6.5 17H19"/></svg>',
}
SOC = [("youtube", "YouTube", "https://www.youtube.com/@eldepositodelafe"),
       ("telegram", "Telegram", "https://t.me/eldepositodelafe"),
       ("x", "X", "https://x.com/depositodelafe"),
       ("instagram", "Instagram", "https://instagram.com/eldepositodelafe"),
       ("facebook", "Facebook", "https://facebook.com/eldepositodelafe"),
       ("tiktok", "TikTok", "https://www.tiktok.com/@eldepositodelafe")]
PLAYBOOKS_URL = ""   # pendiente: el cliente no ha dado el enlace
if PLAYBOOKS_URL: SOC.append(("playbooks", "Playbooks", PLAYBOOKS_URL))

def soc_mini():
    return "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}">{ICONS[k]}</a>' for k, n, u in SOC)
def soc_big():
    return '<div class="soc">' + "".join(f'<a class="reveal" href="{u}" target="_blank" rel="noopener">{ICONS[k]}<span>{n}</span></a>' for k, n, u in SOC) + '</div>'

COVERS = sorted(f for f in os.listdir("assets/libros"))

def page(fname, title, desc, body, active):
    nav = ""
    for href, label in NAV:
        ext = href.startswith("http")
        cur = ' aria-current="page"' if href == active else ""
        extra = ' target="_blank" rel="noopener"' if ext else ""
        nav += f'<a href="{href}"{cur}{extra}>{label}</a>'
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="assets/canal.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Lora:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<div class="topbar"><div class="wrap soc-mini">{soc_mini()}</div></div>
<div class="banner"><a href="index.html"><img src="assets/banner-canal.jpg" alt="El Depósito de la Fé" width="1707" height="282"></a></div>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="index.html" aria-label="El Depósito de la Fe, inicio"><img src="assets/el-deposito-de-la-fe-marca-de-agua.png" alt="El Depósito de la Fe" width="52" height="52"></a>
    <button class="burger" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
    <nav id="menu" class="menu" aria-label="Principal">{nav}</nav>
  </div>
</header>
<main id="contenido">
{body}
</main>
<section class="subscribe" aria-labelledby="sub-t">
  <div class="wrap sub-grid">
    <div><h2 id="sub-t" class="reveal">¿Quieres enterarte de nuestras novedades?</h2><p class="reveal">Suscríbete gratis con tu correo electrónico.</p></div>
    <form class="sub-form reveal" id="sub" novalidate data-endpoint="">
      <label class="sr" for="sub-mail">Correo electrónico</label>
      <input id="sub-mail" name="email" type="email" autocomplete="email" placeholder="tu@correo.com" required>
      <button class="btn btn-gold" type="submit">Suscribirme</button>
      <p class="sub-msg" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>
<footer class="site-footer">
  <div class="wrap foot">
    <img src="assets/el-deposito-de-la-fe-marca-de-agua.png" alt="" width="64" height="64">
    <nav aria-label="Pie">{nav}</nav>
    <div class="soc-mini soc-foot">{soc_mini()}</div>
    <p class="credit">Web diseñada por Renueva Smart</p>
  </div>
</footer>
<script src="assets/main.js"></script>
</body>
</html>
"""

def write(fname, *a):
    open(fname, "w", encoding="utf8").write(page(fname, *a))

# ---------------- HOME ----------------
videos = [
 ("XXN3fNaphVk", "El Peligro del Solo Biblicismo Literalista en la Fe Católica"),
 ("80pJSvUeRP8", "La navidad segúnSan Agustín de Hipona"),
 ("XPByHpjPhqI", "El Mar Rojo Como Figura del Bautismo: Perdón de Pecados Pasados"),
 ("YjqseHMwcQ8", "El Sacrificio Incruento: Objeción Protestante Refutada con el Misal Mismo"),
 ("v-_5aocllWQ", "La Epístola a Diogneto y el Error de la Doble Imputación"),
 ("xzYN7IwzagE", "El Bautismo Adulto y la Gracia Gratuita: Respuesta a Efesios 2"),
 ("VN_vLWkTZBU", "Dante Urbina en debate sobre la Expiación limitada. Reaccionamos!"),
 ("RLae-eGldr8", "San Agustín: Gracia Infusa vs. Imputación Protestante"),
 ("g15oHuQidX4", "La Raíz del Error Protestante: Pecado y Justificación"),
]
vcards = "".join(
 f'<a class="vcard reveal" href="https://www.youtube.com/watch?v={i}" target="_blank" rel="noopener"><span class="thumb"><img loading="lazy" src="https://i.ytimg.com/vi/{i}/mqdefault.jpg" alt="" width="320" height="180"><span class="play" aria-hidden="true"></span></span><span class="vt">{e(t)}</span></a>'
 for i, t in videos)

loop = "".join(f'<img src="assets/libros/{c}" alt="" loading="lazy" width="120" height="160">' for c in COVERS)
hero_video = '<video class="hero-video" autoplay muted loop playsinline preload="metadata" poster="assets/hero-poster.jpg" aria-hidden="true"><source src="assets/hero.mp4" type="video/mp4"></video>' if os.path.exists("assets/hero.mp4") else ""
foto = os.path.exists("assets/leonardo.png")
retrato = '<figure class="retrato reveal"><img src="assets/leonardo.png" alt="Leonardo Abdala" width="800" height="1000"></figure>' if foto else ""
home = f"""
<section class="hero{' has-video' if hero_video else ''}">
  {hero_video}
  <canvas class="motes" aria-hidden="true"></canvas>
  <div class="wrap hero-grid">
    <div class="hero-text">
      <h1 class="display reveal">EL DEPOSITO DE LA FE</h1>
      <p class="lead reveal">El apostolado <strong>EL DEPOSITO DE LA FE</strong> utiliza la apologética católica  y la apologética patrística para enseñar las evidencias bíblicas,  patrísticas, históricas y arqueológicas demostrando que Jesucristo es el fundador de la Iglesia Católica Apostólica Romana.</p>
      <div class="actions reveal"><a class="btn" href="contacto.html">CONTACTO</a><a class="btn btn-ghost" href="donaciones.html">DONAR</a></div>
    </div>
    <figure class="arch reveal"><img src="assets/padres-apostolicos.jpg" alt="Padres de la Iglesia" width="980" height="980"></figure>
  </div>
</section>

<a class="loop" href="libros-catolicos-gratis.html" aria-label="Libros católicos"><div class="loop-track">{loop}{loop}</div></a>

<section class="sec">
  <div class="wrap two">
    <div>
      <h2 class="reveal">¿QUE ES EL DEPOSITO DE LA FE?</h2>
      <p class="reveal">EL DEPOSITO DE LA FE se refiere al conjunto de verdades divinamente reveladas que han sido confiadas a la Iglesia Católica por Dios a través de la Escritura y la Tradición. Estas verdades son la base de la enseñanza de la Iglesia y se consideran infalibles e inmutables, ya que son de origen divino. La Iglesia por medio de su magisterio tiene la responsabilidad de proteger y transmitir este depósito de la fe a lo largo de los siglos, a través de la enseñanza y la predicación de los magisterios, los sacramentos y la vida de los santos. Los medios tecnológicos nos permiten hoy realizar una apologética católica orientada al laico, de manera que pueda comprender de manera sencilla las verdades de la fe católica contenidas en el magisterio de la Iglesia Católica.</p>
    </div>
    <blockquote class="quote reveal">
      <p>“La doctrina de la fe que Dios ha revelado, no ha sido propuesta como un hallazgo filosófico que deba ser perfeccionado por los ingenios humanos, sino entregada a la Esposa de Cristo como un depósito divino, para ser fielmente guardada e infaliblemente declarada. De ahí también que hay que mantener perpetuamente aquél sentido de los sagrados dogmas que una vez declaró la santa madre Iglesia y jamás hay que apartarse de este sentido so pretexto y nombre de una más alta inteligencia.” (D, 1800).</p>
      <cite>(CONCILIO VATICANO I)</cite>
    </blockquote>
  </div>
</section>

<section class="sec sec-tint">
  <div class="wrap">
    <div class="intro reveal"><span class="cross" aria-hidden="true">✠</span><h2>Apologética católica</h2><p>Realizamos una apologética católica en defensa de la doctrina enseñada por iglesia católica mostrando que éstas  son bíblicas, patrísticas y conforman el verdadero evangelio de Cristo</p></div>
    <div class="cards3">
      <article class="card reveal"><h3>Apologética bíblica</h3><p>Hacemos amplio uso de los recursos bíblicos a nuestra disposición para poder defender las doctrinas enseñadas por los primeros cristianos. La iglesia católica estableció el canon de la Biblia y por tanto una buena apologética católica debe incluir desde sus fundamentos la apologética basada en la Biblia.</p></article>
      <article class="card reveal"><h3>Apologética patrística</h3><p>EL DEPOSITO DE LA FE demuestra cómo los padres de la iglesia se confesaban católicos y creían en las doctrinas apostólicas enseñadas por la iglesia católica. La apologética católica que realizamos se enfoca mucho en la utilización de las enseñanzas de los padres de la iglesia y por esa causa la llamamos apologética patrística. Por esto, en las páginas de nuestro sitio web encontrarás respuestas a preguntas como ¿Qué es la apologética patrística?¿Cuál es la importancia de la apologética patrística? etc</p></article>
      <article class="card reveal"><h3>Apologética histórica y arqueológica</h3><p>La apologética católica incluye, por la misma antigüedad de la iglesia, el  abundante uso  de las evidencias históricas y arqueológicas que muestran el desarrollo de la iglesia católica desde el siglo I hasta nuestros días.</p></article>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <h2 class="reveal">Videos Recientes en EL DEPOSITO DE LA FE</h2>
    <div class="vgrid">{vcards}</div>
    <div class="actions reveal"><a class="btn btn-ghost" href="{O}/videos/" target="_blank" rel="noopener">Ver más ...</a><a class="btn" href="https://www.youtube.com/channel/UCBbRKUcvgOkOmIREupLGa-Q/" target="_blank" rel="noopener">Subscribirse</a></div>
  </div>
</section>

<section class="sec sec-dark">
  <canvas class="motes" aria-hidden="true"></canvas>
  <div class="wrap center">
    <h2 class="reveal">Mira los videos con los estudios correspondientes!</h2>
    <p class="reveal">En nuestra galería de videos encontrarás todos los videos del canal acompañados de los estudios por escrito que utilizamos en cada uno de los videos. Encontrarás citas bíblicas, apologética patrística, declaraciones de papas y de diversos concilios.</p>
    <div class="actions reveal"><a class="btn btn-gold" href="{O}/videos/" target="_blank" rel="noopener">Entra a ver la galería!</a></div>
  </div>
</section>

<section class="presenta{'' if foto else ' sin-foto'}">
  <div class="wrap presenta-grid">
    <div class="presenta-txt">
      <p class="eyebrow reveal">Presenta</p>
      <h2 class="reveal">Leonardo Abdala</h2>
      <p class="reveal">El depósito de la fe es un apostolado de evangelización a los protestantes y de instrucción a los católicos, iniciado por el ex predicador bautista Leonardo Abdala.</p>
      <p class="reveal">El camino de conversión de Leonardo Abdala pasó por las etapas del ateísmo durante 21 años, luego otros 21 años en 2 denominaciones protestantes diferentes y cuando estaba estudiando la reforma y su teología se encontró con los padres de la iglesia. Al estudiarlos, encontró que enseñaban las doctrinas católicas y que la iglesia católica no se había corrompido con Constantino por lo cual luego de algunos años de estudiar el tema fue recibido en la iglesia católica en plena comunión él y su familia.</p>
      <p class="reveal">El conocimiento de los padres de la iglesia lo motivó a emprender un viaje de evangelización a los protestantes que desconocen cuales eran las verdaderas doctrinas apostólicas.</p>
      <div class="actions reveal"><a class="btn btn-ghost" href="quienes-somos.html">Quienes somos</a></div>
    </div>
    {retrato}
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <h2 class="reveal">Artículos de EL DEPOSITO DE LAFE</h2>
    <article class="post reveal">
      <img src="assets/padres-de-la-iglesia.jpg" alt="" loading="lazy" width="700" height="445">
      <div>
        <h3><a href="{O}/el-deposito-de-la-fe-y-tradicion-apostolica/" target="_blank" rel="noopener">El depósito de la fe y Tradición Apostólica</a></h3>
        <p class="meta">by administrator | mayo 6, 2023 | Padres Apostólicos | 12 Comments</p>
        <p>Citas bíblicas y de los padres de la iglesia relativos al depósito de la fe y la Tradición Apostólica</p>
        <a class="more" href="{O}/el-deposito-de-la-fe-y-tradicion-apostolica/" target="_blank" rel="noopener">Leer más</a>
      </div>
    </article>
  </div>
</section>

<section class="sec sec-tint">
  <div class="wrap center">
    <h2 class="reveal">Redes sociales</h2>
    {soc_big()}
  </div>
</section>
"""
write("index.html", "El depósito de la fe. Apologética católica y patrística",
      "El apostolado EL DEPOSITO DE LA FE utiliza la apologética católica y la apologética patrística para enseñar las evidencias bíblicas, patrísticas, históricas y arqueológicas.",
      home, "index.html")

# ---------------- LIBROS ----------------
L = "assets/libros/"
def U(p): return p if p.startswith("http") else O + p
books = [
 ("/3d-flip-book/el-magisterio-de-la-iglesia-denzinger/", "21ce3ee02c1150f248cfd80b44a8ffc3.webp", "El Magisterio de la iglesia", "Heinrich Denzinger", None, "Resumen de los cánones de los concilios más importantes de la iglesia católica"),
 ("/3d-flip-book/historia-eclesiastica-de-eusebio-de-cesarea/", "15a785ae077f24ee307c1931ceb5e9e1.webp", "Historia Eclesiástica", "Eusebio de Cesarea", None, "Historia de la iglesia escrita por un obispo Confesor del siglo III-IV Abarca los siglos I al IV"),
 ("/3d-flip-book/catecismo-chileno-sobre-las-doctrinas-protestantes/", "Pasted.jpg", "Catecismo popular sobre el protestantismo y la Iglesia Católica", None, "Año  1858", "Catecismo apologético del episcopado chileno referente a las doctrinas protestantes"),
 ("/3d-flip-book/compendio-de-los-concilios-de-la-iglesia-catolica/", "compendio-de-los-concilios.png", "Compendio de concilios  católicos", "Don Joseph Reig ", "Año 1796", "Compendio de todos los concilios generales, de algunos nacionales y provinciales y de los herejes y herejías que se condenaron en ellos."),
 ("/3d-flip-book/los-papas-siglos-de-cristianismo-tomo-i/", "los-papas-siglos-de-cristianismo-tomo-1.jpg", "Los Papas – Siglos de cristianismo Tomo I", "Presbítero Don Hilario Blanco", "Año 1857", "Historia de los papas desde Pedro en adelante. Tomo I"),
 ("/3d-flip-book/los-papas-siglos-de-cristianismo-tomo-i/", "los-papas-siglos-de-cristianismo-tomo-2.jpg", "Los Papas – Siglos de cristianismo Tomo II", "Presbítero Don Hilario Blanco", "Año 1857", "Historia de los papas desde Pedro en adelante. Tomo II"),
 ("/3d-flip-book/la-inmutabilidad-de-la-tradicion-cardenal-billot/", "la-inmutabilidad-de-la-tradicion-contra-la-moderna-herejia-evolucionista.jpg", "La inmutabilidad de la Tradición contra la moderna herejía evolucionista", None, "Año  1929", "Concilio Vaticano I: Debe mantenerse perpetuamente el significado de los sagrados dogmas que por única vez y para siempre declaró la Santa Madre Iglesia, y jamás hay que apartarse de ese sentido"),
 ("/3d-flip-book/lutero-y-el-luteranismo-tomo-1/", "Lutero-y-luteranismo-tomo-1.png", "Lutero y el luteranismo TOMO 1", "Enrique Denifle", "Año 1920", "Pensamiento, creencias, frases de Martín Lutero que influenciaron el luteranismo y el  protestantismo en general"),
 ("/3d-flip-book/lutero-y-el-luteranismo-tomo-2/", "Lutero-y-luteranismo-tomo-2.png", "Lutero y el luteranismo TOMO 2", "Enrique Denifle", "Año 1920", "Pensamiento, creencias, frases de Martín Lutero que influenciaron el luteranismo y el  protestantismo en general"),
 ("/3d-flip-book/virgen-maria-concilios-ecumenicos/", "la-virgen-en-los-concilios-ecumenicos.jpg", "La Virgen María en los concilios ecuménicos", "Reverendo Juan Castrillo", "Año 1964", "Referencias a la Vírgen María a lo largo de los concilios ecuménicos de la Iglesia Católica"),
 ("/3d-flip-book/quienes-son-los-testigos-de-jehova-parte-1/", "Quienes-son-los-testigos-de-Jehova-Pedro-Sembrador-Parte-1-pdf-1.jpg", "¿Quienes son los Testigos de Jehová? Parte 1", "Pedro Sembrador", "Año 1974", "Un estudio sobre esta secta y sus doctrinas refutadas"),
 ("/3d-flip-book/quienes-son-los-testigos-de-jehova-parte-2/", "Quienes-son-los-Testigos-de-Jehova-Pedro-Sembrador-Parte-2-pdf-214x300-1.jpg", "¿Quienes son los Testigos de Jehová? Parte 2", "Pedro Sembrador", "Año 1974", "Un estudio sobre esta secta y sus doctrinas refutadas"),
 ("/3d-flip-book/quienes-son-los-testigos-de-jehova-parte-3/", "Quienes-son-los-Testigos-de-Jehova-Pedro-Sembrador-Parte-3-pdf-1.jpg", "¿Quienes son los Testigos de Jehová? Parte 3", "Pedro Sembrador", "Año 1974", "Un estudio sobre esta secta y sus doctrinas refutadas"),
 ("/3d-flip-book/heroes-del-cristianismo/", "heroes-del-cristianismo-iluminada.jpg", "Héroes del cristianismo", None, "Año 1901", "SANTOS Y FIESTAS PRINCIPALES QUE VENERA LA IGLESIA"),
 ("/3d-flip-book/las-flores-de-la-vida-y-la-reina-de-las-flores/", "Captura.jpg", "LAS FLORES DE LA VIDA Y LA REINA DE LAS FLORES ", None, "Año 1868", "LAS FLORES DE LA VIDA Y LA REINA DE LAS FLORES"),
 ("/3d-flip-book/biblia-de-estudio-straubinger-biblia-platense/", "straubinger.png", "Biblia Straubinger (Biblia Platense)", None, None, "Biblia de estudio Straubinger con comentarios muy recomendados"),
 ("/3d-flip-book/san-jeronimo-varones-ilustres/", "44Captura.png", "San Jerónimo. Hombres Ilustres. ", None, "Siglo IV", "Primer manual de patrología de la Iglesia Católica"),
]
def bcard(b, i):
    href, img, t, au, yr, d = b
    meta = "".join(f'<span class="bm">{e(x)}</span>' for x in (au, yr) if x)
    return f'<a class="book reveal" href="{U(href)}" target="_blank" rel="noopener"><span class="cover"><img loading="lazy" src="{L}{img}" alt=""></span><span class="bt">{e(t)}</span>{meta}<span class="bd">{e(d)}</span></a>'
bgrid = "".join(bcard(b, i) for i, b in enumerate(books))

def li(href, t): return f'<li><a href="{U(href)}" target="_blank" rel="noopener">{e(t)}</a></li>'
rec = f"""
<div class="reclist reveal">
 <div><h4>Magisterio de la Iglesia</h4><h5>Catecismos</h5><ul>{li("/wp-content/uploads/2023/05/catecismo-contra-los-protestantes-1850-episcopado-chileno.pdf","Catecismo Chileno sobre doctrinas protestantes")}</ul>
 <h5>Concilios</h5><ul>{li("/wp-content/uploads/2023/05/credos-denzinger_1963.pdf","El Magisterio de la Iglesia Denzinger")}{li("/3d-flip-book/compendio-de-los-concilios-de-la-iglesia-catolica/","Compendio de Concilios de la Iglesia Católica")}{li("/3d-flip-book/la-inmutabilidad-de-la-tradicion-cardenal-billot/","La inmutabilidad de la tradición")}</ul></div>
 <div><h4>Patrística y patrología</h4><ul>{li("/wp-content/uploads/2023/05/Patrologia-Quasten-tomo-I.pdf","Patrología Quasten I")}</ul>
 <h4>Historia de la Iglesia</h4><ul>{li("/wp-content/uploads/2023/05/EUSEBIO-de-Cesarea-Historia-Eclesiastica.pdf","Historia Eclesiástica Eusebio de Cesarea")}{li("/3d-flip-book/los-papas-siglos-de-cristianismo-tomo-i/","Historia de los Papas Tomo I")}{li("/3d-flip-book/los-papas-siglos-de-cristianismo-tomo-ii/","Historia de los Papas Tomo II")}</ul></div>
 <div><h4>Protestantismo</h4><ul>{li("/3d-flip-book/lutero-y-el-luteranismo-tomo-1/","Lutero y el Luteranismo Tomo 1")}{li("/3d-flip-book/lutero-y-el-luteranismo-tomo-2/","Lutero y el Luteranismo Tomo 2")}{li("/3d-flip-book/quienes-son-los-testigos-de-jehova-parte-1/","¿Quiénes son los Testigos de Jehová? Parte 1")}{li("/3d-flip-book/quienes-son-los-testigos-de-jehova-parte-2/","¿Quiénes son los Testigos de Jehová? Parte 2")}{li("/3d-flip-book/quienes-son-los-testigos-de-jehova-parte-3/","¿Quiénes son los Testigos de Jehová? Parte 3")}</ul>
 <h4>Santos y Mártires</h4><ul>{li("/3d-flip-book-category/santos-y-martires/","Santos y Mártires")}{li("/3d-flip-book/heroes-del-cristianismo/","Héroes del cristianismo")}</ul></div>
</div>"""

libros = f"""
<section class="page-hero" style="--bg:url(assets/library-01-2.jpg)">
  <div class="wrap">
    <h1 class="display reveal">Catálogo De Libros<br>Católicos</h1>
    <p class="lead reveal">Todos los libros recibieron OCR para transformar las imágenes en texto que pueda ser copiado en estudios. Esto requiere software con costos de licenciamiento y demanda mucho tiempo. Esperamos le encuentres buen uso a estos libros</p>
    <div class="actions reveal"><a class="btn btn-gold" href="donaciones.html">Donaciones</a></div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <h2 class="reveal">Propósito de esta sección</h2>
    <div class="cols2">
      <p class="reveal">Con el catálogo de libros católicos gratis ponemos a disposición del lector, una serie de libros de gran bendición. La mayoría de ellos  ya no están disponibles para la venta y solo se consigue su versión digital. Estos libros abordan la temática del magisterio de la iglesia, los padres de la iglesia, herejías antiguas y actuales, etc.</p>
      <p class="reveal">Aquí podrán encontrar el material de estudio necesario para formarse sólidamente en patrística, conocer cuales eran las problemáticas enfrentadas por la iglesia católica desde el siglo I hasta el presente. Si crees que algun libro es de ayuda para tí, compra la versión en papel y así apoyarás al autor del libro</p>
    </div>
    <div class="cards4">
      <article class="card reveal"><h3>Historia de la iglesia</h3><p>Publicaremos libros sobre historia de la iglesia que enriquecerán enormemente tu conocimiento y capacidad de discernimiento espiritual</p></article>
      <article class="card reveal"><h3>Patrística y patrología</h3><p>Te presentamos libros sobre las vidas y los escritos de los primeros cristianos y santos católicos</p></article>
      <article class="card reveal"><h3>Magisterio de la iglesia</h3><p>Te mostramos qué libros son adecuados para entender y profundizar en las verdades bimilenialmente enseñadas por la iglesia católica</p></article>
      <article class="card reveal"><h3>Libros de Apologética</h3><p>Los libros de apologética son necesarios para una sólida formación religiosa, especialmente en estos tiempos donde la diversidad religiosa y el relativismo atacan los fundamentos de la fe de la Iglesia de Jesucristo</p></article>
    </div>
  </div>
</section>
<section class="sec sec-tint">
  <div class="wrap esword">
    <div>
      <h2 class="reveal">Complementos católicos para Esword</h2>
      <h3 class="reveal">Esword</h3>
      <p class="reveal">Software de estudio bíblico (protestante) que permite, Link de descarga del sitio web original</p>
      <p class="reveal"><a class="ulink" href="https://www.e-sword.net/downloads.html" target="_blank" rel="noopener">https://www.e-sword.net/downloads.html</a></p>
      <h3 class="reveal">Complementos católicos</h3>
      <p class="reveal">Pack de Biblias, diccionarios y comentarios católicos que se pueden usar en Esword</p>
      <div class="actions reveal"><a class="btn" href="{O}/wp-content/uploads/2025/04/BIBLIOTECA%20CAT%C3%93LICA%20E-SWORD%20-%20PACK%202020.12.09.exe.zip">Complementos católicos para esword</a></div>
    </div>
    <img class="reveal" src="assets/esword.png" alt="" loading="lazy" width="560">
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <h2 class="reveal">Libros recomendados</h2>
    <p class="reveal">Estos libros son utilizados por el apostolado “El depósito de la fe” en forma regular. </p>
    {rec}
    <div class="bgrid">{bgrid}</div>
  </div>
</section>
"""
# "Libros de estudio" heading appears before the cards in the source; insert it
libros = libros.replace('<div class="bgrid">', '<h3 class="reveal subh">Libros de estudio</h3><p class="reveal">Libros fundamentales para comprender la historia de la iglesia católica</p><div class="bgrid">', 1)
write("libros-catolicos-gratis.html", "Catálogo de libros católicos | El depósito de la fe",
      "Catálogo de libros católicos gratis: magisterio, patrística, historia de la Iglesia y apologética.", libros, "libros-catolicos-gratis.html")

# ---------------- DONACIONES ----------------
don = f"""
<section class="page-hero plain">
  <div class="wrap narrow">
    <h1 class="display reveal">Donaciones</h1>
    <blockquote class="verse reveal"><p>Si nosotros hemos sembrado entre vosotros lo espiritual, ¿será extraño que cosechemos lo material?</p><cite>1° Corintios 9:11</cite></blockquote>
  </div>
</section>
<section class="sec">
  <div class="wrap narrow">
    <h2 class="reveal">Medios de donación</h2>
    <p class="reveal">Estos son los medios que de momento estamos utilizando para recibir donaciones para aquellos que quieren colaborar con el canal de youtube y este apostolado apologetico. Pueden haber otros y puedes consultarnos por medio de la página de contacto para poder coordinar la recepción de tu ofrenda</p>
    <div class="pay">
      <a class="paycard reveal" href="https://paypal.me/abdalaleonardo" target="_blank" rel="noopener"><h3>Paypal</h3><span>paypal.me/abdalaleonardo</span></a>
      <a class="paycard reveal" href="https://patreon.com/eldepositodelafe" target="_blank" rel="noopener"><h3>Patreon</h3><span>patreon.com/eldepositodelafe</span></a>
      <div class="paycard wide reveal"><h3>Mercado Pago</h3>
        <div class="amts">
          <a href="https://mpago.la/1dUw3MF" target="_blank" rel="noopener"><b>$20000</b><span>mpago.la/1dUw3MF</span></a>
          <a href="https://mpago.la/1dksLAH" target="_blank" rel="noopener"><b>$10000</b><span>mpago.la/1dksLAH</span></a>
          <a href="https://mpago.la/1gKuKVE" target="_blank" rel="noopener"><b>$5000</b><span>mpago.la/1gKuKVE</span></a>
        </div></div>
      <div class="paycard wide reveal"><h3>Western Union y transferencias bancarias</h3><span>Escribir un mail a <a class="ulink" href="mailto:eldepositodelafe@gmail.com">eldepositodelafe@gmail.com</a> o utilizar el formulario de contacto de este website para ponerte en contacto y poder coordinar la recepción de la ofrenda</span></div>
    </div>
    <blockquote class="verse reveal"><p>Que el catecúmeno comparta sus bienes con quien lo instruye en la palabra.</p><cite>Gálatas 6:6</cite></blockquote>
  </div>
</section>
<section class="sec sec-tint">
  <div class="wrap narrow faq">
    <details class="reveal" open><summary>¿Cómo usamos las ofrendas?</summary><p>La cantidad de horas que se dedican a este apostolado se las restamos a las horas disponibles para nuestra profesión. Utilizamos las ofrendas para costear los gastos que genera este apostolado. Por lo cual, sí, utilizamos tus ofrendas para pagar las licencias de los productos que usamos, el dominio para este sitio web, el hosting, compra de equipamiento para grabación y edición de videos, amoblamiento del estudio, compra de libros, y cuando sobra algo para comer y mandar a mis hijos al colegio.</p></details>
    <details class="reveal" open><summary>Propósito</summary><p>Nuestro apostolado no tiene fines económicos sino evangelísticos y apologéticos por tanto todo lo que ofrecemos lo hacemos gratuitamente para quien desee acceder a todo lo que hacemos y publicamos. No obstante, la gran cantidad de tiempo y recursos informáticos que demanda, requiere de una forma de sustento económico que de otro modo nuestra economía hogareña no podría sostener. Por lo tanto, aceptamos y necesitamos ofrendas para mantener este apostolado en funcionamiento con un ritmo relativamente constante.</p></details>
    <details class="reveal" open><summary>¿Se ofrecen cursos de capacitación?</summary><p>Nos han solicitado que impartamos cursos de formación católica, y nuestro deseo es que el conocimiento que compartimos esté al alcance de todos, no solo de aquellos que estén dispuestos a pagar por ello. Por ello, mucho del contenido que se brinda en este apostolado tiene forma de “curso”, proveyendo abundante material de consulta, tanto en los videos como en esta plataforma web, pero accesible a todos de forma gratuita. Por tanto, aquellos que puedan colaborar económicamente con nuestro apostolado, nos permiten continuar con esta tarea tan demandante, y a la vez, acercar este contenido a aquellos que carecen de los medios económicos para pagar por cursos de capacitación que usualmente cuestan desde varias decenas de dólares hasta algunos cientos de dólares. Cabe aclarar que no tenemos fines económicos en nuestra labor apostólica, sino el de difundir la enseñanza católica de la iglesia primitiva a todos los que deseen acceder a ella.</p></details>
    <details class="reveal" open><summary>¿Se venden productos?</summary><p>Es una práctica común entre youtubers y otros apostolados católicos el vender algun producto como tazas, remeras o algun tipo de merchandising. No realizamos ni vendemos productos puesto que ello demanda tiempo adicional el cual preferimos dedicarlo a este apostolado y generar contenido tanto para la plataforma de youtube como el mantenimiento de este sitio web.</p></details>
    <details class="reveal" open><summary>¿Se cobra por consultoría o asistencia?</summary><p>Con frecuencia dedicamos tiempo a responder emails, mensajes por teléfono o que nos son enviados por facebook o desde el formulario de contacto de nuestra página web. Esto lo hacemos sin costo alguno y sin discriminación de ningún tipo, porque nosotros recibimos este conocimiento de gracia y de gracia la ofrecemos (Mateo 10.8). Sin embargo por razones de tiempo con frecuencia nos vemos limitados a ser breves o priorizar las consultas mas delicadas que pueden afectar la salvación de las almas. Por tanto ciertos temas los respondemos nosotros y otros preferimos derivarlos a sacerdotes quienes tienen una capacitación específica para abordar ciertas temáticas espirituales. </p></details>
  </div>
</section>
<section class="sec">
  <div class="wrap center">
    <h2 class="reveal">Redes sociales</h2>
    {soc_big()}
  </div>
</section>
"""
write("donaciones.html", "Donaciones | El depósito de la fe", "Medios de donación para sostener el apostolado El depósito de la fe.", don, "donaciones.html")

# ---------------- QUIENES SOMOS ----------------
qs = """
<section class="page-hero" style="--bg:url(assets/padres-de-la-iglesia.jpg)">
  <div class="wrap narrow"><h1 class="display reveal">Nosotros</h1>
  <p class="lead reveal">El depósito de la fe es un apostolado de evangelización a los protestantes y de instrucción a los católicos, iniciado por el ex predicador bautista Leonardo Abdala. El camino de conversión de Leonardo Abdala pasó por las etapas del ateísmo durante 21 años, luego otros 21 años en 2 denominaciones protestantes diferentes y cuando estaba estudiando la reforma y su teología se encontró con los padres de la iglesia. Al estudiarlos, encontró que enseñaban las doctrinas católicas y que la iglesia católica no se había corrompido con Constantino por lo cual luego de algunos años de estudiar el tema fue recibido en la iglesia católica en plena comunión él y su familia. El conocimiento de los padres de la iglesia lo motivó a emprender un viaje de evangelización a los protestantes que desconocen cuales eran las verdaderas doctrinas apostólicas.</p></div>
</section>
<section class="sec">
  <div class="wrap narrow">
    <h2 class="reveal">Desde 2019 hasta hoy</h2>
    <p class="reveal">A inicios del año 2019, con Leonardo y su familia ya recibidos en la iglesia católica,  se creó el canal de youtube “El Depósito de la fe” el cual inicialmente contenía los textos transcriptos como audiolibros de la Catena Aurea. Fueron cientos de horas de trabajo que se plasmaron en la grabación casi completa (y aún en curso) de los audiolibros de dicha obra. Los audiolibros luego dieron lugar a los videos donde Leonardo Abdala comenzó a explicar en cierto detalle por qué los escritos de los primeros cristianos destilaban doctrina católica y no la doctrina protestante que él creía anteriormente, Al día de hoy hay miles de seguidores en su canal y cientos de videos en el canal que instruyen a decenas de miles de católicos.</p>
    <h2 class="reveal">Nuestra misión</h2>
    <p class="reveal">Nuestro objetivo con este apostolado es poder acercar a los católicos el conocimiento de los primeros cristianos para que el católico laico y también los del clero puedan encontrar material de estudio para reforzar y profundizar en su fe. Por otro lado, el canal de youtube y también este sitio web tiene un fuerte énfasis en la evangelización de los protestantes por medio de la apologética bíblica, patrística, histórica y arqueológica. Por medio de este apostolado ya varios protestantes hoy son católicos y se ha colaborado con un sinnumero de conversiones de las cuales solo se nos ha dado breve noticia por parte de los mismos conversos. Toda la gloria al Señor que transformó el extravío y regreso de Leonardo Abdala para también ayudar a otros a regresar a la verdadera Iglesia de Jesucristo: La iglesia católica apostólica y romana.</p>
  </div>
</section>
"""
write("quienes-somos.html", "Quienes somos | El depósito de la fe", "Apostolado de evangelización a los protestantes y de instrucción a los católicos, iniciado por Leonardo Abdala.", qs, "quienes-somos.html")

# ---------------- CONTACTO ----------------
ct = f"""
<section class="page-hero plain">
  <div class="wrap narrow"><h1 class="display reveal">Contacto</h1>
  <p class="lead reveal">Estamos para ayudarte. Cualquier inquietud o sugerencia no dudes en contactarnos. Te responderemos lo más rápido posible.</p></div>
</section>
<section class="sec">
  <div class="wrap two">
    <form class="form reveal" id="form" novalidate>
      <label>Nombre<input name="nombre" autocomplete="name" required></label>
      <label>Email<input name="email" type="email" autocomplete="email" required></label>
      <label>Mensaje<textarea name="mensaje" rows="6" required></textarea></label>
      <button class="btn" type="submit">Enviar</button>
    </form>
    <aside class="card reveal"><h3>Contáctanos</h3><p><a class="ulink" href="mailto:eldepositodelafe@gmail.com">eldepositodelafe@gmail.com</a></p><div class="soc-mini soc-card">{soc_mini()}</div></aside>
  </div>
</section>
"""
write("contacto.html", "Contacto | El depósito de la fe", "Contacta con el apostolado El depósito de la fe.", ct, "contacto.html")
print("ok")
