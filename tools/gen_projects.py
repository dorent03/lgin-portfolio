"""Generates projekte/<slug>.html detail pages for the portfolio."""
import html
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
OUT = ROOT / "projekte"
OUT.mkdir(exist_ok=True)

P = [
    {
        "slug": "invoiceos",
        "title": "InvoiceOS",
        "kicker": "Desktop-App · Windows & macOS",
        "lead": "Rechnungs-, Kunden- und Finanzverwaltung für kleine und mittlere Unternehmen in Deutschland – von Angebot und Rechnung über Mahnwesen und E-Rechnung bis zu Projektzeiten und Ausgaben.",
        "meta": [("Typ", "Desktop-App"), ("Plattform", "Windows · macOS (Apple Silicon)"), ("Rolle", "Konzept, Design & Entwicklung"), ("Architektur", "Monorepo mit API, Web und Worker")],
        "links": [],
        "cover": ("invoiceos/cover.webp", 1440, 900, "InvoiceOS-Dashboard mit Umsatz, offenen und überfälligen Rechnungen, Umsatzdiagramm und Top-Kunden"),
        "overview_title": "Buchhaltung, die sich nicht nach Buchhaltung anfühlt.",
        "overview": [
            "InvoiceOS ist ein modulares, mandantenfähiges System für alles, was zwischen Angebot und Zahlungseingang passiert. Die Desktop-App ist für ein Unternehmen und einen Benutzer eingerichtet – ohne Login, mit Installern für Windows und Apple-Silicon-Macs.",
            "Der Fokus liegt auf deutschem Geschäftsalltag: E-Rechnung nach ZUGFeRD und XRechnung, Mahnstufen mit Verzugszinsen, Kleinunternehmerregelung, DATEV-Export und GoBD-konforme, unveränderliche Rechnungen.",
        ],
        "features": [
            ("Verkauf", "Angebote mit Annahme per Link, Rechnungen mit Live-Berechnung, Gutschriften, Storno, wiederkehrende Rechnungen und Nachtragsangebote für Zusatzarbeiten.", ["Angebote", "Rechnungen", "Mahnwesen", "Nachträge"]),
            ("E-Rechnung", "ZUGFeRD/Factur-X als PDF/A-3b und XRechnung (UBL) – mit Prüfung der Pflichtregeln und XML-Import.", ["ZUGFeRD", "XRechnung", "PDF/A-3b"]),
            ("Projekte & Zeiten", "Projekte mit Budget, Aufgaben im Kanban, Zeiterfassung mit Timer – erfasste Zeiten lassen sich direkt abrechnen.", ["Kanban", "Timer", "Budget"]),
            ("Finanzen & Auswertung", "Zahlungen, Ausgaben, Belege mit KI-Erkennung, Reports, Umsatzsteuer-Übersicht sowie Excel- und DATEV-Export.", ["DATEV", "Reports", "KI-Belege"]),
            ("Automatisierung", "Regeln aus Ereignis, Bedingung und Aktion, HMAC-signierte Webhooks und eine REST-API mit API-Keys und OpenAPI.", ["Webhooks", "REST-API", "OpenAPI"]),
        ],
        "gallery": [
            ("wide", "invoiceos/dark.webp", 1440, 900, "Dashboard im dunklen Design", "Hell und dunkel – das ganze Interface in beiden Varianten."),
            ("half", "invoiceos/invoices.webp", 1440, 900, "Rechnungsliste mit Status-Filtern und offenen Beträgen", "Rechnungsliste mit Filtern, gespeicherten Ansichten und Summen."),
            ("half", "invoiceos/editor.webp", 1432, 1000, "Editor für ein Nachtragsangebot mit Positionen und Summe", "Nachtragsangebot: Kunde und Projekt werden aus dem Hauptauftrag übernommen."),
            ("phone", "invoiceos/mobile.webp", 390, 844, "Mobile Rechnungsliste", "Mobil als Kartenliste."),
            ("phone", "invoiceos/mobile-dash.webp", 390, 844, "Mobiles Dashboard", "Dashboard auf dem Handy."),
        ],
        "stack": ["Vue 3", "Vite", "Tailwind CSS", "Pinia", "NestJS", "Prisma", "PostgreSQL", "BullMQ", "Electron", "Zod", "Playwright"],
        "tech": [
            ("Rechnen ohne Rundungsfehler", "Geld wird ausschließlich in Cent gespeichert. Dieselbe Berechnungslogik läuft im Editor und verbindlich im Backend – kaufmännisch gerundet, Steuer je Steuersatz-Gruppe."),
            ("Doppelte Mandantentrennung", "Eine Prisma-Extension ergänzt den Mandantenfilter bei jeder Abfrage automatisch. Zweite Schicht: Row-Level-Security direkt in PostgreSQL."),
            ("GoBD-fest", "Finalisierte Rechnungen sind per Datenbank-Trigger gegen Änderung gesperrt, PDFs entstehen aus einem unveränderlichen Snapshot, Nummernkreise bleiben lückenlos."),
        ],
    },
    {
        "slug": "homelab",
        "title": "Homelab Control Center",
        "kicker": "Web-App · lokal & selbst gehostet",
        "lead": "Ein Control Center für Proxmox, Docker, Linux, Monitoring, Sicherungen und lokale KI-Modelle – alles, was im Homelab läuft, an einem Ort.",
        "meta": [("Typ", "Web-App, lokal"), ("Sprachen", "Deutsch · Englisch"), ("Rolle", "Konzept, Design & Entwicklung"), ("Start", "Ein Befehl: npm run app")],
        "links": [],
        "cover": ("homelab/cover.webp", 1440, 900, "Dunkles Homelab-Dashboard mit Infrastrukturzustand, Hinweisen und Ressourcenübersicht"),
        "overview_title": "Alles im Blick. Nichts passiert ungefragt.",
        "overview": [
            "Das Control Center verbindet sich per SSH, Proxmox-API und Docker mit der eigenen Infrastruktur und zeigt Zustand, Auslastung, Netzwerk und Sicherungen in einer ruhigen Oberfläche – auf Deutsch oder Englisch, hell oder dunkel.",
            "Ein KI-Assistent beantwortet Fragen zur Infrastruktur und schlägt Aktionen vor. Ausgeführt wird aber nur, was ausdrücklich bestätigt wurde: Vorschauen sind zielgebunden, zeitlich begrenzt und nur einmal gültig.",
        ],
        "features": [
            ("Infrastruktur", "Linux-Hosts über SSH, ZFS und SMART, Proxmox mit VMs, LXC, Snapshots und Backups, Docker-Container mit Logs und Statistiken.", ["Proxmox", "Docker", "SSH"]),
            ("Netzwerk & Monitoring", "Topologie-Karte, HTTP-, TCP- und Ping-Prüfungen, TLS-Ablaufwarnungen, Alarme mit Eskalation, zentrale Logs und Zeitreihen.", ["Topologie", "Alarme", "Logs"]),
            ("Sicherungen", "Backup-Center mit Verlauf, Zielen und Schutzstatus. Adapter für Proxmox/PBS, restic und freigegebene rsync-Jobs.", ["PBS", "restic", "Restore"]),
            ("KI mit Aktionskontrolle", "Ollama, Claude Code oder Codex als Anbieter. Die KI darf abfragen und vorschlagen – Änderungen brauchen immer menschliche Bestätigung.", ["Ollama", "Claude", "Codex"]),
            ("Demobetrieb", "Ein sichtbar gekennzeichneter, serverseitig getrennter Demomodus mit Beispielinfrastruktur – alle Aktionen werden nur simuliert.", ["Demo", "Simulation"]),
        ],
        "gallery": [
            ("wide", "homelab/network.webp", 1440, 900, "Netzwerkkarte mit Geräten und Verbindungen als Baum", "Netzwerkkarte: Abhängigkeiten auf einen Blick."),
            ("half", "homelab/ai.webp", 1440, 900, "KI-Assistent mit Beispielfragen zur Infrastruktur", "KI-Assistent mit begrenztem Datenkontext."),
            ("half", "homelab/settings.webp", 1440, 900, "Einstellungen zur Darstellung mit hell, dunkel und System", "Darstellung und Sprache pro Instanz gespeichert."),
            ("phone", "homelab/mobile.webp", 390, 844, "Mobile Übersicht mit Infrastrukturzustand", "Mobile Navigation und Übersicht."),
        ],
        "stack": ["React", "TanStack Query", "Vite", "Tailwind CSS", "Fastify", "PostgreSQL", "Drizzle ORM", "WebSockets", "Docker", "Zod", "Playwright"],
        "tech": [
            ("Sicher gespeicherte Zugänge", "SSH-Schlüssel und Zugangsdaten liegen verschlüsselt in der Datenbank, der Hauptschlüssel außerhalb. Host-Fingerprints werden bestätigt."),
            ("API-first", "Versionierte REST-API unter /api/v1 mit OpenAPI-Vertrag, WebSockets für Live-Daten und eine lokale Postman-Collection."),
            ("Ein Befehl zum Start", "Der Start erzeugt bei Bedarf die Konfiguration, einen zufälligen Datenbankzugang und den Hauptschlüssel, startet PostgreSQL und wendet Migrationen an."),
        ],
    },
    {
        "slug": "chat-web",
        "title": "Chat Web App",
        "kicker": "Web-App · Live auf Vercel",
        "lead": "Echtzeit-Chat mit privaten und öffentlichen Kanälen, Rollen, Mitgliederverwaltung und Anmeldung – auf dem Handy und am Desktop.",
        "meta": [("Typ", "Web-App"), ("Plattform", "Browser · Desktop & Mobil"), ("Rolle", "Design & Entwicklung"), ("Status", "Live")],
        "links": [("Live-Demo öffnen", "https://chat-web-navy-xi.vercel.app/")],
        "cover": ("chat-web/cover.webp", 1907, 945, "Chat Web App mit Kanalliste und geöffneten Kanaleinstellungen"),
        "overview_title": "Nachrichten, die sofort ankommen.",
        "overview": [
            "Die Chat Web App ist ein schlanker Messenger im Browser. Nachrichten erscheinen in Echtzeit bei allen Mitgliedern eines Kanals – ein Indikator zeigt jederzeit, ob die Live-Verbindung steht.",
            "Kanäle können privat oder öffentlich sein. Wer einen Kanal anlegt, ist Besitzer und entscheidet, wer eingeladen wird. Die Oberfläche funktioniert auf dem Handy genauso wie am Desktop.",
        ],
        "features": [
            ("Kanäle", "Private Kanäle mit Schloss-Symbol und öffentliche Kanäle, denen man mit einem Klick beitritt.", ["Privat", "Öffentlich"]),
            ("Rollen & Mitglieder", "Besitzer, Admins und Mitglieder – nur Besitzer und Admins dürfen neue Mitglieder einladen. Der Online-Status ist sichtbar.", ["Owner", "Admin", "Member"]),
            ("Echtzeit & Suche", "Nachrichten in Echtzeit, Live-Statusanzeige und eine Suche über alle Nachrichten.", ["Realtime", "Suche"]),
            ("Anmeldung", "Eigene Konten mit Benutzername und Passwort, Registrierung direkt in der App.", ["Login", "Registrierung"]),
        ],
        "gallery": [
            ("half", "chat-web/members.webp", 792, 495, "Kanaleinstellungen mit Mitgliederliste und Rollen", "Mitglieder mit Rollen und Online-Status."),
            ("half", "chat-web/login.webp", 980, 612, "Anmeldeseite der Chat Web App", "Anmeldung und Registrierung."),
        ],
        "stack": ["Vue.js", "JavaScript", "Firebase", "Tailwind CSS", "Vercel"],
        "tech": [
            ("Echtzeit-Backend", "Firebase übernimmt Datenhaltung, Synchronisierung und Anmeldung – neue Nachrichten landen ohne Neuladen bei allen Teilnehmern."),
            ("Rechte im Kanal", "Rollen werden pro Kanal vergeben. Einladungen sind auf Besitzer und Admins beschränkt."),
            ("Deployment", "Das Vue-Frontend wird über Vercel ausgeliefert und ist als Live-Demo erreichbar."),
        ],
    },
    {
        "slug": "re-software",
        "title": "Rechnungssoftware",
        "kicker": "Web-App · Live auf Vercel",
        "lead": "Rechnungen erstellen, verwalten und als PDF exportieren – mit E-Rechnung, Zahlungsverfolgung, Mahnwesen, SEPA-QR-Codes und Umsatzstatistiken.",
        "meta": [("Typ", "Web-App"), ("Frontend", "Vue 3 · Vite · Pinia"), ("Backend", "FastAPI · Python"), ("Status", "Live")],
        "links": [("Live-Demo öffnen", "https://re-software.vercel.app/")],
        "cover": ("re-software/cover.webp", 1899, 946, "Einstellungen der Rechnungssoftware mit Firmendaten und Live-Vorschau der Rechnung"),
        "overview_title": "Von der Firmenangabe bis zur fertigen PDF.",
        "overview": [
            "RE-Software ist ein Rechnungsprogramm mit Vue-3-Frontend und FastAPI-Backend. Firmendaten, Steuereinstellungen und Bankverbindung werden einmal hinterlegt – eine Live-Vorschau zeigt sofort, wie die Rechnung als PDF aussieht.",
            "Rechnungen entstehen auch als E-Rechnung nach XRechnung und ZUGFeRD, enthalten auf Wunsch einen SEPA-QR-Code zum Bezahlen per Banking-App und fließen in die Umsatzstatistik ein.",
        ],
        "features": [
            ("Rechnungen & PDF", "Rechnungen mit Positionen, Einheiten und Steuersätzen, gerendert als PDF mit WeasyPrint und Jinja2-Vorlagen.", ["PDF", "Vorlagen"]),
            ("E-Rechnung", "Export als XRechnung (UBL 2.1) und ZUGFeRD (CII).", ["XRechnung", "ZUGFeRD"]),
            ("Zahlungen & Mahnwesen", "Zahlungsverfolgung und ein Mahnsystem für überfällige Rechnungen.", ["Zahlungen", "Mahnungen"]),
            ("SEPA-QR & Statistik", "EPC-QR-Codes für SEPA-Überweisungen und Umsatzstatistiken mit Chart.js.", ["SEPA-QR", "Chart.js"]),
        ],
        "gallery": [
            ("tall", "re-software/preview.webp", 400, 556, "Rechnungsvorschau mit Logo, Positionen und Summen", "Live-Vorschau der PDF."),
            ("half", "re-software/form.webp", 800, 720, "Formular für Firmeninformationen und Steuerangaben", "Firmendaten und Steuerangaben."),
        ],
        "stack": ["Vue 3", "Vite", "Pinia", "Tailwind CSS", "Chart.js", "FastAPI", "Python", "Pydantic", "MongoDB", "Supabase", "WeasyPrint", "JWT"],
        "tech": [
            ("Saubere Schichten", "Das Backend trennt Router, Services, Repositories und Schemas. Pydantic validiert jede Anfrage."),
            ("Sichere Anmeldung", "JWT-basierte Authentifizierung mit bcrypt-gehashten Passwörtern; ein Axios-Interceptor hängt das Token automatisch an."),
            ("Standards statt Eigenbau", "XRechnung und ZUGFeRD werden nach den offiziellen Formaten erzeugt, SEPA-QR-Codes nach EPC-Standard."),
        ],
    },
    {
        "slug": "mackamera",
        "title": "MacKamera",
        "kicker": "Mac-App · macOS 14+",
        "lead": "Die MacBook-Kamera sicher über das eigene Tailscale-Netz auf dem iPhone ansehen – native Mac-App mit Web-Viewer, ohne Cloud und ohne Aufzeichnung.",
        "meta": [("Typ", "Native Mac-App + Web-Viewer"), ("Plattform", "macOS 14+ · iPhone (Safari)"), ("Rolle", "Konzept, Design & Entwicklung"), ("Abhängigkeiten", "Keine Laufzeitpakete")],
        "links": [],
        "cover": ("mackamera/cover.webp", 1280, 800, "MacKamera-Weboberfläche mit Live-Bild, Steuerung und Bildrate"),
        "overview_title": "Ein Blick nach Hause. Nur für dich.",
        "overview": [
            "MacKamera macht aus einem MacBook eine private Kamera. Die App startet einen kleinen Server, der ausschließlich an die Tailscale-Adresse des Macs gebunden ist – ohne aktive Tailscale-Verbindung startet nichts.",
            "Auf dem iPhone reicht ein QR-Code: Der Viewer öffnet sich in Safari und lässt sich zum Home-Bildschirm hinzufügen. Ton und Aufzeichnung gibt es bewusst nicht.",
        ],
        "features": [
            ("Privat per Tailscale", "Der Server lauscht nur auf der Tailscale-IPv4-Adresse. Ohne Tailscale ist die Kamera nicht erreichbar.", ["Tailscale", "Kein Cloud-Dienst"]),
            ("Zugangsschlüssel", "Ein zufälliger 256-Bit-Schlüssel im URL-Fragment schützt Bild und Status zusätzlich. „Zugang erneuern“ macht alte Links sofort ungültig.", ["256-Bit", "Widerrufbar"]),
            ("Für Dauerbetrieb", "Verhindert automatischen Ruhezustand, startet auf Wunsch beim Anmelden und nimmt eine aktive Kamera nach dem Neustart wieder auf.", ["Autostart", "Kein Ruhezustand"]),
            ("Viewer fürs iPhone", "Pausieren, Bild spiegeln, Bildrate wählen, automatisch neu verbinden – hell und dunkel.", ["PWA", "Hell & Dunkel"]),
        ],
        "gallery": [
            ("wide", "mackamera/dark.webp", 1280, 800, "MacKamera-Viewer im dunklen Design", "Viewer im dunklen Design."),
            ("phone", "mackamera/mobile-light.webp", 375, 812, "MacKamera auf dem iPhone, helles Design", "Auf dem iPhone, hell."),
            ("phone", "mackamera/mobile-dark.webp", 375, 812, "MacKamera auf dem iPhone, dunkles Design", "Auf dem iPhone, dunkel."),
        ],
        "stack": ["Swift", "SwiftUI", "AVFoundation", "Network.framework", "JavaScript", "HTML", "CSS", "Tailscale"],
        "tech": [
            ("Eigener HTTP-Server", "Der Server ist direkt in Swift mit Network.framework gebaut – keine zusätzlichen Laufzeitpakete."),
            ("Schlüssel bleibt beim Gerät", "Safari sendet das URL-Fragment nicht mit. Der Viewer schickt den Schlüssel als Authorization-Header und speichert ihn nur lokal."),
            ("Kamera nativ", "AVFoundation liefert die Bilder der eingebauten Kamera; bei Verbindungsabbruch werden alte Bilder ausgeblendet."),
        ],
    },
]

