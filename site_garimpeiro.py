import base64
import html
import math
import os
import re
from datetime import datetime

import streamlit as st
import streamlit.components.v1 as components

# --- Configuração ---
st.set_page_config(page_title="Vitrine do Garimpeiro", page_icon="💎", layout="wide")

COR_PRINCIPAL = "#155EEF"
ARQUIVO_OFERTAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "historico_postagens_teste.txt")
ARQUIVO_LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png")
ID_ANALYTICS = "G-3RBXX5TFM3"
ITENS_POR_PAGINA = 15

# Mantém o ID do Google Analytics fornecido no código original.
components.html(
    f"""
    <script async src="https://www.googletagmanager.com/gtag/js?id={ID_ANALYTICS}"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', '{ID_ANALYTICS}');
    </script>
    """,
    height=0,
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    :root { --azul:#155EEF; --tinta:#172033; --muted:#6F7788; }
    .stApp { background:#F7F8FB; color:var(--tinta); font-family:'DM Sans',sans-serif; }
    [data-testid="stHeader"] { background:rgba(255,255,255,.94); }
    [data-testid="stToolbar"] { right:1rem; }
    .block-container { max-width:1320px; padding-top:1.2rem; padding-bottom:3rem; }
    h1,h2,h3 { font-family:'Manrope','DM Sans',sans-serif; letter-spacing:-.035em; }
    .brand-bar { display:flex; align-items:center; justify-content:space-between; gap:20px; padding:8px 0 17px; border-bottom:1px solid #E8EBF0; }
    .brand-lockup { display:flex; align-items:center; gap:11px; }
    .brand-mark { width:43px; height:43px; display:grid; place-items:center; border-radius:14px; color:#fff; background:linear-gradient(145deg,#2877FF,#1553DC); font-size:22px; box-shadow:0 5px 14px #155eef2a; }
    .brand-name { color:#17233B; font:800 19px/1.1 'Manrope',sans-serif; letter-spacing:-.8px; }
    .brand-sub { display:block; margin-top:4px; color:#8993A5; font:700 8px/1 'DM Sans',sans-serif; letter-spacing:1.4px; }
    .social-nav { display:flex; flex-wrap:wrap; gap:8px; }
    .social-nav a { display:inline-flex; align-items:center; gap:7px; padding:9px 12px; border:1px solid #E5EAF2; border-radius:9px; color:#536176!important; background:#fff; font-size:11px; font-weight:700; text-decoration:none!important; transition:.18s; }
    .social-nav a:hover { border-color:#B9D0FA; color:#155EEF!important; background:#F5F8FF; }
    .hero { position:relative; display:flex; align-items:center; min-height:300px; margin:23px 0 20px; padding:36px clamp(22px,5vw,66px); overflow:hidden; border:1px solid #DFEAFE; border-radius:18px; background:linear-gradient(115deg,#EDF4FF 0%,#EAF2FF 58%,#E2EDFF 100%); }
    .hero-copy { position:relative; z-index:1; max-width:690px; }
    .hero-label { display:inline-flex; align-items:center; gap:7px; padding:7px 10px; border:1px solid #D8E6FC; border-radius:7px; color:#2D64C3; background:#FFFFFFB8; font-size:9px; font-weight:800; letter-spacing:1px; }
    .hero h1 { max-width:690px; margin:15px 0 10px; color:#19243A; font-size:clamp(32px,4.6vw,51px); font-weight:800; line-height:1.08; }
    .hero h1 span { color:var(--azul); }
    .hero p { max-width:500px; margin:0; color:#5D687A; font-size:13px; line-height:1.75; }
    .hero-links { display:flex; flex-wrap:wrap; gap:10px; margin-top:19px; }
    .hero-links a { display:inline-flex; align-items:center; gap:8px; padding:11px 15px; border:1px solid #D4E2F9; border-radius:9px; color:#2857A6!important; background:#FFFFFFB8; font-size:11px; font-weight:700; text-decoration:none!important; }
    .hero-links a:first-child { border-color:var(--azul); color:#fff!important; background:var(--azul); }
    .hero-gem { position:absolute; right:8%; top:50%; transform:translateY(-50%) rotate(-9deg); width:190px; height:190px; display:grid; place-items:center; border:10px solid #FFFFFFAE; border-radius:37px; color:#fff; background:linear-gradient(145deg,#2475FF,#1551CE); box-shadow:0 24px 50px #2858A329; font-size:92px; }
    .trust-row { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin:0 0 35px; padding:13px 10px; border:1px solid #ECEFF4; border-radius:13px; background:#fff; }
    .trust-item { display:flex; align-items:center; justify-content:center; gap:9px; color:#43516A; font-size:10px; font-weight:700; }
    .trust-item span { display:grid; place-items:center; width:30px; height:30px; border-radius:9px; color:#155EEF; background:#F0F5FF; font-size:15px; }
    .section-eyebrow { color:#3271D8; font-size:9px; font-weight:800; letter-spacing:1px; }
    .section-subtitle { margin-top:-7px; color:#788293; font-size:12px; }
    .offer-card { height:100%; overflow:hidden; margin:0 0 18px; border:1px solid #E9EDF3; border-radius:13px; background:#fff; box-shadow:0 2px 8px #1A2B4608; transition:transform .18s,box-shadow .18s; }
    .offer-card:hover { transform:translateY(-3px); box-shadow:0 12px 25px #182E530F; }
    .offer-photo-wrap { position:relative; height:190px; display:flex; align-items:center; justify-content:center; overflow:hidden; background:#F3F5F8; }
    .offer-photo { width:100%; height:100%; object-fit:cover; }
    .discount-pill { position:absolute; left:10px; top:10px; padding:6px 8px; border-radius:6px; color:#193458; background:#FFDB80; font-size:10px; font-weight:800; }
    .category-pill { position:absolute; bottom:10px; left:10px; padding:5px 8px; border-radius:5px; color:#4A566A; background:#FFFFFFE8; font-size:9px; font-weight:700; }
    .offer-body { padding:13px 14px 14px; }
    .offer-id { color:#919AAA; font-size:9px; font-weight:700; letter-spacing:.3px; }
    .offer-title { min-height:39px; margin:5px 0 9px; color:#273247; font-size:12px; font-weight:700; line-height:1.5; }
    .old-price { color:#A1A8B4; font-size:10px; text-decoration:line-through; }
    .new-price { margin-top:1px; color:#152D54; font:800 20px/1.3 'Manrope',sans-serif; }
    .store-cta { display:flex; align-items:center; justify-content:center; gap:7px; margin-top:11px; padding:10px; border:1px solid #DFE9FA; border-radius:8px; color:#2355A7!important; background:#F2F6FE; font-size:10px; font-weight:800; text-decoration:none!important; }
    .store-cta:hover { color:#fff!important; border-color:#155EEF; background:#155EEF; }
    .empty-state { padding:40px 20px; border:1px dashed #DDE4EF; border-radius:13px; color:#738095; background:#fff; text-align:center; }
    .page-status { padding-top:7px; color:#808A9A; text-align:center; font-size:11px; }
    .community { display:flex; align-items:center; justify-content:space-between; gap:18px; margin:28px 0 24px; padding:21px 24px; border:1px solid #D6E5FF; border-radius:15px; background:linear-gradient(110deg,#EFF5FF,#E6EFFF); }
    .community h3 { margin:0 0 5px; color:#1E2B43; font-size:19px; }
    .community p { margin:0; color:#68758A; font-size:11px; }
    .community a { white-space:nowrap; padding:11px 14px; border-radius:9px; color:#fff!important; background:#155EEF; font-size:10px; font-weight:800; text-decoration:none!important; }
    .footer { display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px; padding-top:16px; border-top:1px solid #E9EDF2; color:#9098A5; font-size:10px; }
    @media(max-width:760px) {
      .block-container { padding:1rem 1rem 2rem; }
      .brand-bar { align-items:flex-start; flex-direction:column; }
      .hero { min-height:260px; padding:27px 22px; }
      .hero h1 { max-width:500px; font-size:34px; }
      .hero-gem { right:-37px; top:auto; bottom:-47px; width:145px; height:145px; opacity:.15; font-size:72px; }
      .trust-row { grid-template-columns:1fr; gap:8px; padding:12px; }
      .trust-item { justify-content:flex-start; }
      .offer-photo-wrap { height:155px; }
      .offer-body { padding:10px; }
      .offer-title { font-size:11px; }
      .new-price { font-size:18px; }
      .community { align-items:flex-start; flex-direction:column; padding:18px; }
      .community h3 { font-size:17px; }
    }
    @media(max-width:390px) { .offer-photo-wrap { height:125px; } .offer-body { padding:8px; } .offer-title { font-size:10px; } }
    </style>
    """,
    unsafe_allow_html=True,
)


def escapar(valor):
    return html.escape(str(valor or ""), quote=True)


def formatar_preco(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def ler_preco(valor):
    texto = str(valor or "").strip().replace("R$", "").replace(" ", "")
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    return float(texto)


def inferir_categoria(nome):
    texto = nome.casefold()
    if re.search(r"caf[eé]|cozinha|panela|liquidificador|aspirador", texto):
        return "Casa & Cozinha"
    if re.search(r"t[eê]nis|sapato|sapatilha", texto):
        return "Tênis"
    if re.search(r"fitness|corrida|academia|esportivo|smartwatch|rel[oó]gio inteligente", texto):
        return "Fitness"
    if re.search(r"beleza|perfume|creme|maquiagem", texto):
        return "Beleza"
    return "Tecnologia"


def data_ordenavel(valor):
    texto = str(valor or "").strip()
    for fmt in ("%d/%m/%Y %H:%M", "%d/%m/%Y", "%d/%m/%y %H:%M", "%d/%m/%y"):
        try:
            return datetime.strptime(texto, fmt).timestamp()
        except ValueError:
            pass
    try:
        return datetime.fromisoformat(texto.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return 0


def carregar_ofertas():
    ofertas = []
    if not os.path.exists(ARQUIVO_OFERTAS):
        return ofertas
    with open(ARQUIVO_OFERTAS, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            partes = linha.rstrip("\n\r").split("|")
            if len(partes) < 8:
                continue
            try:
                preco_de = ler_preco(partes[6])
                preco_por = ler_preco(partes[7])
                nome = partes[3].strip()
                if not nome or preco_por < 0:
                    continue
                desconto = round(((preco_de - preco_por) / preco_de) * 100) if preco_de > 0 else 0
                link = partes[4].strip()
                foto = partes[5].strip()
                ofertas.append({
                    "id": partes[0].strip(),
                    "data": partes[1].strip(),
                    "nome": nome,
                    "link": link if link.startswith(("https://", "http://")) else "#ofertas",
                    "foto": foto if foto.startswith(("https://", "http://")) else "",
                    "preco_de": preco_de,
                    "preco_por": preco_por,
                    "desconto": desconto,
                    "categoria": inferir_categoria(nome),
                })
            except (ValueError, IndexError):
                continue
    return ofertas


def logo_html():
    if os.path.exists(ARQUIVO_LOGO):
        try:
            with open(ARQUIVO_LOGO, "rb") as arquivo:
                encoded = base64.b64encode(arquivo.read()).decode("ascii")
            return f'<img src="data:image/png;base64,{encoded}" alt="Logo O Garimpeiro" style="width:43px;height:43px;border-radius:14px;object-fit:cover;">'
        except OSError:
            pass
    return '<div class="brand-mark">💎</div>'


def resetar_pagina():
    st.session_state.pagina_atual = 1


if "pagina_atual" not in st.session_state:
    st.session_state.pagina_atual = 1
if "filtro_ativo" not in st.session_state:
    st.session_state.filtro_ativo = "recentes"
if "ordem_preco" not in st.session_state:
    st.session_state.ordem_preco = "asc"
if "ordem_recentes" not in st.session_state:
    st.session_state.ordem_recentes = "novos"
if "ordem_desconto" not in st.session_state:
    st.session_state.ordem_desconto = "maior"

whatsapp = "https://chat.whatsapp.com/BJpDrJNuQKGDQJVgpV7134"
telegram = "https://t.me/ogarimpoacadinhos"
instagram = "https://www.instagram.com/o_garimpeiro_achadinhos_semana/"

st.markdown(
    f"""
    <div class="brand-bar" id="topo">
      <div class="brand-lockup">{logo_html()}<div class="brand-name">Vitrine do Garimpeiro<span style="color:#155EEF">.</span><span class="brand-sub">ACHADOS & OFERTAS</span></div></div>
      <div class="social-nav">
        <a href="{whatsapp}" target="_blank" rel="noopener noreferrer">🟢 WhatsApp</a>
        <a href="{telegram}" target="_blank" rel="noopener noreferrer">🔵 Telegram</a>
        <a href="{instagram}" target="_blank" rel="noopener noreferrer">📸 Instagram</a>
      </div>
    </div>
    <section class="hero">
      <div class="hero-copy">
        <div class="hero-label">💎 &nbsp;PARA QUEM AMA UM BOM ACHADO</div>
        <h1>Menos tempo procurando.<br><span>Mais motivos para economizar.</span></h1>
        <p>A gente garimpa. Você aproveita. Encontre ofertas que valem a pena e escolha como quer garimpar.</p>
        <div class="hero-links"><a href="#ofertas">Ver ofertas &nbsp;→</a><a href="{whatsapp}" target="_blank" rel="noopener noreferrer">Entrar no grupo &nbsp;↗</a></div>
      </div>
      <div class="hero-gem" aria-hidden="true">💎</div>
    </section>
    <div class="trust-row">
      <div class="trust-item"><span>✧</span> Achados que valem a pena</div>
      <div class="trust-item"><span>⌕</span> Busque por nome ou ID</div>
      <div class="trust-item"><span>♡</span> Você escolhe seus interesses</div>
    </div>
    <div class="section-eyebrow" id="ofertas">✦ &nbsp;ENCONTRE SUA TURMA</div>
    <h2 style="margin:8px 0 10px;color:#1E2A40;font-size:30px;">Seu próximo achado está aqui.</h2>
    <p class="section-subtitle">Busque pelo produto ou ID e filtre para encontrar seu próximo bom negócio.</p>
    """,
    unsafe_allow_html=True,
)

ofertas = carregar_ofertas()
if not ofertas:
    st.markdown(
        '<div class="empty-state"><div style="font-size:28px">🔎</div><h3>Nenhuma oferta encontrada</h3><p>Confira se o arquivo <b>historico_postagens_teste.txt</b> está na mesma pasta do app.</p></div>',
        unsafe_allow_html=True,
    )
else:
    c_busca, c_categoria = st.columns([2, 1])
    with c_busca:
        busca = st.text_input("Buscar por produto ou ID", placeholder="Ex.: fone bluetooth ou #ID 1024", on_change=resetar_pagina, key="busca_ofertas")
    categorias = ["Todas as categorias"] + sorted({oferta["categoria"] for oferta in ofertas})
    with c_categoria:
        categoria = st.selectbox("Categoria", categorias, on_change=resetar_pagina, key="categoria_ofertas")

    c1, c2, c3, c4 = st.columns([1, 1, 1, 2])
    with c1:
        if st.button("✨ Recentes", use_container_width=True, key="ordenar_recentes"):
            if st.session_state.filtro_ativo == "recentes":
                st.session_state.ordem_recentes = "antigos" if st.session_state.ordem_recentes == "novos" else "novos"
            st.session_state.filtro_ativo = "recentes"
            resetar_pagina()
    with c2:
        if st.button("🏷️ Desconto", use_container_width=True, key="ordenar_desconto"):
            if st.session_state.filtro_ativo == "desconto":
                st.session_state.ordem_desconto = "menor" if st.session_state.ordem_desconto == "maior" else "maior"
            st.session_state.filtro_ativo = "desconto"
            resetar_pagina()
    with c3:
        if st.button("💰 Preço", use_container_width=True, key="ordenar_preco"):
            if st.session_state.filtro_ativo == "preco":
                st.session_state.ordem_preco = "desc" if st.session_state.ordem_preco == "asc" else "asc"
            st.session_state.filtro_ativo = "preco"
            resetar_pagina()
    with c4:
        ordem_legenda = {"recentes": "Mais recentes", "desconto": "Desconto", "preco": "Preço"}
        st.markdown(f'<div style="padding:9px 0;text-align:right;color:#778295;font-size:11px">Ordenado por <b>{ordem_legenda[st.session_state.filtro_ativo]}</b></div>', unsafe_allow_html=True)

    termo = (busca or "").strip().casefold()
    filtradas = [
        oferta for oferta in ofertas
        if (not termo or termo in oferta["nome"].casefold() or termo.replace("#id", "").strip() in oferta["id"].casefold())
        and (categoria == "Todas as categorias" or oferta["categoria"] == categoria)
    ]
    if st.session_state.filtro_ativo == "preco":
        filtradas.sort(key=lambda item: item["preco_por"], reverse=(st.session_state.ordem_preco == "desc"))
    elif st.session_state.filtro_ativo == "desconto":
        filtradas.sort(key=lambda item: item["desconto"], reverse=(st.session_state.ordem_desconto == "maior"))
    else:
        filtradas.sort(key=lambda item: data_ordenavel(item["data"]), reverse=(st.session_state.ordem_recentes == "novos"))

    st.markdown(f'<div style="padding:12px 0;color:#818B9A;font-size:10px"><b style="color:#354053">{len(filtradas)}</b> {"oferta encontrada" if len(filtradas)==1 else "ofertas encontradas"}</div>', unsafe_allow_html=True)
    total_paginas = max(1, math.ceil(len(filtradas) / ITENS_POR_PAGINA))
    st.session_state.pagina_atual = min(max(1, st.session_state.pagina_atual), total_paginas)
    inicio = (st.session_state.pagina_atual - 1) * ITENS_POR_PAGINA
    pagina = filtradas[inicio:inicio + ITENS_POR_PAGINA]

    if not pagina:
        st.markdown('<div class="empty-state"><div style="font-size:28px">⌕</div><h3>Nenhum achado por aqui</h3><p>Tente outro nome, ID ou categoria.</p></div>', unsafe_allow_html=True)
    else:
        colunas = st.columns(3, gap="medium")
        for indice, oferta in enumerate(pagina):
            imagem = escapar(oferta["foto"])
            titulo = escapar(oferta["nome"])
            produto_id = escapar(oferta["id"])
            categoria_html = escapar(oferta["categoria"])
            link = escapar(oferta["link"])
            preco_de = formatar_preco(oferta["preco_de"])
            preco_por = formatar_preco(oferta["preco_por"])
            foto_html = f'<img class="offer-photo" src="{imagem}" alt="{titulo}" loading="lazy">' if imagem else '<div class="offer-photo" style="display:grid;place-items:center;color:#7392C4;font-size:54px">💎</div>'
            desconto_html = f'<span class="discount-pill">-{oferta["desconto"]}% OFF</span>' if oferta["desconto"] > 0 else ""
            card = f"""
            <article class="offer-card">
              <div class="offer-photo-wrap">{foto_html}{desconto_html}<span class="category-pill">{categoria_html}</span></div>
              <div class="offer-body">
                <div class="offer-id">ID {produto_id}</div>
                <div class="offer-title">{titulo}</div>
                <div class="old-price">{preco_de}</div>
                <div class="new-price">{preco_por}</div>
                <a class="store-cta" href="{link}" target="_blank" rel="noopener noreferrer">🛒 &nbsp;VER NA LOJA &nbsp;↗</a>
              </div>
            </article>
            """
            with colunas[indice % 3]:
                st.markdown(card, unsafe_allow_html=True)

    if total_paginas > 1:
        st.divider()
        p1, p2, p3, p4, p5 = st.columns([1, 1, 2, 1, 1])
        with p1:
            if st.button("⏪ Primeira", use_container_width=True, disabled=st.session_state.pagina_atual == 1):
                st.session_state.pagina_atual = 1
                st.rerun()
        with p2:
            if st.button("⬅️ Anterior", use_container_width=True, disabled=st.session_state.pagina_atual == 1):
                st.session_state.pagina_atual -= 1
                st.rerun()
        with p3:
            st.markdown(f'<div class="page-status">Página {st.session_state.pagina_atual} de {total_paginas}</div>', unsafe_allow_html=True)
        with p4:
            if st.button("Próxima ➡️", use_container_width=True, disabled=st.session_state.pagina_atual == total_paginas):
                st.session_state.pagina_atual += 1
                st.rerun()
        with p5:
            if st.button("Última ⏩", use_container_width=True, disabled=st.session_state.pagina_atual == total_paginas):
                st.session_state.pagina_atual = total_paginas
                st.rerun()

st.markdown(
    f"""
    <section class="community">
      <div><div class="section-eyebrow">ACHOU, COMPARTILHOU, ECONOMIZOU</div>
      <h3>Garimpar é melhor em boa companhia.</h3>
      <p>Entre para os grupos e receba os próximos achados.</p></div>
      <a href="{whatsapp}" target="_blank" rel="noopener noreferrer">Quero fazer parte &nbsp;↗</a>
    </section>
    <footer class="footer"><span>© 2026 Vitrine do Garimpeiro. Bons achados, boas escolhas.</span>
      <span><a href="{whatsapp}" target="_blank" rel="noopener noreferrer">WhatsApp</a> &nbsp;·&nbsp;
      <a href="{telegram}" target="_blank" rel="noopener noreferrer">Telegram</a> &nbsp;·&nbsp;
      <a href="{instagram}" target="_blank" rel="noopener noreferrer">Instagram</a></span>
    </footer>
    """,
    unsafe_allow_html=True,
)
