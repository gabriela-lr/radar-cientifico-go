# -*- coding: utf-8 -*-
"""
Created on Mon Sep 28 13:39:43 2026

@author: gaabi
"""

import math
import streamlit as st
import datetime
from dateutil.relativedelta import relativedelta
from collector import (
    fetch_pubmed_articles,
    fetch_europe_pmc_articles,
    fetch_bvs_articles
)

st.set_page_config(
    page_title="Radar Científico: Ginecologia & Obstetrícia",
    layout="wide",
    page_icon="📡",
    initial_sidebar_state="collapsed"
)

# -------------------------------------------------------------
# CSS CUSTOMIZADO DO PORTAL
# -------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.block-container {
    padding-top: 1.2rem;
    padding-bottom: 3rem;
    max-width: 1280px;
}

/* Navbar Superior */
.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #FFFFFF;
    padding: 0.9rem 1.8rem;
    border-radius: 14px;
    border: 1px solid #EDE9FE;
    box-shadow: 0 2px 10px rgba(124, 58, 237, 0.04);
    margin-bottom: 1.5rem;
}
.nav-brand {
    display: flex;
    align-items: center;
    gap: 10px;
}
.nav-logo {
    font-size: 1.6rem;
    color: #7C3AED;
}
.nav-title {
    font-weight: 800;
    font-size: 1.05rem;
    color: #1E1B4B;
    line-height: 1.1;
}
.nav-sub {
    font-size: 0.75rem;
    color: #7C3AED;
    font-weight: 600;
}
.nav-badge-live {
    background-color: #F3E8FF;
    color: #7C3AED;
    padding: 5px 14px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 700;
    border: 1px solid #DDD6FE;
}

/* Seção Hero (Banner Principal) */
.hero-section {
    background: linear-gradient(120deg, #FFFFFF 0%, #F3E8FF 60%, #EDE9FE 100%);
    border: 1px solid #DDD6FE;
    border-radius: 18px;
    padding: 2.2rem 2.6rem;
    margin-bottom: 1.4rem;
    position: relative;
    overflow: hidden;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 24px;
}
.hero-content {
    max-width: 650px;
    z-index: 2;
}
.hero-graphic {
    flex-shrink: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 1;
}
@keyframes radarSpin {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}
.radar-sweep {
    transform-origin: 180px 120px;
    animation: radarSpin 8s linear infinite;
}
.hero-tag {
    display: inline-block;
    background-color: #EDE9FE;
    color: #6D28D9;
    font-size: 0.74rem;
    font-weight: 700;
    padding: 5px 13px;
    border-radius: 20px;
    letter-spacing: 0.4px;
    margin-bottom: 0.85rem;
}
.hero-title {
    font-size: 2.55rem;
    font-weight: 800;
    color: #1E1B4B;
    letter-spacing: -0.03em;
    margin: 0 0 0.45rem 0;
    line-height: 1.15;
}
.hero-subtitle {
    font-size: 1.12rem;
    font-weight: 600;
    color: #4C1D95;
    margin-bottom: 0.55rem;
}
.hero-desc {
    font-size: 0.94rem;
    color: #64748B;
    line-height: 1.55;
    margin-bottom: 0;
}

/* Barra de Estatísticas */
.stats-bar {
    display: flex;
    justify-content: space-around;
    align-items: center;
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 0.85rem 1rem;
    margin-bottom: 1.8rem;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03);
    flex-wrap: wrap;
    gap: 12px;
}
.stat-item {
    font-size: 0.85rem;
    font-weight: 600;
    color: #334155;
    display: flex;
    align-items: center;
    gap: 7px;
}
.stat-dot {
    height: 8px;
    width: 8px;
    background-color: #7C3AED;
    border-radius: 50%;
    display: inline-block;
}

/* Cabeçalhos de Seção */
.section-header {
    font-size: 0.92rem;
    font-weight: 800;
    color: #1E1B4B;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 8px;
}

/* Cards de Artigos */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0 !important;
    border-radius: 14px !important;
    padding: 1.1rem !important;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    transition: all 0.2s ease;
    height: 100%;
}
div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: #A78BFA !important;
    box-shadow: 0 8px 20px rgba(124, 58, 237, 0.09);
    transform: translateY(-2px);
}

