/* Dorent Rugova – Portfolio
   Vanilla motion engine: ein rAF-Loop, keine Bibliotheken. */

const root = document.documentElement;
const reduce = root.classList.contains("reduce");
const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

const clamp = (v, min = 0, max = 1) => Math.min(max, Math.max(min, v));
const lerp = (a, b, t) => a + (b - a) * t;
const $ = (sel, ctx = document) => ctx.querySelector(sel);
const $$ = (sel, ctx = document) => [...ctx.querySelectorAll(sel)];

/* ── Jahr & Uhr ─────────────────────────────────────────── */
const year = $("#current-year");
if (year) year.textContent = String(new Date().getFullYear());

const clockEl = $("[data-clock]");
if (clockEl) {
  const fmt = new Intl.DateTimeFormat("de-DE", {
    timeZone: "Europe/Berlin",
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
  });
  const tick = () => (clockEl.textContent = fmt.format(new Date()));
  tick();
  setInterval(tick, 1000);
}

/* ── Text splitten ──────────────────────────────────────── */
$$("[data-split]").forEach((el) => {
  const text = el.textContent.trim();
  el.textContent = "";
  [...text].forEach((ch, i) => {
    const s = document.createElement("span");
    s.className = "char";
    s.style.setProperty("--i", i);
    s.textContent = ch;
    el.append(s);
  });
});

const scrubEl = $("[data-scrub]");
let scrubWords = [];
if (scrubEl) {
  const words = scrubEl.textContent.trim().split(/\s+/);
  scrubEl.textContent = "";
  words.forEach((w, i) => {
    const s = document.createElement("span");
    s.className = "w";
    s.textContent = w;
    scrubEl.append(s);
    if (i < words.length - 1) scrubEl.append(" ");
  });
  scrubWords = $$(".w", scrubEl);
}

/* ── Loader ─────────────────────────────────────────────── */
function ready() {
  root.classList.add("ready");
  try {
    sessionStorage.setItem("dr-loaded", "1");
  } catch (e) {}
}

(function loader() {
  const el = $(".loader");
  if (reduce || root.classList.contains("no-loader") || !el) {
    requestAnimationFrame(ready);
    return;
  }
  const countEl = $("[data-count]", el);
  const duration = 1500;
  const start = performance.now();
  const ease = (t) => 1 - Math.pow(1 - t, 3);

  function frame(now) {
    const t = clamp((now - start) / duration);
    const v = ease(t);
    countEl.textContent = String(Math.round(v * 100));
    el.style.setProperty("--load", v);
    if (t < 1) {
      requestAnimationFrame(frame);
    } else {
      root.classList.add("loaded");
      setTimeout(ready, 350);
      try {
        sessionStorage.setItem("dr-loaded", "1");
      } catch (e) {}
    }
  }
  requestAnimationFrame(frame);
})();

/* ── Seitenübergang ─────────────────────────────────────── */
try {
  sessionStorage.removeItem("dr-transition");
} catch (e) {}

if (!reduce) {
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a[href]");
    if (!a || e.defaultPrevented || e.button !== 0) return;
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || a.target === "_blank" || a.hasAttribute("download")) return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin) return;
    if (url.pathname === location.pathname && url.hash) return; // Anker auf derselben Seite
    e.preventDefault();
    try {
      sessionStorage.setItem("dr-transition", "1");
    } catch (err) {}
    root.classList.add("leaving");
    setTimeout(() => (location.href = url.href), 620);
  });
  // Zurück-Button (bfcache): Vorhang wieder öffnen
  window.addEventListener("pageshow", (e) => {
    if (e.persisted) root.classList.remove("leaving", "entering");
  });
}

/* ── Reveal on view ─────────────────────────────────────── */
if (!reduce && "IntersectionObserver" in window) {
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          e.target.classList.add("is-in");
          io.unobserve(e.target);
        }
      });
    },
    { rootMargin: "0px 0px -12% 0px" }
  );
  $$("[data-clip]").forEach((el) => io.observe(el));
  $$("[data-reveal]").forEach((el) => {
    // Geschwister gestaffelt einblenden
    const sibs = $$(":scope > [data-reveal]", el.parentElement);
    el.style.setProperty("--rd", `${sibs.indexOf(el) * 0.08}s`);
    io.observe(el);
  });
} else {
  $$("[data-reveal], [data-clip]").forEach((el) => el.classList.add("is-in"));
}

