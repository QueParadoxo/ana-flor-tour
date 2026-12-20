/* =========================================================
   Ana Flor Tour · interações
   ========================================================= */

// WhatsApp confirmado. Formato: 55 + DDD + número, só dígitos.
const CONFIG = {
  whatsapp: "5522999931892",
};

// Valores reais em INFORMACOES-PASSEIOS.md. preco: null = sob consulta (aparece como "valor a combinar").
// unidade "pessoa": multiplica pelo grupo. "veiculo": divide o grupo pela capacidade;
// com "tabela", o preço do veículo depende de quantas pessoas vão nele (mínimo 2).
const EMBARQUE = "embarque no porto R$ 15/pessoa";
const PASSEIOS = [
  { id: "barco",     nome: "Passeio de barco",       elemento: "Mar",   tom: "var(--agua)", preco: 149.99, unidade: "pessoa", taxa: EMBARQUE },
  { id: "cilindro",  nome: "Mergulho com cilindro",  elemento: "Mar",   tom: "var(--agua)", preco: 300, unidade: "pessoa", taxa: EMBARQUE },
  { id: "snorkel",   nome: "Snorkel com tartarugas", elemento: "Mar",   tom: "var(--agua)", preco: 200, unidade: "pessoa" },
  { id: "bugre",     nome: "Bugre tradicional",      elemento: "Terra", tom: "var(--flor)", preco: 300, unidade: "veiculo", capacidade: 4, tabela: { 2: 300, 3: 350, 4: 400 }, rotulo: "bugre" },
  { id: "arubinha",  nome: "Bugre Arubinha",         elemento: "Terra", tom: "var(--flor)", preco: 650, unidade: "veiculo", capacidade: 4, tabela: { 2: 650, 3: 700, 4: 800 }, rotulo: "bugre", taxa: "entrada na Ponta da Alcaira R$ 15" },
  { id: "quadri",    nome: "Quadriciclo na trilha",  elemento: "Terra", tom: "var(--flor)", preco: 350, unidade: "veiculo", capacidade: 2, rotulo: "quadri" },
  { id: "paramotor", nome: "Voo de paramotor",       elemento: "Ar",    tom: "var(--ceu)",  preco: 500, unidade: "pessoa" },
];

