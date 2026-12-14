# -*- coding: utf-8 -*-
r"""
Compilador da Landing Page oficial do E-book:
  "GESTÃO EXECUTIVA PARA EMPRESAS"

Gera c:\cash\ebook.html (publicável em https://cyberexecutive.github.io/cash/ebook.html)
com preço R$ 47,00 + 20% OFF no Pix (R$ 37,60, economia de R$ 9,40), logo dourada
All Solutions / Cyber Executive Academy, prévias reais do PDF A4 e copy direta,
dura na medida certa e com bom humor provocativo.

NOTA SOBRE DADOS PENDENTES (atualizar abaixo e rodar novamente este script):
  - CHECKOUT_URL: inserir link oficial de checkout (Cakto / Hotmart / Kiwify)
  - GATEWAY_NAME: nome do gateway escolhido (ex.: "Cakto", "Kiwify", "Hotmart")
  - BOOK_TITLE / BOOK_TITLE_HTML / BOOK_3D_TITLE_HTML: ajustar se houver complemento no nome

Uso:
    python scripts/compile_ebook_landing.py
"""

import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
OUT_HTML = os.path.join(PROJECT_ROOT, "ebook.html")

# =============================================================================
# CONFIGURAÇÃO COMERCIAL DA OFERTA (ATUALIZAR QUANDO O CHECKOUT FOR ENVIADO)
# =============================================================================
BOOK_TITLE = "GESTÃO EXECUTIVA PARA EMPRESAS"
BOOK_TITLE_HTML = (
    'GESTÃO <span class="txt-gold">EXECUTIVA</span> '
    '<span class="txt-emerald">PARA EMPRESAS</span>'
)
BOOK_3D_TITLE_HTML = (
    'GESTÃO <span class="b-gold">EXECUTIVA</span> '
    '<span class="b-emerald">PARA EMPRESAS</span>'
)

PRICE_CARD = "R$ 47,00"
PRICE_CARD_NUM = "47.00"
PIX_DISCOUNT_PCT = 20
PRICE_PIX = "R$ 37,60"
PRICE_PIX_NUM = "37.60"
PIX_SAVINGS = "R$ 9,40"

CHECKOUT_URL = "https://CHECKOUT-PENDENTE-INSERIR-LINK-DO-EBOOK"
GATEWAY_NAME = "checkout oficial criptografado"
CANONICAL_URL = "https://cyberexecutive.github.io/cash/ebook.html"
OG_IMAGE_URL = "https://cyberexecutive.github.io/cash/imagens/ebook-preview/og-ebook.png"