/* ── Menü ───────────────────────────────────────────────── */
const menu = $("#menu");
const toggle = $(".menu-toggle");
const toggleWord = $(".menu-word");

function setMenu(open) {
  toggle.setAttribute("aria-expanded", String(open));
  toggleWord.textContent = open ? "Schließen" : "Menü";
  root.classList.toggle("menu-open", open);
  if (open) {
    menu.hidden = false;
    requestAnimationFrame(() => requestAnimationFrame(() => menu.classList.add("is-open")));
    document.body.style.overflow = "hidden";
    setTimeout(() => $("a", menu)?.focus({ preventScroll: true }), reduce ? 0 : 350);
  } else {
    menu.classList.remove("is-open");
    document.body.style.overflow = "";
    const hide = () => {
      if (!menu.classList.contains("is-open")) menu.hidden = true;
    };
    reduce ? hide() : setTimeout(hide, 900);
  }
}

if (menu && toggle) {
  toggle.addEventListener("click", () => setMenu(toggle.getAttribute("aria-expanded") !== "true"));
  menu.addEventListener("click", (e) => {
    if (e.target.closest("a")) setMenu(false);
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
      setMenu(false);
      toggle.focus();
    }
  });
}

/* ── Cursor & Magnet ────────────────────────────────────── */
const mouse = { x: innerWidth / 2, y: innerHeight / 2, nx: 0, ny: 0 };
const cursor = $(".cursor");
const cursorLabel = $(".cursor-label");
const cur = { x: mouse.x, y: mouse.y };

window.addEventListener(
  "pointermove",
  (e) => {
    mouse.x = e.clientX;
    mouse.y = e.clientY;
    mouse.nx = e.clientX / innerWidth - 0.5;
    mouse.ny = e.clientY / innerHeight - 0.5;
    if (cursor && e.pointerType === "mouse") cursor.classList.add("is-on");
  },
  { passive: true }
);

if (cursor && finePointer && !reduce) {
  document.addEventListener("pointerover", (e) => {
    const labelled = e.target.closest("[data-cursor]");
    const link = e.target.closest("a, button");
    cursor.classList.toggle("is-label", !!labelled);
    cursor.classList.toggle("is-link", !!link && !labelled);
    if (labelled) cursorLabel.textContent = labelled.dataset.cursor;
  });
  document.documentElement.addEventListener("pointerleave", () => cursor.classList.remove("is-on"));
}

if (finePointer && !reduce) {
  $$(".magnetic").forEach((el) => {
    const strength = el.classList.contains("big-button") ? 0.25 : 0.35;
    el.addEventListener("pointermove", (e) => {
      const r = el.getBoundingClientRect();
      const x = (e.clientX - (r.left + r.width / 2)) * strength;
      const y = (e.clientY - (r.top + r.height / 2)) * strength;
      el.style.translate = `${x}px ${y}px`;
    });
    el.addEventListener("pointerleave", () => (el.style.translate = ""));
  });
}

/* ── Scroll-Szenen ──────────────────────────────────────── */
const hero = $(".hero");
const floats = $$(".float").map((el) => ({ el, depth: parseFloat(el.dataset.depth) || 0.5, x: 0, y: 0 }));

const builds = $(".builds");
const buildWords = $$(".builds-words span");
let buildIndex = -1;

const work = $(".work");
const track = $(".work-track");
const cards = $$(".card");
const workIndexEl = $("[data-work-index]");
const wideQuery = window.matchMedia("(min-width: 761px)");

const arc = $(".arc");
const stackSection = $(".stack");

const marqueeTrack = $(".marquee-track");
const coverImg = $("[data-cover]");
const parallaxEls = $$("[data-parallax]").map((el) => {
  el._speed = parseFloat(el.dataset.parallax) || 0.05;
  return el;
});