/* ---------- Idioma: /es/ tem <html lang="es">, /en/ tem <html lang="en"> ---------- */
const LANG = document.documentElement.lang.slice(0, 2);
const ES = LANG === "es", EN = LANG === "en";
const T = EN ? {
  menuAbrir: "Open menu", menuFechar: "Close menu",
  pessoa: "person", consulta: "price on request", aPartir: "from ",
  ola: "Hi, Ana Flor Tour! ☀️", sou: (n) => `I'm ${n}.`,
  reservarVarios: "I'd like to book these tours:", reservarUm: "I'd like to book:", reservarAlgum: "I'd like to book a tour.",
  data: "Date", pessoas: "People", obs: "Notes", aCombinarData: "to be arranged",
  estimativa: "Estimated total", valorCombinar: "Price to be arranged", aParte: "Paid separately",
  aCombinar: "To be arranged",
  dataPassada: "That date has already passed. Pick today or a later day.",
  escolha: "Pick at least one tour above ✿",
  entrou: (n) => `${n} added to your booking`, saiu: (n) => `${n} removed from your booking`,
  naReserva: "Added", queroEsse: "Book this", verReserva: "See booking",
  info: "Info", fecharInfo: "Close",
} : ES ? {
  menuAbrir: "Abrir menú", menuFechar: "Cerrar menú",
  pessoa: "persona", consulta: "precio a consultar", aPartir: "desde ",
  ola: "¡Hola, Ana Flor Tour! ☀️", sou: (n) => `Soy ${n}.`,
  reservarVarios: "Quiero reservar estos paseos:", reservarUm: "Quiero reservar:", reservarAlgum: "Quiero reservar un paseo.",
  data: "Fecha", pessoas: "Personas", obs: "Notas", aCombinarData: "a acordar",
  estimativa: "Total estimado", valorCombinar: "Precio a acordar", aParte: "Aparte",
  aCombinar: "A acordar",
  dataPassada: "Esa fecha ya pasó. Elige hoy o un día más adelante.",
  escolha: "Elige al menos un paseo arriba ✿",
  entrou: (n) => `Se agregó ${n} a tu reserva`, saiu: (n) => `Se eliminó ${n} de tu reserva`,
  naReserva: "En la reserva", queroEsse: "Lo quiero", verReserva: "Ver reserva",
  info: "Información", fecharInfo: "Cerrar",
} : {
  menuAbrir: "Abrir menu", menuFechar: "Fechar menu",
  pessoa: "pessoa", consulta: "valor sob consulta", aPartir: "a partir de ",
  ola: "Olá, Ana Flor Tour! ☀️", sou: (n) => `Sou ${n}.`,
  reservarVarios: "Quero reservar estes passeios:", reservarUm: "Quero reservar:", reservarAlgum: "Quero reservar um passeio.",
  data: "Data", pessoas: "Pessoas", obs: "Obs.", aCombinarData: "a combinar",
  estimativa: "Estimativa do site", valorCombinar: "Valor a combinar", aParte: "À parte",
  aCombinar: "A combinar",
  dataPassada: "Essa data já passou. Escolha hoje ou um dia mais pra frente.",
  escolha: "Escolha pelo menos um passeio ali em cima ✿",
  entrou: (n) => `${n} entrou na sua reserva`, saiu: (n) => `${n} saiu da reserva`,
  naReserva: "Na reserva", queroEsse: "Quero esse", verReserva: "Ver reserva",
  info: "Informações", fecharInfo: "Fechar",
};
// nomes e taxas dos passeios nas outras línguas: [nome, rótulo do veículo]
const TRADUCAO = {
  es: {
    nomes: {
      barco: ["Paseo en barco"], cilindro: ["Buceo con tanque"], snorkel: ["Snorkel con tortugas"],
      bugre: ["Buggy tradicional", "buggy"], arubinha: ["Buggy Arubinha", "buggy"],
      quadri: ["Cuatriciclo por senderos", "cuatri"], paramotor: ["Vuelo en paramotor"],
    },
    elementos: { Terra: "Tierra", Mar: "Mar", Ar: "Aire" },
    embarque: "embarque en el puerto R$ 15/persona", alcaira: "entrada a la Ponta da Alcaira R$ 15",
  },
  en: {
    nomes: {
      barco: ["Boat tour"], cilindro: ["Scuba diving"], snorkel: ["Snorkeling with turtles"],
      bugre: ["Classic buggy tour", "buggy"], arubinha: ["Arubinha buggy tour", "buggy"],
      quadri: ["ATV trail ride", "ATV"], paramotor: ["Paramotor flight"],
    },
    elementos: { Terra: "Land", Mar: "Sea", Ar: "Air" },
    embarque: "port boarding fee R$ 15/person", alcaira: "Ponta da Alcaira entry R$ 15",
  },
}[LANG];
if (TRADUCAO) {
  PASSEIOS.forEach((p) => {
    const [nome, rotulo] = TRADUCAO.nomes[p.id];
    p.nome = nome;
    if (rotulo) p.rotulo = rotulo;
    p.elemento = TRADUCAO.elementos[p.elemento];
    if (p.taxa === EMBARQUE) p.taxa = TRADUCAO.embarque;
    else if (p.taxa) p.taxa = TRADUCAO.alcaira;
  });
}

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const reduzido = matchMedia("(prefers-reduced-motion: reduce)").matches;
const desktopFino = () => matchMedia("(pointer: fine) and (min-width: 1024px)").matches;
const temGsap = typeof window.gsap !== "undefined" && typeof window.ScrollTrigger !== "undefined";

/* ---------- WhatsApp ---------- */
// Emojis de 4 bytes (🌸, 📅…) chegam como "�" no WhatsApp Desktop/Web.
// Os de 3 bytes (☀️ ⏰ ✌️ ✍️ ✨…) passam normal, como o "•": a mensagem usa só esses,
// e qualquer emoji de 4 bytes digitado pelo cliente é removido antes do envio.
const semEmoji = (t) => t.replace(/[\u{10000}-\u{10FFFF}\u{200D}]/gu, "").replace(/ {2,}/g, " ").replace(/[ \t]+\n/g, "\n").trim();
const linkWhats = (texto) =>
  `https://api.whatsapp.com/send?phone=${CONFIG.whatsapp}&text=${encodeURIComponent(semEmoji(texto))}`;

function ligarWhats() {
  $$("[data-whats]").forEach((a) => {
    a.href = linkWhats(a.dataset.whats);
    a.target = "_blank";
    a.rel = "noopener";
  });
  const n = CONFIG.whatsapp.replace(/^55/, "");
  const visivel = `(${n.slice(0, 2)}) ${n.slice(2, 7)}-${n.slice(7)}`;
  $$("[data-tel-visivel]").forEach((el) => (el.textContent = visivel));
  $$("[data-ano]").forEach((el) => (el.textContent = new Date().getFullYear()));
}