e = html.escape


def chars(text):
    out, i = [], 0
    for word in text.split(" "):
        spans = []
        for c in word:
            spans.append(f'<span class="char" style="--i:{i}">{e(c)}</span>')
            i += 1
        out.append(f'<span class="word">{"".join(spans)}</span>')
        i += 1
    return " ".join(out)


def shot(kind, src, w, h, alt, cap, solo=False):
    is_phone = kind == "phone"
    para = "" if is_phone else ' data-parallax="0.03"'
    kind = "phone g-solo" if is_phone and solo else kind
    frame_cls = "shot shot-phone" if is_phone else "shot"
    bar = "" if is_phone or kind == "tall" else '<span class="shot-bar" aria-hidden="true"><i></i><i></i><i></i></span>'
    return f'''        <figure class="g g-{kind}" data-reveal>
          <div class="{frame_cls}">{bar}
            <div class="shot-img"><img src="../assets/images/projects/{src}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"{para} /></div>
          </div>
          <figcaption>{e(cap)}</figcaption>
        </figure>'''


HEADER = '''    <header class="site-header">
      <a class="brand" href="../index.html" aria-label="Dorent Rugova, zur Startseite">
        <span class="brand-mark" aria-hidden="true">DR</span>
      </a>
      <div class="header-right">
        <p class="clock" aria-hidden="true">Deutschland · <span data-clock>--:--:--</span></p>
        <a class="pill pill-dark magnetic" href="#contact">Kontakt</a>
        <button class="pill menu-toggle magnetic" type="button" aria-expanded="false" aria-controls="menu">
          <span class="menu-dots" aria-hidden="true"><i></i><i></i><i></i><i></i></span>
          <span class="menu-word">Menü</span>
        </button>
      </div>
    </header>

    <nav class="menu" id="menu" aria-label="Hauptnavigation" hidden>
      <ol class="menu-list">
        <li><a href="../index.html#about"><span class="menu-num">01</span><span class="menu-text">Über mich</span></a></li>
        <li><a href="../index.html#projects"><span class="menu-num">02</span><span class="menu-text">Projekte</span></a></li>
        <li><a href="../index.html#stack"><span class="menu-num">03</span><span class="menu-text">Tech-Stack</span></a></li>
        <li><a href="#contact"><span class="menu-num">04</span><span class="menu-text">Kontakt</span></a></li>
      </ol>
      <div class="menu-foot">
        <a href="mailto:Dorentrugova@gmail.com">Dorentrugova@gmail.com</a>
        <a href="https://github.com/dorent03">GitHub ↗</a>
      </div>
    </nav>'''