.pill-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 6px;
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-bottom: 0.6rem;
}
.pill-pubmed { background-color: #EDE9FE; color: #6D28D9; }
.pill-europe { background-color: #7C3AED; color: #FFFFFF; }
.pill-bvs    { background-color: #F3E8FF; color: #5B21B6; border: 1px solid #DDD6FE; }

.card-title {
    font-size: 0.98rem;
    font-weight: 700;
    color: #0F172A;
    line-height: 1.4;
    margin-bottom: 0.5rem;
}
.card-journal {
    font-size: 0.78rem;
    color: #64748B;
    margin-bottom: 0.6rem;
}
.card-author {
    font-size: 0.78rem;
    color: #475569;
    font-weight: 500;
    border-top: 1px solid #F1F5F9;
    padding-top: 0.5rem;
    margin-top: 0.5rem;
}

/* Feed Lateral (Live) */
.feed-box {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 1.2rem;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
.feed-item {
    padding-bottom: 0.85rem;
    margin-bottom: 0.85rem;
    border-bottom: 1px solid #F1F5F9;
    font-size: 0.82rem;
    line-height: 1.4;
}
.feed-item:last-child {
    border-bottom: none;
    margin-bottom: 0;
    padding-bottom: 0;
}
.feed-time {
    color: #7C3AED;
    font-weight: 700;
    font-size: 0.75rem;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# 8 EIXOS TEMÁTICOS HÍBRIDOS (MeSH / DeCS + TERMOS LIVRES)
# -------------------------------------------------------------
TOPICOS = {
    "1. Saúde da Mulher & GO (Geral)": {
        "pubmed": '("Obstetrics"[Mesh] OR "Gynecology"[Mesh] OR "Women\'s Health"[Mesh] OR "Maternal Health"[Mesh] OR "Midwifery"[Mesh] OR obstetr*[Title/Abstract] OR gynecolog*[Title/Abstract] OR "maternal health"[Title/Abstract])',
        "epmc": '(MESH:"Obstetrics" OR MESH:"Gynecology" OR MESH:"Women\'s Health" OR MESH:"Maternal Health" OR obstetr* OR gynecolog*)',
        "bvs": '(mh:("Obstetrícia" OR "Ginecologia" OR "Saúde da Mulher" OR "Saúde Materna") OR ti:(obstetr* OR ginecolog* OR "saúde da mulher") OR ab:(obstetr* OR ginecolog* OR "saúde da mulher"))'
    },
    "2. Assistência ao Parto & Nascimento": {
        "pubmed": '("Parturition"[Mesh] OR "Delivery, Obstetric"[Mesh] OR "Labor, Obstetric"[Mesh] OR "Cesarean Section"[Mesh] OR "Natural Childbirth"[Mesh] OR childbirth[Title/Abstract] OR cesarean[Title/Abstract] OR "intrapartum care"[Title/Abstract] OR "labor pain"[Title/Abstract])',
        "epmc": '(MESH:"Parturition" OR MESH:"Delivery, Obstetric" OR MESH:"Cesarean Section" OR childbirth OR cesarean OR "intrapartum care")',
        "bvs": '(mh:("Parto" OR "Parto Obstétrico" OR "Trabalho de Parto" OR "Cesárea" OR "Parto Normal" OR "Parto Humanizado") OR ti:(parto* OR cesarea* OR cesariana* OR nascimento*) OR ab:(parto* OR cesarea* OR cesariana*))'
    },
    "3. Pré-Natal & Gestação de Alto Risco": {
        "pubmed": '("Prenatal Care"[Mesh] OR "Pregnancy, High-Risk"[Mesh] OR "Pre-Eclampsia"[Mesh] OR "Diabetes, Gestational"[Mesh] OR "Postpartum Hemorrhage"[Mesh] OR "Premature Birth"[Mesh] OR "prenatal care"[Title/Abstract] OR preeclampsia[Title/Abstract] OR "gestational diabetes"[Title/Abstract])',
        "epmc": '(MESH:"Prenatal Care" OR MESH:"Pregnancy, High-Risk" OR MESH:"Pre-Eclampsia" OR MESH:"Diabetes, Gestational" OR preeclampsia OR "gestational diabetes")',
        "bvs": '(mh:("Cuidado Pré-Natal" OR "Gravidez de Alto Risco" OR "Pré-Eclâmpsia" OR "Diabetes Gestacional" OR "Hemorragia Pós-Parto" OR "Nascimento Prematuro") OR ti:("pré-natal" OR "pre-natal" OR "alto risco" OR "pré-eclâmpsia" OR "diabetes gestacional") OR ab:("pré-natal" OR "alto risco" OR "pré-eclâmpsia"))'
    },
    "4. Puerpério & Aleitamento Materno": {
        "pubmed": '("Postpartum Period"[Mesh] OR "Breast Feeding"[Mesh] OR "Lactation"[Mesh] OR "Depression, Postpartum"[Mesh] OR "Puerperal Disorders"[Mesh] OR postpartum[Title/Abstract] OR breastfeeding[Title/Abstract] OR lactation[Title/Abstract])',
        "epmc": '(MESH:"Postpartum Period" OR MESH:"Breast Feeding" OR MESH:"Lactation" OR MESH:"Depression, Postpartum" OR postpartum OR breastfeeding)',
        "bvs": '(mh:("Período Pós-Parto" OR "Aleitamento Materno" OR "Lactação" OR "Depressão Pós-Parto") OR ti:(puerpério OR puerperio OR "pós-parto" OR aleitamento OR amamentação) OR ab:(puerpério OR "pós-parto" OR aleitamento OR amamentação))'
    },
    "5. Enfermagem Obstétrica & Obstetrícia (Midwifery)": {
        "pubmed": '("Obstetric Nursing"[Mesh] OR "Midwifery"[Mesh] OR "Nurse Midwives"[Mesh] OR "Maternal-Child Nursing"[Mesh] OR "Perinatal Care"[Mesh] OR "obstetric nursing"[Title/Abstract] OR midwifery[Title/Abstract] OR midwife[Title/Abstract])',
        "epmc": '(MESH:"Obstetric Nursing" OR MESH:"Midwifery" OR MESH:"Nurse Midwives" OR MESH:"Maternal-Child Nursing" OR "obstetric nursing" OR midwifery)',
        "bvs": '(mh:("Enfermagem Obstétrica" OR "Tocologia" OR "Enfermeiras Obstétricas" OR "Enfermagem Materno-Infantil" OR "Assistência Perinatal") OR ti:("enfermagem obstétrica" OR "enfermeira obstetra" OR obstetriz) OR ab:("enfermagem obstétrica" OR "enfermeira obstetra" OR obstetriz))'
    },
    "6. Ginecologia Clínica & Endócrina": {
        "pubmed": '("Endometriosis"[Mesh] OR "Polycystic Ovary Syndrome"[Mesh] OR "Menopause"[Mesh] OR "Climacteric"[Mesh] OR "Leiomyoma"[Mesh] OR "Pelvic Pain"[Mesh] OR endometriosis[Title/Abstract] OR "polycystic ovary"[Title/Abstract] OR menopause[Title/Abstract])',
        "epmc": '(MESH:"Endometriosis" OR MESH:"Polycystic Ovary Syndrome" OR MESH:"Menopause" OR MESH:"Climacteric" OR endometriosis OR menopause)',
        "bvs": '(mh:("Endometriose" OR "Síndrome do Ovário Policístico" OR "Menopausa" OR "Climatério" OR "Leiomioma" OR "Dor Pélvica") OR ti:(endometriose OR menopausa OR climatério OR mioma* OR "ovário policístico") OR ab:(endometriose OR menopausa OR climatério))'
    },
    "7. Oncologia Ginecológica & Rastreamento": {
        "pubmed": '("Uterine Cervical Neoplasms"[Mesh] OR "Breast Neoplasms"[Mesh] OR "Ovarian Neoplasms"[Mesh] OR "Endometrial Neoplasms"[Mesh] OR "Papillomavirus Infections"[Mesh] OR "cervical cancer"[Title/Abstract] OR "ovarian cancer"[Title/Abstract] OR "endometrial cancer"[Title/Abstract])',
        "epmc": '(MESH:"Uterine Cervical Neoplasms" OR MESH:"Ovarian Neoplasms" OR MESH:"Endometrial Neoplasms" OR "cervical cancer" OR "ovarian cancer")',
        "bvs": '(mh:("Neoplasias do Colo do Útero" OR "Neoplasias da Mama" OR "Neoplasias Ovarianas" OR "Neoplasias do Endométrio" OR "Infecções por Papillomavirus") OR ti:("câncer de colo" OR "câncer cervical" OR "câncer de ovário" OR "câncer de endométrio" OR HPV) OR ab:("câncer de colo" OR "câncer de ovário"))'
    },
    "8. Saúde Sexual, Reprodutiva & Planejamento": {
        "pubmed": '("Reproductive Health"[Mesh] OR "Contraception"[Mesh] OR "Infertility"[Mesh] OR "Sexually Transmitted Diseases"[Mesh] OR "Gender-Based Violence"[Mesh] OR contraception[Title/Abstract] OR "reproductive health"[Title/Abstract] OR "obstetric violence"[Title/Abstract])',
        "epmc": '(MESH:"Reproductive Health" OR MESH:"Contraception" OR MESH:"Infertility" OR contraception OR "reproductive health" OR "obstetric violence")',
        "bvs": '(mh:("Saúde Reprodutiva" OR "Anticoncepção" OR "Planejamento Familiar" OR "Infertilidade" OR "Violência de Gênero") OR ti:("saúde reprodutiva" OR "saúde sexual" OR contracepção OR anticoncepção OR "violência obstétrica") OR ab:("saúde reprodutiva" OR contracepção OR "violência obstétrica"))'
    }
}

# -------------------------------------------------------------
# 1. NAVBAR SUPERIOR
# -------------------------------------------------------------
st.markdown("""
<div class="navbar">
    <div class="nav-brand">
        <span class="nav-logo">📡</span>
        <div>
            <div class="nav-title">RADAR CIENTÍFICO</div>
            <div class="nav-sub">Ginecologia & Obstetrícia</div>
        </div>
    </div>
    <div>
        <span class="nav-badge-live">● MONITORAMENTO ATIVO</span>
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# 2. SEÇÃO HERO (TEXTOS ATUALIZADOS + GRÁFICO SVG DO RADAR)
# -------------------------------------------------------------
st.markdown("""
<div class="hero-section">
    <div class="hero-content">
        <div class="hero-tag">📈 MONITORAMENTO CIENTÍFICO • Ginecologia & Obstetrícia</div>
        <div class="hero-title">RADAR CIENTÍFICO</div>
        <div class="hero-subtitle">Evidências científicas em Ginecologia e Obstetrícia em tempo real.</div>
        <p class="hero-desc">
            Portal integrado de monitoramento científico focado em saúde da mulher e medicina materno-fetal. 
            Acesse artigos indexados no PubMed, Europe PMC e BVS (SciELO / LILACS).
        </p>
    </div>
    <div class="hero-graphic">
        <svg width="360" height="240" viewBox="0 0 360 240" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <linearGradient id="sweepGrad" x1="180" y1="120" x2="270" y2="40" gradientUnits="userSpaceOnUse">
                    <stop offset="0%" stop-color="#7C3AED" stop-opacity="0.35"/>
                    <stop offset="100%" stop-color="#A78BFA" stop-opacity="0.0"/>
                </linearGradient>
                <radialGradient id="centerGlow" cx="180" cy="120" r="95" gradientUnits="userSpaceOnUse">
                    <stop offset="0%" stop-color="#7C3AED" stop-opacity="0.18"/>
                    <stop offset="100%" stop-color="#7C3AED" stop-opacity="0"/>
                </radialGradient>
            </defs>
            <circle cx="180" cy="120" r="95" fill="url(#centerGlow)"/>
            <circle cx="180" cy="120" r="92" stroke="#C4B5FD" stroke-width="1.2" stroke-dasharray="4 4"/>
            <circle cx="180" cy="120" r="68" stroke="#A78BFA" stroke-width="1.3"/>
            <circle cx="180" cy="120" r="44" stroke="#8B5CF6" stroke-width="1.2" stroke-opacity="0.7"/>
            <circle cx="180" cy="120" r="20" stroke="#7C3AED" stroke-width="1.2" stroke-opacity="0.5"/>
            <line x1="75" y1="120" x2="285" y2="120" stroke="#C4B5FD" stroke-width="1"/>
            <line x1="180" y1="15" x2="180" y2="225" stroke="#C4B5FD" stroke-width="1"/>
            <g class="radar-sweep">
                <path d="M180 120 L272 120 A92 92 0 0 0 235 45 Z" fill="url(#sweepGrad)"/>
                <line x1="180" y1="120" x2="272" y2="120" stroke="#7C3AED" stroke-width="1.8"/>
            </g>
            <path d="M95 122 L128 122 L136 108 L144 134 L154 90 L165 148 L174 112 L182 122 L255 122" 
                  stroke="#6D28D9" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="180" cy="120" r="4.5" fill="#7C3AED"/>
            <circle cx="222" cy="78" r="4" fill="#7C3AED"/>
            <circle cx="222" cy="78" r="8" stroke="#7C3AED" stroke-width="1" stroke-opacity="0.4"/>
            <circle cx="142" cy="155" r="3" fill="#8B5CF6"/>
            <g transform="translate(22, 32)">
                <rect width="58" height="38" rx="8" fill="#FFFFFF" stroke="#DDD6FE" stroke-width="1.2"/>
                <path d="M10 26 L20 18 L30 22 L42 11 L48 15" stroke="#7C3AED" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
            </g>
            <g transform="translate(278, 28)">
                <rect width="62" height="38" rx="8" fill="#FFFFFF" stroke="#DDD6FE" stroke-width="1.2"/>
                <path d="M10 20 H20 L25 11 L31 28 L36 16 L41 20 H52" stroke="#8B5CF6" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
            </g>
            <g transform="translate(272, 168)">
                <rect width="56" height="38" rx="8" fill="#FFFFFF" stroke="#DDD6FE" stroke-width="1.2"/>
                <rect x="12" y="20" width="5" height="10" rx="1.5" fill="#C4B5FD"/>
                <rect x="21" y="14" width="5" height="16" rx="1.5" fill="#A78BFA"/>
                <rect x="30" y="9" width="5" height="21" rx="1.5" fill="#7C3AED"/>
                <rect x="39" y="16" width="5" height="14" rx="1.5" fill="#8B5CF6"/>
            </g>
            <g transform="translate(292, 92)" stroke="#A78BFA" stroke-width="1.4" stroke-linecap="round">
                <path d="M0 0 C15 10, 35 10, 50 0" />
                <path d="M0 14 C15 4, 35 4, 50 14" stroke="#7C3AED"/>
                <line x1="12" y1="6" x2="12" y2="8"/>
                <line x1="25" y1="3" x2="25" y2="11"/>
                <line x1="38" y1="6" x2="38" y2="8"/>
            </g>
            <g transform="translate(36, 130)" stroke="#A78BFA" stroke-width="1.3">
                <circle cx="15" cy="15" r="4" fill="#EDE9FE"/>
                <circle cx="32" cy="8" r="3" fill="#FFFFFF"/>
                <circle cx="30" cy="28" r="3.5" fill="#FFFFFF"/>
                <line x1="18" y1="13" x2="29" y2="9"/>
                <line x1="18" y1="17" x2="27" y2="26"/>
            </g>
        </svg>
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# 3. BARRA DE PESQUISA + EXPANSOR "Filtros" COM ARTIGOS POR PÁGINA
# -------------------------------------------------------------
with st.container(border=True):
    col_area, col_busca, col_btn = st.columns([3.0, 4.2, 1.4])
    
    with col_area:
        topico = st.selectbox("Eixo Temático", list(TOPICOS.keys()), label_visibility="collapsed")
    with col_busca:
        termo_extra = st.text_input("Buscar", placeholder="Buscar por palavra-chave adicional (ex: hemorragia, ultrassom, sepsis)...", label_visibility="collapsed")
    with col_btn:
        btn_buscar = st.button("🔍 Explorar", type="primary", use_container_width=True)

    with st.expander("⚙️ Filtros"):
        f_col1, f_col2, f_col3, f_col4 = st.columns(4)
        with f_col1:
            periodo_opcao = st.selectbox(
                "Ano de Publicação",
                ["Últimos 6 meses", "Último 1 ano", "Últimos 2 anos", "Últimos 3 anos", "Últimos 4 anos", "Últimos 5 anos", "Todos"],
                index=2
            )
        with f_col2:
            idioma_opcao = st.selectbox(
                "Idiomas",
                ["Todos", "Inglês", "Português", "Espanhol"],
                index=0
            )
        with f_col3:
            base_escolhida = st.selectbox(
                "Base de Dados",
                ["Todas as Bases", "PubMed", "Europe PMC", "BVS (SciELO / LILACS)"],
                index=0
            )
        with f_col4:
            itens_por_pagina = st.selectbox(
                "Artigos por página",
                [6, 10, 12, 16, 20, 30],
                index=2
            )

# -------------------------------------------------------------
# 4. BARRA DE ESTATÍSTICAS
# -------------------------------------------------------------
st.markdown("""
<div class="stats-bar">
    <div class="stat-item"><span class="stat-dot"></span> 3 Bases Científicas Integradas</div>
    <div class="stat-item"><span class="stat-dot"></span> Descritores MeSH & DeCS Trilíngues</div>
    <div class="stat-item"><span class="stat-dot"></span> 8 Eixos Temáticos em GO & Saúde da Mulher</div>
    <div class="stat-item"><span class="stat-dot"></span> Atualização Direta via API</div>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# LÓGICA DE CONSULTA AUTOMÁTICA E AMPLIADA
# -------------------------------------------------------------
hoje = datetime.date.today()
delta_map = {
    "Últimos 6 meses": relativedelta(months=6),
    "Último 1 ano": relativedelta(years=1),
    "Últimos 2 anos": relativedelta(years=2),
    "Últimos 3 anos": relativedelta(years=3),
    "Últimos 4 anos": relativedelta(years=4),
    "Últimos 5 anos": relativedelta(years=5),
    "Todos": None
}
delta = delta_map.get(periodo_opcao)
data_inicio = (hoje - delta) if delta else None

lang_map = {"Todos": "all", "Inglês": "en", "Português": "pt", "Espanhol": "es"}
codigo_idioma = lang_map[idioma_opcao]

q_pubmed = TOPICOS[topico]["pubmed"]
q_epmc = TOPICOS[topico]["epmc"]
q_bvs = TOPICOS[topico]["bvs"]

if termo_extra.strip():
    extra = termo_extra.strip()
    q_pubmed = f"({q_pubmed}) AND ({extra})"
    q_epmc = f"({q_epmc}) AND ({extra})"
    q_bvs = f"({q_bvs}) AND ({extra})"

assinatura_busca = f"{topico}|{termo_extra.strip()}|{periodo_opcao}|{idioma_opcao}|{base_escolhida}"

def carregar_artigos():
    resultados = []
    # Busca um pool amplo (até 30 por base) para permitir paginação fluida no front-end
    if base_escolhida == "PubMed":
        return fetch_pubmed_articles(query=q_pubmed, max_results=30, start_date=data_inicio, language=codigo_idioma)
    elif base_escolhida == "Europe PMC":
        return fetch_europe_pmc_articles(query=q_epmc, max_results=30, start_date=data_inicio, language=codigo_idioma)
    elif base_escolhida == "BVS (SciELO / LILACS)":
        termo_final_bvs = q_pubmed if codigo_idioma == "en" else q_bvs
        return fetch_bvs_articles(query=termo_final_bvs, max_results=30, start_date=data_inicio, language=codigo_idioma)
    else:
        termo_final_bvs = q_pubmed if codigo_idioma == "en" else q_bvs
        res_bvs = fetch_bvs_articles(query=termo_final_bvs, max_results=20, start_date=data_inicio, language=codigo_idioma)
        res_pubmed = fetch_pubmed_articles(query=q_pubmed, max_results=20, start_date=data_inicio, language=codigo_idioma)
        res_epmc = fetch_europe_pmc_articles(query=q_epmc, max_results=20, start_date=data_inicio, language=codigo_idioma)
        
        max_len = max(len(res_bvs), len(res_pubmed), len(res_epmc))
        for idx in range(max_len):
            if idx < len(res_bvs):
                resultados.append(res_bvs[idx])
            if idx < len(res_pubmed):
                resultados.append(res_pubmed[idx])
            if idx < len(res_epmc):
                resultados.append(res_epmc[idx])
        return resultados

if "pagina_atual" not in st.session_state:
    st.session_state.pagina_atual = 1

if st.session_state.get("ultima_assinatura") != assinatura_busca or btn_buscar:
    with st.spinner("Consultando bases científicas com descritores MeSH/DeCS..."):
        st.session_state.articles = carregar_artigos()
        st.session_state.ultima_assinatura = assinatura_busca
        st.session_state.pagina_atual = 1

articles = st.session_state.articles

# -------------------------------------------------------------
# 5. LAYOUT DIVIDIDO: GRID DE DESCOBERTAS (PAGINADO) + FEED LIVE
# -------------------------------------------------------------
if not articles:
    st.info("Nenhum artigo encontrado com esses critérios. Experimente ampliar o 'Ano de Publicação' ou selecionar 'Todos' em Idiomas.")
else:
    total_artigos = len(articles)
    total_paginas = max(1, math.ceil(total_artigos / itens_por_pagina))
    
    # Garante que a página atual não ultrapasse o total ao mudar itens_por_pagina
    if st.session_state.pagina_atual > total_paginas:
        st.session_state.pagina_atual = total_paginas

    inicio_idx = (st.session_state.pagina_atual - 1) * itens_por_pagina
    fim_idx = inicio_idx + itens_por_pagina
    artigos_pagina = articles[inicio_idx:fim_idx]

    col_main, col_feed = st.columns([3.2, 1.1], gap="large")
    
    with col_main:
        st.markdown('<div class="section-header">📡 MONITORAMENTO EM TEMPO REAL — ÚLTIMAS DESCOBERTAS</div>', unsafe_allow_html=True)
        
        for i in range(0, len(artigos_pagina), 2):
            row_cols = st.columns(2, gap="medium")
            for j in range(2):
                if i + j < len(artigos_pagina):
                    art = artigos_pagina[i + j]
                    src = art["source"]
                    pill_cls = "pill-pubmed" if "PubMed" in src else ("pill-europe" if "Europe" in src else "pill-bvs")
                    
                    with row_cols[j]:
                        with st.container(border=True):
                            st.markdown(f'<span class="pill-badge {pill_cls}">{src} • {art["year"]}</span>', unsafe_allow_html=True)
                            st.markdown(f'<div class="card-title">{art["title"]}</div>', unsafe_allow_html=True)
                            st.markdown(f'<div class="card-journal">📰 {art["journal"]}</div>', unsafe_allow_html=True)
                            
                            with st.expander("Ler resumo"):
                                st.write(art["abstract"])
                                
                            st.markdown(f'<div class="card-author">👩‍⚕️ {art["authors"]}</div>', unsafe_allow_html=True)
                            st.markdown(f"[Acessar estudo completo ↗]({art['link']})")

        # Controles de Paginação abaixo dos cards
        if total_paginas > 1:
            st.markdown("<br>", unsafe_allow_html=True)
            p_col1, p_col2, p_col3 = st.columns([1.2, 2.0, 1.2])
            with p_col1:
                if st.button("← Página Anterior", disabled=(st.session_state.pagina_atual <= 1), use_container_width=True):
                    st.session_state.pagina_atual -= 1
                    st.rerun()
            with p_col2:
                st.markdown(
                    f'<div style="text-align:center; padding-top:8px; font-size:0.88rem; color:#475569; font-weight:600;">'
                    f'Página {st.session_state.pagina_atual} de {total_paginas}'
                    f'</div>',
                    unsafe_allow_html=True
                )
            with p_col3:
                if st.button("Próxima Página →", disabled=(st.session_state.pagina_atual >= total_paginas), use_container_width=True):
                    st.session_state.pagina_atual += 1
                    st.rerun()

    # Feed Lateral Direita
    with col_feed:
        st.markdown('<div class="section-header">⚡ FEED DO RADAR (LIVE)</div>', unsafe_allow_html=True)
        
        itens_html = []
        for art in articles[:8]:
            titulo_curto = art["title"][:90] + ("..." if len(art["title"]) > 90 else "")
            itens_html.append(
                f'<div class="feed-item">'
                f'<div class="feed-time">● {art["source"]} ({art["year"]})</div>'
                f'<div style="color:#1E1B4B; font-weight:600; margin-top:2px;">{titulo_curto}</div>'
                f'<a href="{art["link"]}" target="_blank" style="font-size:0.75rem; color:#7C3AED; text-decoration:none; font-weight:600;">Ver link ↗</a>'
                f'</div>'
            )
        
        feed_completo = '<div class="feed-box">' + "".join(itens_html) + '</div>'
        st.markdown(feed_completo, unsafe_allow_html=True)