/* ---------- Topo: some ao descer, volta ao subir ---------- */
function topo() {
  const t = $("[data-topo]");
  const flut = $(".flutuante");
  let ultimo = scrollY;
  let pedido = false;
  const atualizar = () => {
    const y = scrollY;
    const abriuMenu = $("[data-menu-botao]").getAttribute("aria-expanded") === "true";
    t.classList.toggle("solido", y > innerHeight * 0.6);
    if (!abriuMenu) t.classList.toggle("escondido", y > ultimo && y > 240);
    flut.classList.toggle("visivel", y > innerHeight * 0.9);
    ultimo = y;
    pedido = false;
  };
  addEventListener("scroll", () => { if (!pedido) { pedido = true; requestAnimationFrame(atualizar); } }, { passive: true });
  atualizar();

  const botao = $("[data-menu-botao]");
  const gaveta = $("[data-gaveta]");
  const alternar = (abrir) => {
    botao.setAttribute("aria-expanded", String(abrir));
    botao.setAttribute("aria-label", abrir ? T.menuFechar : T.menuAbrir);
    gaveta.hidden = !abrir;
    document.documentElement.style.overflow = abrir ? "hidden" : "";
    if (abrir) t.classList.remove("escondido");
    window.__lenis?.[abrir ? "stop" : "start"]();
  };
  botao.addEventListener("click", () => alternar(botao.getAttribute("aria-expanded") !== "true"));
  $$("a", gaveta).forEach((a) => a.addEventListener("click", () => alternar(false)));
  addEventListener("keydown", (e) => { if (e.key === "Escape" && !gaveta.hidden) alternar(false); });
}

/* ---------- Vídeos de fundo: só carregam perto da tela ---------- */
function videos() {
  const lista = $$("[data-video-fundo]");
  if (!lista.length || !("IntersectionObserver" in window)) return;
  const celular = matchMedia("(max-width: 767px)").matches;
  const io = new IntersectionObserver((entradas) => {
    for (const { target: v, isIntersecting } of entradas) {
      if (isIntersecting) {
        if (!v.src) {
          v.src = (celular ? v.dataset.mobile : v.dataset.desktop) || "";
          v.addEventListener("playing", () => v.classList.add("tocando"), { once: true });
        }
        if (!reduzido) v.play().catch(() => {});
      } else if (v.src) {
        v.pause();
      }
    }
  }, { rootMargin: "300px 0px" });

  // O vídeo do topo entra primeiro; o resto espera a página ficar ociosa.
  const doTopo = lista.filter((v) => v.closest("[data-hero-midia]"));
  const resto = lista.filter((v) => !doTopo.includes(v));
  doTopo.forEach((v) => io.observe(v));
  const depois = () => resto.forEach((v) => io.observe(v));
  const ocioso = () => ("requestIdleCallback" in window ? requestIdleCallback(depois, { timeout: 1500 }) : setTimeout(depois, 600));
  document.readyState === "complete" ? ocioso() : addEventListener("load", ocioso, { once: true });
}

/* ---------- Prévia de vídeo que segue o mouse (Elementos) ---------- */
function previa() {
  const caixa = $("[data-previa]");
  if (!caixa || !desktopFino()) return;
  const video = $("video", caixa);
  let x = 0, y = 0, cx = 0, cy = 0, rodando = false;
  const loop = () => {
    cx += (x - cx) * 0.14;
    cy += (y - cy) * 0.14;
    caixa.style.transform = `translate(${cx - 115}px, ${cy - 172}px) rotate(${(x - cx) * 0.04}deg)`;
    if (rodando) requestAnimationFrame(loop);
  };
  $$("[data-elemento]").forEach((li) => {
    li.addEventListener("mouseenter", (e) => {
      if (!video.src.endsWith(li.dataset.preview)) video.src = li.dataset.preview;
      video.play().catch(() => {});
      if (!rodando) { cx = x = e.clientX; cy = y = e.clientY; rodando = true; loop(); }
      caixa.classList.add("ativa");
    });
    li.addEventListener("mousemove", (e) => { x = e.clientX; y = e.clientY; });
    li.addEventListener("mouseleave", () => {
      caixa.classList.remove("ativa");
      setTimeout(() => { if (!caixa.classList.contains("ativa")) { rodando = false; video.pause(); } }, 450);
    });
  });
}