FOOTER = '''    <footer class="contact" id="contact">
      <div class="contact-inner wrap">
        <p class="eyebrow eyebrow-light" data-reveal><span>(→)</span> Kontakt</p>
        <h2 class="contact-title" data-reveal>
          Projekt im Kopf?<br /><em>Lass uns reden.</em>
        </h2>
        <div class="contact-actions" data-reveal>
          <a class="big-button magnetic" href="mailto:Dorentrugova@gmail.com">
            <span class="big-button-fill" aria-hidden="true"></span>
            <span class="big-button-text">Dorentrugova@gmail.com <span aria-hidden="true">↗</span></span>
          </a>
          <a class="contact-phone" href="tel:+491797507972">+49 179 7507972</a>
          <a class="contact-phone" href="https://github.com/dorent03">GitHub ↗</a>
        </div>
      </div>

      <div class="marquee" aria-hidden="true">
        <div class="marquee-track">
          <span>Dorent Rugova</span><b>✦</b><span>Fullstack Developer</span><b>✦</b>
          <span>Dorent Rugova</span><b>✦</b><span>Fullstack Developer</span><b>✦</b>
        </div>
      </div>

      <div class="footer-end wrap">
        <p>© <span id="current-year">2026</span> Dorent Rugova</p>
        <a href="#top">Nach oben <span aria-hidden="true">↑</span></a>
      </div>
    </footer>'''