const m = {
  vh: innerHeight,
  vw: innerWidth,
  buildsTop: 0,
  buildsH: 0,
  workTop: 0,
  workH: 0,
  workDist: 0,
  isH: false,
  cardBox: [],
  stackTop: 0,
  marqueeW: 0,
  scrubTop: 0,
  scrubH: 0,
};

const docTop = (el) => el.getBoundingClientRect().top + scrollY;

// Bogen: Chips auf einen vollen Kreis verteilen
if (arc) {
  const originals = $$("span", arc);
  const step = 360 / 32;
  let i = 0;
  while (arc.children.length < 32) {
    arc.append(originals[i++ % originals.length].cloneNode(true));
  }
  $$("span", arc).forEach((s, idx) => s.style.setProperty("--a", `${idx * step}deg`));
}

// Marquee: Inhalt verdoppeln für nahtlose Schleife
if (marqueeTrack) {
  marqueeTrack.innerHTML += marqueeTrack.innerHTML;
}

function measure() {
  m.vh = innerHeight;
  m.vw = innerWidth;

  if (builds) {
    m.buildsTop = docTop(builds);
    m.buildsH = builds.offsetHeight;
  }

  if (scrubEl) {
    m.scrubTop = docTop(scrubEl);
    m.scrubH = scrubEl.offsetHeight;
  }

  if (work && track) {
    m.isH = wideQuery.matches && !reduce;
    work.classList.toggle("is-h", m.isH);
    if (m.isH) {
      track.style.transform = "translate3d(0,-50%,0)";
      cards.forEach((c) => (c.style.transform = ""));
      m.workDist = Math.max(0, track.scrollWidth - m.vw);
      work.style.height = `${m.workDist + m.vh}px`;
      m.cardBox = cards.map((c) => ({ left: c.offsetLeft, w: c.offsetWidth }));
    } else {
      work.style.height = "";
      track.style.transform = "";
      cards.forEach((c) => (c.style.transform = ""));
    }
    m.workTop = docTop(work);
    m.workH = work.offsetHeight;
  }

  if (stackSection) m.stackTop = docTop(stackSection);
  if (marqueeTrack) m.marqueeW = marqueeTrack.scrollWidth / 2;
}

// Tastatur-Fokus im horizontalen Track: passende Scrollposition anfahren
if (track) {
  track.addEventListener("focusin", (e) => {
    if (!m.isH) return;
    const card = e.target.closest(".card");
    const i = cards.indexOf(card);
    if (i < 0) return;
    const box = m.cardBox[i];
    const x = box.left + box.w / 2 - m.vw / 2;
    const p = clamp(x / m.workDist);
    window.scrollTo({ top: m.workTop + p * (m.workH - m.vh), behavior: "instant" });
  });
}

let lastY = scrollY;
let velocity = 0;
let marqueeX = 0;
let heroOn = true;