/* ---------- Reserva: monta a mensagem do WhatsApp ---------- */
function reserva() {
  const form = $("[data-form]");
  const fichas = $("[data-fichas]");
  const campoPessoas = $('[data-campo="pessoas"]');
  const campoData = $('[data-campo="data"]');
  const previaMsg = $("[data-previa-msg]");
  const total = $("[data-total]");
  const aviso = $("[data-aviso]");
  const escolhidos = new Set();
  let pessoas = 2;

  const moedaBR = new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL", minimumFractionDigits: 0, maximumFractionDigits: 2 });
  // em inglês: R$ com separadores ingleses (R$ 1,400 · R$ 149.99); em pt/es: formato brasileiro (R$ 1.400 · R$ 149,99)
  const numeroEN = new Intl.NumberFormat("en-US", { minimumFractionDigits: 0, maximumFractionDigits: 2 });
  const moeda = { format: (v) => {
    const valor = Math.round(v * 100) / 100;
    return EN ? `R$ ${numeroEN.format(valor).replace(/\.(\d)$/, ".$10")}` : moedaBR.format(valor).replace(/,(\d)$/, ",$10");
  } };
  const check = '<svg viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" d="m5 12.5 4.5 4.5L19 7.5"/></svg>';

  fichas.innerHTML = PASSEIOS.map((p) => `
    <button type="button" class="ficha" data-ficha="${p.id}" aria-pressed="false" style="--tom:${p.tom}">
      <span class="ficha__marca">${check}</span>
      <b>${p.nome}</b>
      <small>${p.elemento} · ${p.preco == null ? T.consulta : `${p.tabela ? T.aPartir : ""}${moeda.format(p.preco)}/${p.rotulo || T.pessoa}`}</small>
    </button>`).join("");

  // data mínima = hoje (fuso de Arraial)
  campoData.min = new Date().toLocaleDateString("sv-SE", { timeZone: "America/Sao_Paulo" });

  const valorDe = (p) => {
    if (p.preco == null) return 0;
    if (p.unidade === "pessoa") return p.preco * pessoas;
    const veiculos = Math.ceil(pessoas / p.capacidade);
    if (!p.tabela) return p.preco * veiculos;
    // divide o grupo da forma mais equilibrada entre os bugres (ex.: 5 pessoas = 3 + 2)
    let soma = 0;
    for (let i = 0; i < veiculos; i++) {
      const nele = Math.floor(pessoas / veiculos) + (i < pessoas % veiculos ? 1 : 0);
      soma += p.tabela[Math.max(2, nele)];
    }
    return soma;
  };
  const taxasDe = (lista) => [...new Set(lista.filter((p) => p.taxa).map((p) => p.taxa))];
  // dd/mm/aaaa em pt e es; em inglês, por extenso (4 May 2027) para não confundir dia e mês
  const formatarData = (iso) => {
    if (!iso) return "";
    const [ano, mes, dia] = iso.split("-");
    if (!EN) return [dia, mes, ano].join("/");
    const data = new Date(Date.UTC(Number(ano), Number(mes) - 1, Number(dia)));
    return new Intl.DateTimeFormat("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }).format(data);
  };
  const dataPassada = () => Boolean(campoData.value) && campoData.value < campoData.min;

  function mensagem() {
    const nome = $('[data-campo="nome"]').value.trim();
    const obs = $('[data-campo="obs"]').value.trim();
    const lista = PASSEIOS.filter((p) => escolhidos.has(p.id));
    const linhas = [T.ola, ""];
    if (nome) linhas.push(T.sou(nome));
    if (lista.length) {
      linhas.push(lista.length > 1 ? T.reservarVarios : T.reservarUm);
      lista.forEach((p) => linhas.push(`✅ ${p.nome}`));
    } else {
      linhas.push(T.reservarAlgum);
    }
    linhas.push("");
    linhas.push(`⏰ *${T.data}:* ${formatarData(campoData.value) || T.aCombinarData}`);
    linhas.push(`✌️ *${T.pessoas}:* ${pessoas}`);
    if (obs) linhas.push(`✍️ *${T.obs}:* ${obs}`);
    const comPreco = lista.filter((p) => p.preco != null);
    const consulta = lista.filter((p) => p.preco == null);
    if (lista.length) linhas.push("");
    if (comPreco.length) linhas.push(`✨ ${T.estimativa}: ${moeda.format(comPreco.reduce((s, p) => s + valorDe(p), 0))}`);
    if (consulta.length) linhas.push(`❓ ${T.valorCombinar}: ${consulta.map((p) => p.nome).join(", ")}`);
    const taxas = taxasDe(lista);
    if (taxas.length) linhas.push(`⚓ ${T.aParte}: ${taxas.join(" · ")}`);
    return semEmoji(linhas.join("\n"));
  }

  function atualizar() {
    const lista = PASSEIOS.filter((p) => escolhidos.has(p.id));
    const comPreco = lista.filter((p) => p.preco != null);
    total.textContent = !lista.length ? "—" : comPreco.length ? moeda.format(comPreco.reduce((s, p) => s + valorDe(p), 0)) : T.aCombinar;
    previaMsg.textContent = mensagem();
    previaMsg.classList.remove("digitando"); void previaMsg.offsetWidth; previaMsg.classList.add("digitando");
    $$("[data-ficha]").forEach((b) => b.setAttribute("aria-pressed", String(escolhidos.has(b.dataset.ficha))));
    $$("[data-quero]").forEach((b) => {
      const sim = escolhidos.has(b.dataset.quero);
      b.setAttribute("aria-pressed", String(sim));
      $("span", b).textContent = sim ? T.naReserva : T.queroEsse;
    });
    aviso.textContent = dataPassada() ? T.dataPassada : (lista.length ? "" : aviso.textContent);
  }

  window.__alternarPasseio = (id, forcar) => {
    const ligar = forcar ?? !escolhidos.has(id);
    ligar ? escolhidos.add(id) : escolhidos.delete(id);
    atualizar();
    const ficha = $(`[data-ficha="${id}"]`);
    if (ligar && ficha) { ficha.classList.remove("pulso"); void ficha.offsetWidth; ficha.classList.add("pulso"); }
    return ligar;
  };

  fichas.addEventListener("click", (e) => {
    const b = e.target.closest("[data-ficha]");
    if (b) window.__alternarPasseio(b.dataset.ficha);
  });

  $$("[data-pessoas]").forEach((b) => b.addEventListener("click", () => {
    pessoas = Math.min(30, Math.max(1, pessoas + Number(b.dataset.pessoas)));
    campoPessoas.textContent = pessoas;
    atualizar();
  }));
  form.addEventListener("input", atualizar);

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    if (dataPassada()) {
      aviso.textContent = T.dataPassada;
      campoData.focus();
      return;
    }
    if (!escolhidos.size) {
      aviso.textContent = T.escolha;
      fichas.scrollIntoView({ behavior: "smooth", block: "center" });
      return;
    }
    window.open(linkWhats(mensagem()), "_blank", "noopener");
  });

  // Botões "Quero esse" dos cards
  $$("[data-quero]").forEach((b) => b.addEventListener("click", () => {
    const ligou = window.__alternarPasseio(b.dataset.quero);
    const p = PASSEIOS.find((x) => x.id === b.dataset.quero);
    avisar(ligou ? T.entrou(p.nome) : T.saiu(p.nome), ligou);
  }));
  // Links que já chegam com um passeio marcado
  $$("[data-pre]").forEach((a) => a.addEventListener("click", () => window.__alternarPasseio(a.dataset.pre, true)));

  atualizar();
}