def page(i, p):
    nxt = P[(i + 1) % len(P)]
    num = f"{i + 1:02d}"
    meta = "\n".join(f'          <div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in p["meta"])
    links = "".join(
        f'''
        <a class="big-button big-button-dark magnetic" href="{e(u)}" data-reveal>
          <span class="big-button-fill" aria-hidden="true"></span>
          <span class="big-button-text">{e(t)} <span aria-hidden="true">↗</span></span>
        </a>''' for t, u in p["links"]
    )
    overview = "\n".join(f'            <p data-reveal>{e(t)}</p>' for t in p["overview"])
    feats = "\n".join(
        f'''          <div class="row" data-reveal>
            <span class="row-num" aria-hidden="true">{j + 1:02d}</span>
            <dt>{e(t)}</dt>
            <dd>
              <p>{e(d)}</p>
              <ul>{''.join(f'<li>{e(x)}</li>' for x in tags)}</ul>
            </dd>
          </div>''' for j, (t, d, tags) in enumerate(p["features"])
    )
    phones = sum(1 for g in p["gallery"] if g[0] == "phone")
    gallery = "\n".join(shot(*g, solo=phones == 1) for g in p["gallery"])
    stack = "".join(f"<li>{e(s)}</li>" for s in p["stack"])
    tech = "\n".join(
        f'''          <article class="tech-card" data-reveal>
            <span class="tech-num">{j + 1:02d}</span>
            <h3>{e(t)}</h3>
            <p>{e(d)}</p>
          </article>''' for j, (t, d) in enumerate(p["tech"])
    )
    cimg, cw, ch, calt = p["cover"]
    nimg = nxt["cover"][0]
    desc = e(p["lead"])
    return f'''<!doctype html>
<html lang="de">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <meta name="description" content="{desc}" />
    <meta name="theme-color" content="#f2f1ec" />
    <title>{e(p["title"])} – Projekt von Dorent Rugova</title>
    <link rel="icon" href="../assets/images/favicon.png" type="image/png" />
    <link rel="preload" href="../assets/fonts/bricolage-grotesque-latin.woff2" as="font" type="font/woff2" crossorigin />
    <script>
      (function (d) {{
        var c = d.documentElement.classList;
        c.add("js", "no-loader", "page-project");
        if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) c.add("reduce");
        try {{ if (sessionStorage.getItem("dr-transition")) c.add("entering"); }} catch (e) {{}}
      }})(document);
    </script>
    <link rel="stylesheet" href="../css/styles.css" />
    <script src="../js/main.js" defer></script>
    <!-- Vercel Web Analytics (cookielos) -->
    <script>
      window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};
    </script>
    <script defer src="/_vercel/insights/script.js"></script>
  </head>
  <body id="top">
    <a class="skip-link" href="#main">Zum Inhalt</a>
    <div class="curtain" aria-hidden="true"></div>
    <div class="cursor" aria-hidden="true"><span class="cursor-label"></span></div>

{HEADER}

    <main id="main">
      <section class="p-hero wrap" aria-labelledby="p-title">
        <a class="back-link" href="../index.html#projects" data-hero-fade><span aria-hidden="true">←</span> Alle Projekte</a>
        <p class="eyebrow" data-hero-fade><span>({num})</span> {e(p["kicker"])}</p>
        <h1 id="p-title" class="p-title">
          <span class="sr-only">{e(p["title"])}</span>
          <span class="hero-line" aria-hidden="true">{chars(p["title"])}</span>
        </h1>
        <div class="p-intro">
          <p class="p-lead" data-hero-fade>{e(p["lead"])}</p>
          <div class="p-links" data-hero-fade>{links}
          </div>
        </div>
        <dl class="p-meta" data-hero-fade>
{meta}
        </dl>
      </section>

      <div class="p-cover-wrap">
        <figure class="p-cover" data-clip>
          <span class="shot-bar" aria-hidden="true"><i></i><i></i><i></i></span>
          <div class="p-cover-img"><img src="../assets/images/projects/{cimg}" alt="{e(calt)}" width="{cw}" height="{ch}" fetchpriority="high" data-cover /></div>
        </figure>
      </div>

      <section class="p-overview wrap" aria-labelledby="ov-title">
        <p class="eyebrow" data-reveal><span>(A)</span> Überblick</p>
        <div class="p-overview-grid">
          <h2 id="ov-title" class="p-h2" data-reveal>{e(p["overview_title"])}</h2>
          <div class="p-overview-text">
{overview}
          </div>
        </div>
      </section>

      <section class="p-features wrap" aria-labelledby="ft-title">
        <p class="eyebrow" data-reveal><span>(B)</span> Funktionen</p>
        <h2 id="ft-title" class="p-h2" data-reveal>Was es kann.</h2>
        <dl class="rows">
{feats}
        </dl>
      </section>

      <section class="p-gallery wrap" aria-labelledby="gl-title">
        <p class="eyebrow" data-reveal><span>(C)</span> Einblicke</p>
        <h2 id="gl-title" class="sr-only">Screenshots</h2>
        <div class="gallery">
{gallery}
        </div>
      </section>

      <section class="p-tech" aria-labelledby="tc-title">
        <div class="wrap">
          <p class="eyebrow eyebrow-light" data-reveal><span>(D)</span> Unter der Haube</p>
          <h2 id="tc-title" class="p-h2" data-reveal>Technik, <em>die trägt.</em></h2>
          <ul class="p-stack" aria-label="Technologien" data-reveal>{stack}</ul>
          <div class="tech-grid">
{tech}
          </div>
        </div>
      </section>

      <a class="p-next" href="{nxt["slug"]}.html" data-cursor="Weiter">
        <span class="p-next-label wrap">Nächstes Projekt <span aria-hidden="true">→</span></span>
        <span class="p-next-title">{e(nxt["title"])}</span>
        <span class="p-next-img" aria-hidden="true"><img src="../assets/images/projects/{nimg}" alt="" width="{nxt["cover"][1]}" height="{nxt["cover"][2]}" loading="lazy" /></span>
      </a>
    </main>

{FOOTER}
  </body>
</html>
'''


for i, p in enumerate(P):
    (OUT / f"{p['slug']}.html").write_text(page(i, p), encoding="utf-8")
    print("wrote", p["slug"])