function frame() {
  const y = scrollY;
  const dy = y - lastY;
  lastY = y;
  velocity = lerp(velocity, dy, 0.1);

  // Cursor
  if (cursor && finePointer && !reduce) {
    cur.x = lerp(cur.x, mouse.x, 0.2);
    cur.y = lerp(cur.y, mouse.y, 0.2);
    cursor.style.transform = `translate3d(${cur.x}px, ${cur.y}px, 0)`;
  }

  if (!reduce) {
    // Hero: Parallax + Zurücktreten
    const hp = clamp(y / m.vh);
    heroOn = !!hero && y < m.vh * 1.6;
    if (heroOn) {
      hero.style.setProperty("--hp", hp.toFixed(4));
      floats.forEach((f) => {
        const tx = mouse.nx * f.depth * -40;
        const ty = mouse.ny * f.depth * -40 - y * f.depth * 0.35;
        f.x = lerp(f.x, tx, 0.08);
        f.y = lerp(f.y, ty, 0.08);
        f.el.style.translate = `${f.x.toFixed(2)}px ${f.y.toFixed(2)}px`;
      });
    }

    // Intro: Wort-für-Wort-Scrub
    if (scrubWords.length) {
      const start = m.scrubTop - m.vh * 0.8;
      const end = m.scrubTop + m.scrubH - m.vh * 0.45;
      const p = clamp((y - start) / (end - start));
      const lit = Math.floor(p * scrubWords.length + 0.0001);
      scrubWords.forEach((w, i) => w.classList.toggle("on", i < lit));
    }

    // Builds: gepinnte Wortwechsel
    if (builds && buildWords.length) {
      const p = clamp((y - m.buildsTop) / (m.buildsH - m.vh));
      builds.style.setProperty("--bp", p.toFixed(4));
      const idx = Math.min(buildWords.length - 1, Math.floor(p * buildWords.length));
      if (idx !== buildIndex) {
        buildIndex = idx;
        buildWords.forEach((w, i) => {
          w.classList.toggle("is-active", i === idx);
          w.classList.toggle("is-past", i < idx);
        });
      }
    }

    // Work: horizontaler Track mit 3D-Neigung
    if (m.isH && track) {
      const p = clamp((y - m.workTop) / (m.workH - m.vh));
      const x = -p * m.workDist;
      work.style.setProperty("--wp", p.toFixed(4));
      track.style.transform = `translate3d(${x.toFixed(1)}px,-50%,0)`;
      let nearest = 0;
      let best = Infinity;
      cards.forEach((c, i) => {
        const b = m.cardBox[i];
        const center = b.left + b.w / 2 + x;
        const d = (center - m.vw / 2) / m.vw;
        const ad = Math.abs(d);
        if (ad < best) {
          best = ad;
          nearest = i;
        }
        const ry = clamp(d * -38, -38, 38);
        const rz = clamp(d * 6, -6, 6);
        const ty = ad * ad * 18;
        c.style.transform = `perspective(1600px) translateY(${ty.toFixed(2)}vh) rotateY(${ry.toFixed(2)}deg) rotateZ(${rz.toFixed(2)}deg)`;
      });
      if (workIndexEl) workIndexEl.textContent = String(nearest + 1).padStart(2, "0");
    }

    // Stack: Bogen rotiert mit dem Scroll
    if (arc) {
      const rel = (y + m.vh - m.stackTop) / m.vh;
      if (rel > -0.2 && rel < 3.5) arc.style.rotate = `${(18 - rel * 16).toFixed(3)}deg`;
    }

    // Detailseiten: Cover-Zoom + Galerie-Parallax
    if (coverImg) {
      const r = coverImg.parentElement.getBoundingClientRect();
      const p = clamp(1 - r.bottom / (m.vh + r.height));
      coverImg.style.transform = `scale(${(1.12 - p * 0.12).toFixed(4)}) translateY(${(p * 4).toFixed(2)}%)`;
    }
    parallaxEls.forEach((el) => {
      const r = el.parentElement.getBoundingClientRect();
      if (r.bottom < -100 || r.top > m.vh + 100) return;
      const d = (r.top + r.height / 2 - m.vh / 2) / m.vh;
      el.style.translate = `0 ${(d * el._speed * -100).toFixed(2)}%`;
    });

    // Marquee: Grundtempo + Scroll-Geschwindigkeit
    if (marqueeTrack && m.marqueeW) {
      marqueeX -= 1.1 + Math.min(Math.abs(velocity) * 0.6, 24);
      if (marqueeX <= -m.marqueeW) marqueeX += m.marqueeW;
      const skew = clamp(velocity * -0.25, -8, 8);
      marqueeTrack.style.transform = `translate3d(${marqueeX.toFixed(1)}px,0,0) skewX(${skew.toFixed(2)}deg)`;
    }
  }

  requestAnimationFrame(frame);
}

measure();
requestAnimationFrame(frame);

let resizeTimer;
window.addEventListener("resize", () => {
  clearTimeout(resizeTimer);
  resizeTimer = setTimeout(measure, 120);
});
wideQuery.addEventListener?.("change", measure);
window.addEventListener("load", measure);
document.fonts?.ready.then(measure);