/* ---------- Aviso flutuante ---------- */
let avisoTimer;
function avisar(texto, comLink) {
  let t = $(".aviso-flutuante");
  if (!t) {
    t = document.createElement("div");
    t.className = "aviso-flutuante";
    t.setAttribute("role", "status");
    document.body.appendChild(t);
  }
  t.innerHTML = `<svg><use href="#flor"/></svg><span></span>${comLink ? `<a href="#reservar">${T.verReserva}</a>` : ""}`;
  $("span", t).textContent = texto;
  const link = $("a", t);
  if (link) link.addEventListener("click", (e) => { e.preventDefault(); irPara("#reservar"); t.classList.remove("visivel"); });
  requestAnimationFrame(() => t.classList.add("visivel"));
  clearTimeout(avisoTimer);
  avisoTimer = setTimeout(() => t.classList.remove("visivel"), 3600);
}

function irPara(alvo) {
  const el = typeof alvo === "string" ? $(alvo) : alvo;
  if (!el) return;
  if (window.__lenis) window.__lenis.scrollTo(el, { offset: -20 });
  else el.scrollIntoView({ behavior: reduzido ? "auto" : "smooth" });
}

/* ---------- Profundímetro ---------- */
function profundidade() {
  const secao = $("[data-fundo]");
  if (!secao) return;
  const valor = $("[data-profundidade]");
  const paradas = $$("[data-parada]");
  const MAX = 22;
  let pedido = false;
  const atualizar = () => {
    const r = secao.getBoundingClientRect();
    const total = r.height - innerHeight;
    const p = Math.min(1, Math.max(0, -r.top / total));
    secao.style.setProperty("--p", p.toFixed(4));
    const m = Math.round(p * MAX);
    valor.textContent = m;
    let ativa = paradas[0];
    paradas.forEach((el) => { if (m >= Number(el.dataset.parada)) ativa = el; });
    paradas.forEach((el) => el.classList.toggle("ativa", el === ativa));
    pedido = false;
  };
  addEventListener("scroll", () => { if (!pedido) { pedido = true; requestAnimationFrame(atualizar); } }, { passive: true });
  addEventListener("resize", atualizar);
  atualizar();
  bolhas(secao);
}