def build_landing_html():
    html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{BOOK_TITLE} | E-book Editorial A4 (Versão 1.0)</title>
  <meta name="description" content="Pare de gerir seu CNPJ no susto e pagar para trabalhar. 50 páginas A4 diretas ao ponto (e sem massagem no ego): separação PF/PJ, fluxo de caixa 30/60/90 dias, precificação real, DRE, inadimplência e governança. {PRICE_CARD} ou {PRICE_PIX} no Pix ({PIX_DISCOUNT_PCT}% OFF)." />
  <meta name="keywords" content="gestão executiva para empresas, ebook fluxo de caixa, precificação de produtos, controle financeiro pme, separação pf pj, pró-labore, margem de contribuição, dre gerencial, ponto de equilíbrio, inadimplência" />
  <meta name="author" content="All Solutions — Cyber Executive Academy" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#040812" />

  <!-- Favicon & Ícone -->
  <link rel="icon" type="image/jpeg" href="imagens/logo-all-solutions-ebook.jpg" />
  <link rel="apple-touch-icon" href="imagens/logo-all-solutions-ebook.jpg" />

  <!-- Canonical -->
  <link rel="canonical" href="{CANONICAL_URL}" />

  <!-- Open Graph / WhatsApp / Facebook / Instagram -->
  <meta property="og:site_name" content="All Solutions • Cyber Executive Academy" />
  <meta property="og:type" content="book" />
  <meta property="og:url" content="{CANONICAL_URL}" />
  <meta property="og:title" content="{BOOK_TITLE} — E-book Editorial A4" />
  <meta property="og:description" content="Manual sem massagem no ego de 50 páginas A4: Fluxo de Caixa, Precificação Científica, DRE Gerencial e Blindagem contra Falência. {PRICE_CARD} ({PIX_DISCOUNT_PCT}% OFF no Pix: {PRICE_PIX})." />
  <meta property="og:image" content="{OG_IMAGE_URL}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:locale" content="pt_BR" />

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{BOOK_TITLE}" />
  <meta name="twitter:description" content="50 páginas A4 para aprender na marra (e com bom humor) a não quebrar sua empresa: 6 módulos, 30 lições ilustradas, 6 estudos de caso e Guia de Bolso. {PRICE_PIX} no Pix." />
  <meta name="twitter:image" content="{OG_IMAGE_URL}" />

  <!-- Fontes & Estilos -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/ebook-landing.css?v=1.0" />

  <!-- Schema.org JSON-LD (Book + Offer + FAQPage) -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "Book",
        "@id": "{CANONICAL_URL}#book",
        "name": "{BOOK_TITLE}",
        "bookFormat": "https://schema.org/EBook",
        "bookEdition": "Versão 1.0",
        "numberOfPages": 50,
        "inLanguage": "pt-BR",
        "image": "{OG_IMAGE_URL}",
        "description": "Manual prático e executivo em PDF A4 (50 páginas) sobre separação PF/PJ, pró-labore, fluxo de caixa diário e projetado, precificação científica, DRE gerencial, controle de inadimplência e governança de pequenos negócios.",
        "publisher": {{
          "@type": "Organization",
          "name": "All Solutions — Cyber Executive Academy"
        }},
        "offers": [
          {{
            "@type": "Offer",
            "name": "E-book PDF A4 — Pagamento à Vista no Pix ({PIX_DISCOUNT_PCT}% OFF)",
            "price": "{PRICE_PIX_NUM}",
            "priceCurrency": "BRL",
            "availability": "https://schema.org/InStock",
            "url": "{CHECKOUT_URL}"
          }},
          {{
            "@type": "Offer",
            "name": "E-book PDF A4 — Valor Padrão Cartão",
            "price": "{PRICE_CARD_NUM}",
            "priceCurrency": "BRL",
            "availability": "https://schema.org/InStock",
            "url": "{CHECKOUT_URL}"
          }}
        ]
      }},
      {{
        "@type": "FAQPage",
        "@id": "{CANONICAL_URL}#faq",
        "mainEntity": [
          {{
            "@type": "Question",
            "name": "Como funciona o desconto de {PIX_DISCOUNT_PCT}% no Pix?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "O valor padrão do e-book é {PRICE_CARD}. Ao finalizar a compra pelo {GATEWAY_NAME} selecionando Pix, você garante {PIX_DISCOUNT_PCT}% de desconto imediato, pagando apenas {PRICE_PIX} (economia de {PIX_SAVINGS}) com liberação instantânea."
            }}
          }},
          {{
            "@type": "Question",
            "name": "Como recebo o e-book após a compra?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "A entrega é 100% automática e imediata. Assim que o pagamento é confirmado, o link para download do PDF A4 em alta resolução chega no seu e-mail em segundos."
            }}
          }},
          {{
            "@type": "Question",
            "name": "Posso ler no celular e também imprimir?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Sim. O e-book foi diagramado no formato A4 Editorial em fundo branco de alto contraste, excelente para ler no celular, tablet ou computador e perfeito para imprimir e pregar o Guia de Bolso e os checklists na parede do escritório."
            }}
          }},
          {{
            "@type": "Question",
            "name": "Sou MEI ou dono de pequena empresa e não uso ERP caro. Serve para mim?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Serve perfeitamente — e foi escrito exatamente para você parar de queimar caixa antes de crescer errado. Todas as rotinas de 15 minutos diários, fórmulas de precificação e DRE de uma página funcionam tanto em planilha simples quanto em ERPs acessíveis."
            }}
          }}
        ]
      }}
    ]
  }}
  </script>