function bolhas(secao) {
  const canvas = $("[data-bolhas]", secao);
  if (!canvas || reduzido) return;
  const ctx = canvas.getContext("2d");
  let w, h, dpr, itens = [], ativo = false;
  const medir = () => {
    dpr = Math.min(2, devicePixelRatio || 1);
    w = canvas.clientWidth; h = canvas.clientHeight;
    canvas.width = w * dpr; canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const n = Math.round(Math.min(70, w / 22));
    itens = Array.from({ length: n }, () => nova(true));
  };
  const nova = (qualquer) => ({
    x: Math.random() * w,
    y: qualquer ? Math.random() * h : h + 20,
    r: 1 + Math.random() * 5.5,
    v: 0.35 + Math.random() * 1.2,
    f: Math.random() * Math.PI * 2,
  });
  const quadro = () => {
    if (!ativo) return;
    ctx.clearRect(0, 0, w, h);
    for (const b of itens) {
      b.y -= b.v; b.f += 0.02; b.x += Math.sin(b.f) * 0.4;
      if (b.y < -20) Object.assign(b, nova(false));
      ctx.beginPath();
      ctx.arc(b.x, b.y, b.r, 0, Math.PI * 2);
      ctx.strokeStyle = `rgba(220, 255, 250, ${0.18 + b.r / 18})`;
      ctx.lineWidth = 1;
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(b.x - b.r * 0.35, b.y - b.r * 0.35, b.r * 0.25, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(255,255,255,.5)";
      ctx.fill();
    }
    requestAnimationFrame(quadro);
  };
  medir();
  addEventListener("resize", medir);
  new IntersectionObserver(([e]) => {
    const era = ativo; ativo = e.isIntersecting;
    if (ativo && !era) quadro();
  }).observe(secao);
}

/* ---------- Vitrine: barra de progresso no celular (rolagem nativa) ---------- */
function progressoNativo() {
  const janela = $("[data-vitrine-janela]");
  const barra = $("[data-vitrine-progresso]");
  janela.addEventListener("scroll", () => {
    if (document.querySelector(".vitrine-ativa")) return;
    const max = janela.scrollWidth - janela.clientWidth;
    barra.style.transform = `scaleX(${max > 0 ? janela.scrollLeft / max : 0})`;
  }, { passive: true });
}

/* =========================================================
   GSAP: abertura, revelações e cenas presas na rolagem
   ========================================================= */
function animar() {
  const html = document.documentElement;
  if (!temGsap || reduzido) {
    html.classList.remove("anima");
    $("[data-abertura]")?.remove();
    return;
  }
  const { gsap, ScrollTrigger } = window;
  // Recarregar no meio da página bagunça as cenas fixadas: sempre começa do topo.
  ScrollTrigger.clearScrollMemory("manual");
  if (!location.hash) scrollTo({ top: 0, left: 0, behavior: "instant" });
  gsap.registerPlugin(ScrollTrigger);
  if (window.SplitText) gsap.registerPlugin(window.SplitText);
  const ease = "expo.out";
  // Tempo real: a abertura dura ~2 s mesmo em aparelho lento (sem "esticar" o relógio).
  gsap.ticker.lagSmoothing(0);

  // Rolagem suave só no desktop com mouse
  if (window.Lenis && desktopFino()) {
    const lenis = new window.Lenis({ lerp: 0.1 });
    window.__lenis = lenis;
    lenis.on("scroll", ScrollTrigger.update);
    gsap.ticker.add((t) => lenis.raf(t * 1000));
  }

  // --- Abertura + hero ---
  const abertura = $("[data-abertura]");
  const tl = gsap.timeline({ defaults: { ease } });
  tl.to(".abertura__flor", { scale: 1.25, rotate: 200, duration: 0.9, ease: "power2.inOut" })
    .to(abertura, { yPercent: -100, duration: 1.1, ease: "expo.inOut" }, "+=0.05")
    .add(() => abertura.remove())
    .from(".hero__poster, .hero__midia video", { scale: 1.1, duration: 2.2 }, "<0.1")
    .to(".hero__titulo .linha > span", { y: 0, duration: 1.4, stagger: 0.11 }, "<0.25")
    .to("[data-hero-item]", { opacity: 1, duration: 1.2, stagger: 0.08 }, "<0.45")
    .from("[data-hero-item]", { y: 20, duration: 1.2, stagger: 0.08, clearProps: "transform" }, "<");
  window.__animou = true;

  // Hero: vídeo afunda devagar e o texto sobe um pouco ao rolar
  gsap.to(".hero__midia", { yPercent: 18, ease: "none", scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true } });
  gsap.to(".hero__conteudo", { yPercent: -12, opacity: 0.2, ease: "none", scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true } });

  // --- Aparecer ---
  const itens = gsap.utils.toArray("[data-aparecer]");
  ScrollTrigger.batch(itens, {
    start: "top 90%", once: true,
    onEnter: (lote) => gsap.to(lote, { opacity: 1, y: 0, duration: 1.3, ease, stagger: 0.09 }),
  });

  // --- Títulos linha a linha ---
  if (window.SplitText) {
    gsap.utils.toArray("[data-titulo-secao]").forEach((el) => {
      window.SplitText.create(el, {
        type: "lines", mask: "lines", linesClass: "linha-s", autoSplit: true,
        onSplit: (self) => gsap.from(self.lines, {
          yPercent: 108, duration: 1.3, ease, stagger: 0.09,
          scrollTrigger: { trigger: el, start: "top 88%", once: true },
        }),
      });
    });
  }

  // --- Elementos: a palavra se preenche com a cor conforme rola ---
  gsap.utils.toArray("[data-elemento]").forEach((li) => {
    gsap.fromTo($("[data-preencher]", li), { "--fill": "0%" }, {
      "--fill": "100%", ease: "none",
      scrollTrigger: { trigger: li, start: "top 88%", end: "top 45%", scrub: 0.6 },
    });
  });

  // --- Vitrine horizontal presa (desktop) ---
  const secao = $("[data-vitrine]");
  const palco = $("[data-vitrine-palco]");
  const janela = $("[data-vitrine-janela]");
  const trilho = $("[data-vitrine-trilho]");
  const barra = $("[data-vitrine-progresso]");
  gsap.matchMedia().add("(min-width: 1024px)", () => {
    secao.classList.add("vitrine-ativa");
    const distancia = () => Math.max(0, trilho.scrollWidth - janela.clientWidth + parseFloat(getComputedStyle(janela).paddingLeft) * 2);
    const cena = gsap.timeline({
      scrollTrigger: { trigger: palco, start: "top top", end: () => `+=${distancia()}`, pin: true, scrub: 0.7, invalidateOnRefresh: true },
    });
    cena.to(trilho, { x: () => -distancia(), ease: "none" }, 0)
        .fromTo(barra, { scaleX: 0 }, { scaleX: 1, ease: "none" }, 0);
    $$(".card__midia", trilho).forEach((m) => cena.fromTo(m, { xPercent: -4 }, { xPercent: 4, ease: "none" }, 0));
    return () => secao.classList.remove("vitrine-ativa");
  });

  // --- Imersão: o vídeo abre do card até a tela inteira ---
  const jan = $("[data-expandir]");
  const inicio = getComputedStyle(jan).clipPath;
  gsap.fromTo(jan, { clipPath: inicio }, {
    clipPath: "inset(0% 0% round 0px)", ease: "none",
    scrollTrigger: { trigger: ".imersao", start: "top 85%", end: "top 5%", scrub: true },
  });
  gsap.fromTo(".imersao__janela video, .imersao__janela img", { scale: 1.08 }, {
    scale: 1, ease: "none",
    scrollTrigger: { trigger: ".imersao", start: "top bottom", end: "bottom top", scrub: true },
  });

  // --- Máscaras (cortina de baixo pra cima) ---
  gsap.utils.toArray("[data-mascara]").forEach((el) => {
    gsap.timeline({ scrollTrigger: { trigger: el, start: "top 82%", once: true } })
      .fromTo(el, { clipPath: "inset(100% 0% 0% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 1.5, ease })
      .from($$("img, video, iframe", el), { scale: 1.15, duration: 1.9, ease }, 0);
  });

  // --- Parallax ---
  gsap.utils.toArray("[data-parallax]").forEach((el) => {
    gsap.fromTo(el, { yPercent: -7, rotate: -6 }, {
      yPercent: 7, rotate: 6, ease: "none",
      scrollTrigger: { trigger: el.parentElement, start: "top bottom", end: "bottom top", scrub: true },
    });
  });

  // --- Contadores ---
  gsap.utils.toArray("[data-contador]").forEach((el) => {
    const alvo = Number(el.dataset.contador);
    const o = { n: 0 };
    el.textContent = "0";
    gsap.to(o, {
      n: alvo, duration: 1.6, ease: "power2.out",
      onUpdate: () => (el.textContent = Math.round(o.n)),
      scrollTrigger: { trigger: el, start: "top 90%", once: true },
    });
  });

  // Recalcula depois que fontes e imagens assentam
  document.fonts?.ready.then(() => ScrollTrigger.refresh());
  addEventListener("load", () => ScrollTrigger.refresh());
}

/* ---------- Links internos sem Lenis (ex.: "Ver os 6 passeios") ---------- */
/* ---------- Selo: o texto ocupa a volta inteira, em qualquer navegador ---------- */
// (o Firefox ignora textLength no textPath, então medimos e ajustamos o espaçamento)
function ajustarSelo() {
  const caminho = $("[data-selo-texto]");
  if (!caminho) return;
  const texto = caminho.parentNode;
  const volta = 2 * Math.PI * 78; // raio do círculo do selo
  const letras = [...caminho.textContent].length;
  const medir = () => {
    texto.style.letterSpacing = "0px";
    const largura = texto.getComputedTextLength();
    if (largura) texto.style.letterSpacing = `${Math.max(0, (volta - largura) / letras)}px`;
  };
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(medir);
  addEventListener("resize", medir, { passive: true });
}

function ancoras() {
  $$('a[href^="#"]').forEach((a) => {
    const id = a.getAttribute("href");
    if (id.length < 2 || a.hasAttribute("data-whats")) return;
    a.addEventListener("click", (e) => {
      const alvo = $(id);
      if (!alvo) return;
      e.preventDefault();
      irPara(alvo);
      history.replaceState(null, "", id);
    });
  });
}

/* ---------- Informações dos cards ----------
   Desktop: o painel abre com o mouse (CSS). Celular: botão "Informações".
   O texto diminui um pouco quando não cabe no card, para não precisar rolar. */
function infoCards() {
  const cards = $$(".card").filter((c) => $("[data-info-painel]", c));
  const marcar = (card, aberto) => {
    card.classList.toggle("info-aberta", aberto);
    const b = $("[data-info]", card);
    b.setAttribute("aria-expanded", aberto);
    $("span", b).textContent = aberto ? T.fecharInfo : T.info;
  };
  cards.forEach((card) => $("[data-info]", card).addEventListener("click", () => {
    const abrir = !card.classList.contains("info-aberta");
    cards.forEach((c) => c !== card && c.classList.contains("info-aberta") && marcar(c, false));
    marcar(card, abrir);
  }));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") cards.forEach((c) => c.classList.contains("info-aberta") && marcar(c, false));
  });

  const caber = () => cards.forEach((card) => {
    const painel = $("[data-info-rolagem]", card), pe = $(".card__pe", card);
    card.style.setProperty("--pe-h", `${pe.offsetHeight + parseFloat(getComputedStyle(pe.parentElement).paddingBottom)}px`);
    let escala = 1;
    painel.style.setProperty("--escala", escala);
    while (painel.scrollHeight > painel.clientHeight + 1 && escala > 0.8) {
      escala = +(escala - 0.03).toFixed(2);
      painel.style.setProperty("--escala", escala);
    }
    // ainda não coube (tela baixa): o painel rola com a roda do mouse, sem o Lenis segurar
    painel.toggleAttribute("data-lenis-prevent", painel.scrollHeight > painel.clientHeight + 1);
  });
  caber();
  if (document.fonts) document.fonts.ready.then(caber);
  let espera;
  addEventListener("resize", () => { clearTimeout(espera); espera = setTimeout(caber, 200); });
  window.__caberInfo = caber;
}

/* ---------- Início ---------- */
ligarWhats();
topo();
videos();
previa();
reserva();
profundidade();
progressoNativo();
animar();
ancoras();
ajustarSelo();
infoCards();