</head>
<body>

  <!-- BARRA SUPERIOR DE CONDIÇÃO PIX -->
  <div class="promo-bar">
    ⚡ CONDIÇÃO DIRETA NO PIX: <strong>{PIX_DISCOUNT_PCT}% OFF IMEDIATO</strong> — DE {PRICE_CARD} POR <strong>{PRICE_PIX}</strong> • DOWNLOAD IMEDIATO EM PDF A4
  </div>

  <!-- HEADER MINIMALISTA -->
  <header class="site-header">
    <div class="container nav-inner">
      <a href="#" class="brand-wrap" aria-label="All Solutions — Cyber Executive Academy">
        <div class="brand-crest-ring">
          <img src="imagens/logo-all-solutions-ebook.jpg" alt="Logo All Solutions Cyber Executive Academy" />
        </div>
        <div class="brand-text">
          <span class="brand-main">ALL <span>SOLUTIONS</span></span>
          <span class="brand-sub">Cyber Executive Academy</span>
        </div>
      </a>

      <ul class="nav-links">
        <li><a href="#argumentos">A Conta Real</a></li>
        <li><a href="#por-dentro">Por Dentro</a></li>
        <li><a href="#conteudo">6 Módulos</a></li>
        <li><a href="#oferta">Oferta Pix</a></li>
        <li><a href="#faq">Dúvidas</a></li>
      </ul>

      <a href="#oferta" class="btn btn-pix btn-sm">
        Baixar — {PRICE_PIX} no Pix
      </a>
    </div>
  </header>

  <!-- ==================== HERO SECTION ==================== -->
  <section class="hero">
    <div class="hero-grid-bg"></div>
    <div class="container">
      <div class="hero-layout">
        <!-- Coluna Copy -->
        <div>
          <div class="eyebrow-pill">
            <span class="eyebrow-dot"></span>
            <span>E-BOOK EDITORIAL A4 • 50 PÁGINAS • VERSÃO 1.0</span>
          </div>

          <h1 class="hero-title">
            {BOOK_TITLE_HTML}
          </h1>

          <p class="hero-sub">
            Chega de trabalhar 14 horas por dia, misturar o cartão da firma com o supermercado de casa e rezar para dezembro salvar o seu CNPJ. Um <strong>manual sem massagem no ego de 50 páginas</strong> para aprender na marra (e com bom humor) a precificar sem prejuízo, dominar o fluxo de caixa e <strong>impedir que o banco vire seu sócio majoritário</strong>.
          </p>

          <div class="hero-price-strip">
            <div class="hps-pix">
              <span class="hps-badge">{PIX_DISCOUNT_PCT}% OFF NO PIX</span>
              <span class="hps-value">{PRICE_PIX}</span>
            </div>
            <div class="hps-divider"></div>
            <div class="hps-card">
              ou <strong>{PRICE_CARD}</strong> no cartão<br />
              <span>Entrega imediata em PDF A4</span>
            </div>
          </div>

          <div class="hero-ctas">
            <a href="#oferta" class="btn btn-pix btn-lg">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
              BLINDAR MEU CAIXA AGORA ({PIX_DISCOUNT_PCT}% OFF PIX)
            </a>
            <a href="#por-dentro" class="btn btn-ghost btn-lg">
              Espiar Páginas por Dentro ↓
            </a>
          </div>

          <div class="hero-trust">
            <span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="20 6 9 17 4 12"/></svg>
              Download imediato pós-pagamento
            </span>
            <span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="20 6 9 17 4 12"/></svg>
              PDF A4 (Celular, PC &amp; Impressão)
            </span>
            <span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="20 6 9 17 4 12"/></svg>
              Garantia incondicional de 7 dias
            </span>
          </div>
        </div>

        <!-- Coluna Mockup 3D Editorial -->
        <div class="book-stage">
          <div class="book-glow"></div>
          <div class="book-3d" aria-label="Capa do E-book {BOOK_TITLE}">
            <div>
              <div class="book-top-tag">EDIÇÃO EDITORIAL A4 • VERSÃO 1.0</div>
              <div class="book-cover-title">
                {BOOK_3D_TITLE_HTML}
              </div>
            </div>

            <div class="book-crest">
              <img src="imagens/logo-all-solutions-ebook.jpg" alt="Selo All Solutions Cyber Executive Academy" />
            </div>

            <div class="book-quote">
              “Faturamento é ego. Lucro no papel é poesia. Dinheiro no caixa no dia 10 é o que mantém a porta aberta.”
            </div>

            <div class="book-foot">
              6 Módulos • 30 Lições • 50 Páginas A4
            </div>
          </div>

          <div class="book-floating-pill">
            ⚡ Economia de {PIX_SAVINGS} pagando no Pix
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 1: ARGUMENTOS FATAIS ==================== -->
  <section class="section" id="argumentos">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-rose">CHOQUE DE REALIDADE EMPRESARIAL</div>
        <h2 class="section-title">A Conta Que o Seu Cheque Especial <span class="txt-gold">Não Quer Que Você Faça</span></h2>
        <p class="section-desc">
          Enquanto você gerencia a empresa no “Excel da Esperança”, quatro vazamentos silenciosos jantam o lucro que deveria ir para o seu bolso. Olhe a matemática real que você vai desmontar neste manual:
        </p>
      </div>

      <div class="fatal-grid">
        <article class="fatal-card">
          <div class="fatal-num">Só R$ 5</div>
          <h3 class="fatal-label">A Ilusão de “Dobrar o Preço”</h3>
          <p class="fatal-desc">
            “Compro por R$ 50 e vendo por R$ 100, logo lucro 50%!” — depois de Simples, maquininha, comissão, frete e custos fixos, sobram <strong>míseros R$ 5 (5%)</strong>. Você abriu uma ONG sem saber.
          </p>
        </article>

        <article class="fatal-card warning">
          <div class="fatal-num">+100%</div>
          <h3 class="fatal-label">O Suicídio do “Descontinho”</h3>
          <p class="fatal-desc">
            Com 20% de margem, dar apenas <strong>10% de desconto</strong> arranca metade do seu lucro e obriga a equipe a vender <strong>o dobro de volume</strong> só para empatar o que já ganhava.
          </p>
        </article>

        <article class="fatal-card">
          <div class="fatal-num">15% a.m.</div>
          <h3 class="fatal-label">Juros de Agiota de Gravata</h3>
          <p class="fatal-desc">
            Sem fluxo projetado 30/60/90 dias nem colchão PJ, basta um descasamento para cair no cheque especial ou antecipação automática — onde a dívida <strong>dobra em 8 meses</strong>.
          </p>
        </article>

        <article class="fatal-card positive">
          <div class="fatal-num">15–20%</div>
          <h3 class="fatal-label">Margem Líquida de Paz</h3>
          <p class="fatal-desc">
            Com 15 minutos de conciliação matinal, Fórmula do Divisor e Régua de Cobrança, negócios enxutos saem da UTI de 3% e alcançam <strong>15% a 20% de lucro limpo</strong> no caixa.
          </p>
        </article>
      </div>

      <div class="roi-callout">
        <p class="roi-text">
          <strong>O argumento definitivo de retorno:</strong> este e-book custa <span class="em">{PRICE_PIX} no Pix</span> — menos que uma única multa por boleto esquecido ou um almoço rápido fora do escritório. Basta ajustar o preço de <strong>um único produto</strong> pela Fórmula do Divisor (Lição 12), desligar a antecipação automática da maquininha (Lição 04) ou barrar <strong>um único calote no “fio do bigode”</strong> (Lição 21) para o manual se pagar <strong>mais de 50 vezes na primeira semana</strong>.
        </p>
        <a href="#oferta" class="btn btn-gold btn-lg" style="white-space: nowrap;">
          Garantir por {PRICE_PIX} →
        </a>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 2: POR DENTRO DO E-BOOK ==================== -->
  <section class="section section-alt" id="por-dentro">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-gold">PROVA VISUAL REAL • SEM ENROLAÇÃO</div>
        <h2 class="section-title">Espie <span class="txt-emerald">Por Dentro das 50 Páginas</span> Antes de Comprar</h2>
        <p class="section-desc">
          Nada de textão infinito de consultor que nunca pagou um 13º salário. Cada página foi diagramada em formato editorial A4 de alto contraste — feita para ler no celular, no computador ou imprimir e colar na parede do escritório. Clique para ampliar:
        </p>
      </div>

      <div class="preview-grid">
        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-sumario.png" data-caption="Sumário Completo Clicável — 6 Módulos, 30 Lições, 6 Estudos de Caso e Apêndices">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-sumario.png" alt="Prévia do Sumário Completo do E-book" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">Sumário Clicável</h3>
          <p class="preview-desc">Navegação instantânea pelas 50 páginas na ordem exata de resgate do seu caixa.</p>
        </div>

        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-licao.png" data-caption="Lição 11 — A Armadilha do Markup 50→100: Ilustração Vetorial, 3 Pilares e Tapa de Realidade">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-licao.png" alt="Prévia da Lição sobre a Armadilha do Markup" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">30 Lições Sem Filtro</h3>
          <p class="preview-desc">1 tema por página com gráfico vetorial, 3 pilares técnicos e um puxão de orelha bem-humorado.</p>
        </div>

        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-caso.png" data-caption="Estudo de Caso 01 Comentado + Plano de Ação Imprimível ao Final de Cada Módulo">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-caso.png" alt="Prévia do Estudo de Caso 01 e Plano de Ação" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">Estudos de Caso &amp; Checklists</h3>
          <p class="preview-desc">Dilemas reais que quebram CNPJs analisados sem dó + plano de ação com caixinhas para marcar.</p>
        </div>

        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-guia.png" data-caption="Apêndice A — Guia de Bolso: Markup ≠ Margem, Bomba dos Descontos, Termômetro de UTI e Regra 50/30/20">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-guia.png" alt="Prévia do Apêndice Guia de Bolso com Tabelas" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">Guia de Bolso &amp; UTI</h3>
          <p class="preview-desc">Tabelas de markup, bomba de descontos, termômetro de saúde e Regra 50/30/20 em uma folha.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 3: MAPA DOS 6 MÓDULOS ==================== -->
  <section class="section" id="conteudo">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-emerald">DO CAOS FINANCEIRO AO CAIXA BLINDADO</div>
        <h2 class="section-title">O Que Você Vai Aprender na Marra em <span class="txt-gold">Cada Módulo</span></h2>
        <p class="section-desc">
          30 lições práticas divididas em 6 módulos progressivos — cada um fechado com um Estudo de Caso Comentado de quem quase quebrou e um Plano de Ação para executar no dia seguinte.
        </p>
      </div>

      <div class="modules-grid">
        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 01</span>
            <h3 class="mod-title">Separação PF/PJ, Pró-Labore &amp; Ponto de Equilíbrio</h3>
          </div>
          <ul class="mod-list">
            <li>O Erro Mortal nº 1: usar o CNPJ como caixa eletrônico da família</li>
            <li>Pró-Labore realista em data fixa (sem padrão de sheik árabe)</li>
            <li>Custos Fixos vs. Variáveis: a tesoura afiada nos gastos gordos</li>
            <li>O ralo invisível do Simples Nacional e das maquininhas de cartão</li>
            <li>Ponto de Equilíbrio (Break-Even): o número exato da sua paz</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 01: O 13º da Equipe vs. As Férias do Sócio + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 02</span>
            <h3 class="mod-title">Fluxo de Caixa Diário, Projetado &amp; Colchão PJ</h3>
          </div>
          <ul class="mod-list">
            <li>Caixa vs. Competência: por que empresas “lucrativas” fecham no dia 10</li>
            <li>Rotina de 15 minutos diários e conciliação bancária anti-rombo</li>
            <li>Fluxo Projetado 30, 60 e 90 dias: saia do modo bombeiro</li>
            <li>Ciclo Financeiro, PMR vs. PMP e o perigoso Efeito Tesoura</li>
            <li>Reserva de Segurança PJ (3 a 6 meses) em CDB 100% CDI</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 02: O Desconto de 12% Que Asfixia a Folha + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 03</span>
            <h3 class="mod-title">Precificação Científica: Fim do Prejuízo Disfarçado</h3>
          </div>
          <ul class="mod-list">
            <li>A Armadilha do “Compro por 50 e Vendo por 100” (e sobram R$ 5)</li>
            <li>Fórmula do Divisor de Preço e Margem de Contribuição em reais</li>
            <li>Hora Técnica em serviços: o mito das 160 horas faturáveis</li>
            <li>Ancoragem em 3 pacotes e combos para fugir da guerra de preços</li>
            <li>A matemática brutal dos descontos (e substitutos sem cortar lucro)</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 03: Concorrente Baixou 25% na Guerra de Preços + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 04</span>
            <h3 class="mod-title">DRE Gerencial, Curva ABC, Estoque &amp; KPIs</h3>
          </div>
          <ul class="mod-list">
            <li>DRE Gerencial em uma única folha sem contador falando grego</li>
            <li>Margem Bruta, EBITDA e Líquida: empresa atleta ou na UTI?</li>
            <li>Curva ABC (80/20): proteja os campeões e demita os produtos zumbis</li>
            <li>Giro de Estoque e bota-fora estratégico para virar dinheiro vivo</li>
            <li>Os 4 KPIs semanais: Ticket Médio, CAC vs. LTV, Burn Rate e Runway</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 04: O “Contrato dos Sonhos” a 60 Dias + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 05</span>
            <h3 class="mod-title">Inadimplência, Crédito Blindado &amp; Renegociação</h3>
          </div>
          <ul class="mod-list">
            <li>Fim do “fio do bigode”: consulta cadastral, limites e contrato firme</li>
            <li>Régua de Cobrança elegante e implacável (D-3, D+3 e D+15)</li>
            <li>Como sair do cheque especial (15% a.m.) e renegociar de cabeça erguida</li>
            <li>Por que empréstimo para tapar buraco é gasolina no incêndio</li>
            <li>Sinal de entrada (30–50%), entregas por etapa e recorrência no cartão</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 05: Cliente VIP Atrasado Quer Pedido Urgente + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 06</span>
            <h3 class="mod-title">Orçamento, Reinvestimento, Automação &amp; Governança</h3>
          </div>
          <ul class="mod-list">
            <li>Orçamento Base Zero (OBZ) e revisão tributária anual em novembro</li>
            <li>Regra 50/30/20 do lucro trimestral + dividendos limpos para os sócios</li>
            <li>ERPs acessíveis (R$ 80–250/mês) e fim do caderninho caro</li>
            <li>A Reunião Mensal do Dia 08: zero vitimismo e ação com dono e prazo</li>
            <li>Os 10 Mandamentos do Caixa Blindado para pregar na parede</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 06: Abrir a 2ª Filial ou Proteger a Matriz? + Checklist</div>
        </article>
      </div>

      <div class="appendices-strip">
        <div class="app-card">
          <span class="app-badge">APÊNDICE A</span>
          <div>
            <h4>Guia de Bolso: Fórmulas, Tabelas &amp; Termômetro de UTI</h4>
            <p>Tabela Markup ≠ Margem, Tabela da Bomba dos Descontos, Termômetro de Saúde vs. UTI (Bruta, EBITDA, Líquida, Giro, LTV/CAC) e Regra 50/30/20 em uma página para colar na parede.</p>
          </div>
        </div>
        <div class="app-card">
          <span class="app-badge">APÊNDICE B</span>
          <div>
            <h4>Glossário Sem Juridiquês (16 Termos Que Salvam CNPJs)</h4>
            <p>Pró-Labore, Caixa vs. Competência, DRE, EBITDA, Margem de Contribuição, Break-Even, PMR/PMP, Efeito Tesoura, Curva ABC, CAC/LTV, OBZ e Runway em português cristalino.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 4: FILTRO DIRETO ==================== -->
  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-gold">FILTRO SINCERO ANTES DE COMPRAR</div>
        <h2 class="section-title">Este E-book é Para Você?</h2>
      </div>

      <div class="filter-grid">
        <div class="filter-box yes">
          <h3>✓ SIM, é para você se...</h3>
          <ul class="filter-list">
            <li><span class="f-icon">✓</span><span>Você fatura todo mês, rala como nunca, mas quando olha o extrato fica a dúvida: “para onde diabos foi o meu dinheiro?”</span></li>
            <li><span class="f-icon">✓</span><span>Não aguenta 40 horas de videoaula enrolada de guru de palco e quer um manual direto, ácido e aplicável já na segunda-feira.</span></li>
            <li><span class="f-icon">✓</span><span>Quer parar de chutar preço, cancelar a guerra de descontos e saber exatamente quanto lucra de verdade em cada produto ou serviço.</span></li>
            <li><span class="f-icon">✓</span><span>Está pronto para receber umas verdades bem-humoradas na cara para finalmente separar PF/PJ, cobrar inadimplentes e construir reserva de caixa.</span></li>
          </ul>
        </div>

        <div class="filter-box no">
          <h3>✕ NÃO é para você se...</h3>
          <ul class="filter-list">
            <li><span class="f-icon">✕</span><span>Você prefere continuar usando o “Excel da Esperança”, rezando para dezembro pagar a bagunça dos outros onze meses.</span></li>
            <li><span class="f-icon">✕</span><span>Se ofende fácil quando alguém brinca com a verdade matemática e prefere alguém passando a mão na sua cabeça enquanto o caixa sangra.</span></li>
            <li><span class="f-icon">✕</span><span>Acha demais separar 15 minutos por dia para conciliar o banco e prefere descobrir o rombo só quando o boleto vai para protesto.</span></li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 5: OFERTA IRRECUSÁVEL ==================== -->
  <section class="section" id="oferta">
    <div class="container">
      <div class="offer-wrap">
        <div class="offer-crest">
          <img src="imagens/logo-all-solutions-ebook.jpg" alt="All Solutions — Cyber Executive Academy" />
        </div>

        <div class="sec-tag sec-tag-emerald">ACESSO VITALÍCIO • ENTREGA AUTOMÁTICA</div>
        <h2 class="offer-title">{BOOK_TITLE}</h2>
        <p class="offer-sub">E-book Editorial A4 (Versão 1.0 • 50 Páginas) • Download imediato em PDF de alta resolução</p>

        <ul class="offer-checklist">
          <li><span class="chk">✓</span><span><strong>50 páginas A4 diagramadas</strong> (tela + pronto para impressão)</span></li>
          <li><span class="chk">✓</span><span><strong>6 Módulos &amp; 30 Lições Ilustradas</strong> sem enrolação</span></li>
          <li><span class="chk">✓</span><span><strong>6 Estudos de Caso Comentados</strong> da vida real de PMEs</span></li>
          <li><span class="chk">✓</span><span><strong>6 Planos de Ação Imprimíveis</strong> com checklists práticos</span></li>
          <li><span class="chk">✓</span><span><strong>Guia de Bolso completo</strong> (Markup, Descontos e Termômetro UTI)</span></li>
          <li><span class="chk">✓</span><span><strong>Glossário de 16 termos</strong> sem contadorês</span></li>
        </ul>

        <div class="pricing-compare">
          <div class="price-option card-opt">
            <div class="po-top">
              <span class="po-label">Cartão de Crédito</span>
            </div>
            <div class="po-price">{PRICE_CARD}</div>
            <div class="po-note">Valor padrão no {GATEWAY_NAME}</div>
          </div>

          <div class="price-option pix-opt">
            <div class="po-top">
              <span class="po-label">⚡ Pagamento no Pix</span>
              <span class="po-discount-pill">{PIX_DISCOUNT_PCT}% DE DESCONTO</span>
            </div>
            <div>
              <span class="po-old">{PRICE_CARD}</span>
              <span class="po-price">{PRICE_PIX}</span>
            </div>
            <div class="po-note">Economia imediata de <strong>{PIX_SAVINGS}</strong> • Liberação em segundos</div>
          </div>
        </div>

        <a href="{CHECKOUT_URL}" target="_blank" rel="noopener" class="btn btn-pix btn-xl js-checkout-link">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
          SIM! QUERO SALVAR MEU CAIXA POR {PRICE_PIX} NO PIX
        </a>

        <div class="offer-meta-row">
          <span>🔒 Checkout 100% Criptografado</span>
          <span>📩 Receba no E-mail em Segundos</span>
          <span>📱 Celular, Tablet, PC e Impressão A4</span>
        </div>

        <div class="guarantee-strip">
          <div class="g-badge">
            <strong>7</strong>
            DIAS
          </div>
          <p>
            <strong>Garantia Blindada de Risco Zero:</strong> baixe o e-book, devore os 6 módulos, recalcule seus preços e aplique o checklist no seu caixa. Se em até 7 dias você não sentir que este manual vale dezenas de vezes mais do que {PRICE_PIX}, peça reembolso integral direto pela plataforma — sem letras miúdas e sem drama.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 6: FAQ ==================== -->
  <section class="section section-alt" id="faq">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-gold">RESPOSTAS SEM ENROLAÇÃO</div>
        <h2 class="section-title">Perguntas Frequentes</h2>
      </div>

      <div class="faq-list">
        <div class="faq-item active">
          <button class="faq-q" type="button">
            <span>Como garanto os {PIX_DISCOUNT_PCT}% de desconto no Pix ({PRICE_PIX})?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              É automático: clique no botão de compra na seção da oferta para abrir o {GATEWAY_NAME}. Ao escolher a opção <strong>Pix</strong>, o desconto de {PIX_DISCOUNT_PCT}% é aplicado sobre o valor de {PRICE_CARD}, fechando em <strong>{PRICE_PIX}</strong> (economia exata de {PIX_SAVINGS}) com liberação instantânea.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Como e quando recebo o e-book após pagar?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              A entrega é 100% digital e automática. Assim que o pagamento é confirmado (no Pix leva poucos segundos), você recebe um e-mail com o link direto para baixar o PDF A4 em alta resolução e mantê-lo salvo para sempre.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Consigo ler no celular e também imprimir no escritório?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              Sim! O miolo foi diagramado em formato A4 Editorial de fundo branco limpo, alto contraste e sumário clicável. Fica nítido no celular, tablet e notebook, e econômico para imprimir e colar o Guia de Bolso, os 10 Mandamentos e os checklists direto na sua mesa.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Sou MEI, prestador de serviços ou tenho comércio pequeno. Serve para mim?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              Com certeza — na verdade, quanto antes você arruma o caixa, menos dinheiro perde crescendo torto. O livro cobre tanto <strong>produtos (comércio/indústria)</strong> com Fórmula do Divisor e Giro de Estoque quanto <strong>serviços</strong> com cálculo real de Hora Técnica, ociosidade e contratos recorrentes.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Este produto é um curso em vídeo ou um e-book em PDF?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              É um <strong>E-book Editorial completo em PDF (50 páginas A4)</strong> — criado para empresários ocupados que querem absorver toda a metodologia em poucas horas de leitura direta e ter um manual permanente de consulta na mesa, sem depender de plataforma ou dezenas de horas de vídeo.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>A compra é segura? E se eu não gostar do tom direto do livro?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              100% segura com criptografia bancária e entrega automática. Além disso, você tem <strong>7 dias de garantia incondicional</strong>: se achar que prefere voltar para o “Excel da Esperança”, basta solicitar reembolso total dentro do prazo sem burocracia.
            </div>
          </div>
        </div>
      </div>

      <div style="text-align: center; margin-top: 38px;">
        <a href="#oferta" class="btn btn-gold btn-lg">
          Ver Oferta Especial no Pix — {PRICE_PIX} ↑
        </a>
      </div>
    </div>
  </section>

  <!-- ==================== FOOTER ==================== -->
  <footer class="site-footer">
    <div class="container">
      <div class="footer-brand">
        <div class="brand-crest-ring" style="width:38px; height:38px;">
          <img src="imagens/logo-all-solutions-ebook.jpg" alt="All Solutions" />
        </div>
        <div class="brand-text" style="text-align:left;">
          <span class="brand-main">ALL <span>SOLUTIONS</span></span>
          <span class="brand-sub">Cyber Executive Academy</span>
        </div>
      </div>
      <p class="footer-copy">
        © All Solutions • Cyber Executive Academy — Todos os direitos reservados • E-book Versão 1.0
      </p>
      <p class="footer-disclaimer">
        <strong>Aviso Legal:</strong> Todo o conteúdo deste e-book possui caráter estritamente educacional, gerencial e informativo, não substituindo o acompanhamento individualizado de contador habilitado (CRC), advogado tributarista/trabalhista ou consultoria financeira dedicada ao seu CNPJ. Os resultados dependem da disciplina e execução de cada gestor.
      </p>
    </div>
  </footer>

  <!-- BARRA STICKY MOBILE -->
  <div class="mobile-sticky-cta" aria-label="Oferta rápida no Pix">
    <div class="msc-price">
      <small>{PIX_DISCOUNT_PCT}% OFF no Pix</small>
      <strong>{PRICE_PIX}</strong>
    </div>
    <a href="#oferta" class="btn btn-pix btn-sm" style="flex:1;">
      Ver Oferta Pix →
    </a>
  </div>

  <!-- LIGHTBOX DE AMPLIAÇÃO DAS PRÉVIAS -->
  <div class="lightbox" id="preview-lightbox" role="dialog" aria-modal="true" aria-label="Prévia ampliada do e-book">
    <div class="lightbox-inner">
      <button type="button" class="lightbox-close" id="lightbox-close" aria-label="Fechar">×</button>
      <img id="lightbox-img" src="" alt="Prévia ampliada" />
      <div class="lightbox-cap" id="lightbox-cap"></div>
    </div>
  </div>

  <script>
  document.addEventListener('DOMContentLoaded', () => {{
    // 1. FAQ Accordion
    const items = document.querySelectorAll('.faq-item');
    items.forEach((item) => {{
      const btn = item.querySelector('.faq-q');
      const ans = item.querySelector('.faq-a');
      if (item.classList.contains('active') && ans) {{
        ans.style.maxHeight = ans.scrollHeight + 'px';
      }}
      btn.addEventListener('click', () => {{
        const open = item.classList.contains('active');
        items.forEach((other) => {{
          other.classList.remove('active');
          const oa = other.querySelector('.faq-a');
          if (oa) oa.style.maxHeight = null;
        }});
        if (!open) {{
          item.classList.add('active');
          ans.style.maxHeight = ans.scrollHeight + 'px';
        }}
      }});
    }});

    // 2. Lightbox de prévia das páginas do e-book
    const lb = document.getElementById('preview-lightbox');
    const lbImg = document.getElementById('lightbox-img');
    const lbCap = document.getElementById('lightbox-cap');
    const lbClose = document.getElementById('lightbox-close');

    document.querySelectorAll('.js-preview').forEach((card) => {{
      card.addEventListener('click', () => {{
        lbImg.src = card.dataset.src;
        lbCap.textContent = card.dataset.caption || '';
        lb.classList.add('open');
      }});
    }});

    const closeLb = () => lb.classList.remove('open');
    lbClose.addEventListener('click', closeLb);
    lb.addEventListener('click', (e) => {{ if (e.target === lb) closeLb(); }});
    document.addEventListener('keydown', (e) => {{ if (e.key === 'Escape') closeLb(); }});

    // 3. Propagação automática de parâmetros UTM / tracking para o checkout
    const qs = window.location.search;
    if (qs && qs.length > 1) {{
      document.querySelectorAll('.js-checkout-link').forEach((a) => {{
        const sep = a.href.includes('?') ? '&' : '?';
        a.href = a.href + sep + qs.substring(1);
      }});
    }}
  }});
  </script>
</body>
</html>
'''
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Landing page gerada com sucesso: {OUT_HTML} ({len(html):,} bytes)")


if __name__ == "__main__":
    build_landing_html()
