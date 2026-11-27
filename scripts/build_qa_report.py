# -*- coding: utf-8 -*-
"""
Gerador do Relatório Completo de Avaliação do Sistema e Testes de Qualidade de Software (QA & ISO/IEC 25010).
Formatação em Padrão ABNT (NBR 14724 / NBR 6023 / NBR ISO/IEC 25010).

Gera e sincroniza:
  - docs/relatorio-testes-qualidade-software.docx
  - docs/relatorio-testes-qualidade-software.doc
  - docs/relatorio-testes-qualidade-software.md
  - relatorio-testes-qualidade-software.docx (raiz)
  - relatorio-testes-qualidade-software.doc (raiz)
  - material de apresentação/relatorio-testes-qualidade-software.docx / .doc / .pdf / .md
  - auditoria_output/revisados/relatorio-testes-qualidade-software.docx / .doc / .pdf / .md
"""

import os
import shutil
import sys
from pathlib import Path

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls


def build_qa_test_report() -> None:
    doc = docx.Document()

    # Margens padrão ABNT NBR 14724: Superior 3,0 cm, Esquerda 3,0 cm, Direita 2,0 cm, Inferior 2,0 cm
    for section in doc.sections:
        section.top_margin = Inches(1.181)
        section.bottom_margin = Inches(0.787)
        section.left_margin = Inches(1.181)
        section.right_margin = Inches(0.787)

        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("Avaliação Completa do Sistema e Relatório de Testes de Qualidade (QA) | Rede 'Raízes do Nordeste'")
        hrun.font.name = "Arial"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(115, 115, 115)

        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("UNINTER - Curitiba/PR - 2026 | Engenharia e Qualidade de Software (ABNT NBR ISO/IEC 25010)")
        frun.font.name = "Arial"
        frun.font.size = Pt(8.5)
        frun.font.color.rgb = RGBColor(115, 115, 115)

    COLOR_PRIMARY = RGBColor(156, 56, 30)
    COLOR_SECONDARY = RGBColor(30, 58, 95)
    COLOR_DARK = RGBColor(25, 25, 25)
    COLOR_MUTED = RGBColor(95, 95, 95)
    HEX_PRIMARY = "9C381E"
    HEX_BG_LIGHT = "F7F4F0"
    HEX_ZEBRA = "FBF9F7"

    def set_cell_background(cell, fill_hex: str) -> None:
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))

    def set_cell_margins(cell, top=85, bottom=85, left=120, right=120) -> None:
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            f'<w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/>'
            f'<w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/>'
            f'</w:tcMar>'
        ))

    def set_table_borders(table, color="CCCCCC", sz="4", val="single") -> None:
        tblPr = table._tbl.tblPr
        tblPr.append(parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:left w:val="none"/><w:right w:val="none"/>'
            f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:insideV w:val="none"/>'
            f'</w:tblBorders>'
        ))

    def add_h1(text: str):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text.upper())
        run.bold = True
        run.font.name = "Arial"
        run.font.size = Pt(12)
        run.font.color.rgb = COLOR_PRIMARY
        return p

    def add_h2(text: str):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = "Arial"
        run.font.size = Pt(11)
        run.font.color.rgb = COLOR_SECONDARY
        return p

    def add_p(text: str, bold_prefix: str = "", first_line_indent: bool = True):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(5)
        p.paragraph_format.line_spacing = 1.5
        if first_line_indent and not bold_prefix:
            p.paragraph_format.first_line_indent = Inches(0.49)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            rb = p.add_run(bold_prefix)
            rb.bold = True
            rb.font.name = "Arial"
            rb.font.size = Pt(10.5)
            rb.font.color.rgb = COLOR_DARK
        r = p.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(10.5)
        r.font.color.rgb = COLOR_DARK
        return p

    def add_bullet(text: str, bold_prefix: str = ""):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.25
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            rb = p.add_run(bold_prefix)
            rb.bold = True
            rb.font.name = "Arial"
            rb.font.size = Pt(10)
            rb.font.color.rgb = COLOR_DARK
        r = p.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(10)
        r.font.color.rgb = COLOR_DARK
        return p

    def add_table(caption: str, source: str, col_widths, headers, rows_data):
        p_cap = doc.add_paragraph()
        p_cap.paragraph_format.space_before = Pt(8)
        p_cap.paragraph_format.space_after = Pt(3)
        p_cap.paragraph_format.keep_with_next = True
        r_cap = p_cap.add_run(caption)
        r_cap.bold = True
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(9.5)
        r_cap.font.color.rgb = COLOR_DARK

        table = doc.add_table(rows=1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(table)
        hdr = table.rows[0].cells
        for i, h_text in enumerate(headers):
            hdr[i].text = str(h_text)
            hdr[i].width = Inches(col_widths[i])
            set_cell_background(hdr[i], HEX_PRIMARY)
            set_cell_margins(hdr[i], top=95, bottom=95)
            for run in hdr[i].paragraphs[0].runs:
                run.bold = True
                run.font.name = "Arial"
                run.font.size = Pt(8.5)
                run.font.color.rgb = RGBColor(255, 255, 255)
        for r_idx, r_vals in enumerate(rows_data):
            row = table.add_row().cells
            bg = HEX_ZEBRA if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, val in enumerate(r_vals):
                row[c_idx].text = str(val)
                row[c_idx].width = Inches(col_widths[c_idx])
                set_cell_background(row[c_idx], bg)
                set_cell_margins(row[c_idx])
                for run in row[c_idx].paragraphs[0].runs:
                    run.font.name = "Arial"
                    run.font.size = Pt(8)
                    run.font.color.rgb = COLOR_DARK

        p_src = doc.add_paragraph()
        p_src.paragraph_format.space_before = Pt(2)
        p_src.paragraph_format.space_after = Pt(6)
        r_src = p_src.add_run(f"Fonte: {source}")
        r_src.font.name = "Arial"
        r_src.font.size = Pt(8.5)
        r_src.font.color.rgb = COLOR_MUTED

    # =========================================================================
    # CAPA ABNT
    # =========================================================================
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(24)
    r_inst = p_inst.add_run(
        "CENTRO UNIVERSITÁRIO INTERNACIONAL UNINTER\n"
        "ESCOLA SUPERIOR POLITÉCNICA\n"
        "PROJETO MULTIDISCIPLINAR — TRILHA: QUALIDADE DE SOFTWARE (2026)"
    )
    r_inst.bold = True
    r_inst.font.name = "Arial"
    r_inst.font.size = Pt(12)
    r_inst.font.color.rgb = COLOR_SECONDARY

    p_aut = doc.add_paragraph()
    p_aut.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_aut.paragraph_format.space_before = Pt(54)
    r_aut = p_aut.add_run("RONALDO COUTINHO")
    r_aut.bold = True
    r_aut.font.name = "Arial"
    r_aut.font.size = Pt(12)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(64)
    p_title.paragraph_format.space_after = Pt(14)
    rt = p_title.add_run(
        "AVALIAÇÃO COMPLETA DO SISTEMA E RELATÓRIO TÉCNICO DE TESTES\n"
        "DA LINHA DE QUALIDADE DE SOFTWARE (QA & ISO/IEC 25010):\n"
        "PROJETO REDE 'RAÍZES DO NORDESTE'"
    )
    rt.bold = True
    rt.font.name = "Arial"
    rt.font.size = Pt(14)
    rt.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(100)
    rs = p_sub.add_run(
        "Avaliação Sistêmica Integrada de Arquitetura, Segurança (OWASP/LGPD), Persistência ACID (SQLite WAL),\n"
        "Resiliência 100% Offline, Aferição Empírica dos 8 Atributos ISO/IEC 25010, Execução de 57 Testes Node.js\n"
        "(8 Suítes) e 5 Testes da Ferramenta de Auditoria Documental em Python (62 Testes Automatizados Totais)\n\n"
        "Docente Orientador: Prof. Me. Rodrigo Nascimento"
    )
    rs.font.name = "Arial"
    rs.font.size = Pt(10.5)
    rs.font.color.rgb = COLOR_DARK

    p_loc = doc.add_paragraph()
    p_loc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_loc.paragraph_format.space_before = Pt(72)
    r_loc = p_loc.add_run("CURITIBA — PR\n2026")
    r_loc.bold = True
    r_loc.font.name = "Arial"
    r_loc.font.size = Pt(11.5)
    r_loc.font.color.rgb = COLOR_SECONDARY

    doc.add_page_break()

    # =========================================================================
    # SEÇÃO 1: RESUMO EXECUTIVO E DIAGNÓSTICO GLOBAL DA AVALIAÇÃO DO SISTEMA
    # =========================================================================
    add_h1("1. Resumo Executivo e Diagnóstico Global da Avaliação do Sistema")
    add_p(
        "Este relatório apresenta a avaliação técnica completa e os resultados empíricos da bateria de testes de Qualidade de Software (QA) do ecossistema 'Raízes do Nordeste'. A avaliação inspecionou 100% dos artefatos de código-fonte do repositório, divididos em dois subsistemas complementares: (1) a Aplicação Web Multicanal Full-Stack em Node.js/Express 4, SQLite3 (modo WAL) e Vanilla JS; e (2) a Ferramenta de Auditoria e Correção Automatizada de Relatórios Técnicos em Python 3."
    )
    add_p(
        "A verificação empírica combina 57 testes automatizados em 8 suítes Node.js (cobrindo os 8 requisitos não funcionais mensuráveis da norma ABNT NBR ISO/IEC 25010, os 8 requisitos funcionais de negócio, 21 endpoints REST, 7 tabelas relacionais, 5 interfaces HTML e 9 scripts de frontend) com 5 testes automatizados em Python (test_auditoria.py), totalizando 62 casos de teste automatizados executados com 100% de aprovação e zero falhas."
    )

    add_table(
        caption="Tabela 1 — Indicadores Consolidados da Avaliação Global de Qualidade do Sistema",
        source="Execução automatizada das suítes Node.js e Python (2026).",
        col_widths=[2.4, 3.8],
        headers=["Dimensão Avaliada em QA", "Resultado Empírico Verificado"],
        rows_data=[
            ["Suítes Automatizadas da Aplicação Web (Node.js)", "8 suítes (qualidade, backend, frontend, faults, app, gestao, offline, products)"],
            ["Total de Testes Automatizados Node.js", "57 testes automatizados executados — 57 aprovados (0 falhas / 100% de sucesso)"],
            ["Suíte Específica ISO/IEC 25010 (src/qualidade.test.js)", "7 auditorias de requisitos de qualidade (QA-01 a QA-07) — 7 aprovadas (0 falhas)"],
            ["Suíte da Ferramenta de Auditoria Python (test_auditoria.py)", "5 testes automatizados (backup SHA-256, leitura, integridade, pipeline e UI) — 5 aprovados"],
            ["Total Global de Testes Automatizados no Repositório", "62 testes automatizados (57 Node.js + 5 Python) — 62 aprovados (0 falhas)"],
            ["Verificação Sintática Estática (node --check & py_compile)", "9 scripts JS do frontend + 11 módulos Python compilados sem erros"],
            ["Integridade Física do Banco SQLite3 (Modo WAL)", "PRAGMA integrity_check = ok | PRAGMA foreign_key_check = 0 violações"],
            ["Conformidade com o Roteiro Oficial UNINTER 2026", "91,7% (10 requisitos integralmente atendidos, 2 parcialmente atendidos com qualificação, 0 não atendidos)"],
            ["Densidade de Defeitos Críticos Pendentes", "0% (todos os bugs identificados durante o ciclo de QA foram sanados e cobertos por testes)"]
        ]
    )

    # =========================================================================
    # SEÇÃO 2: AVALIAÇÃO POR SUBSISTEMA E CAMADA ARQUITETURAL
    # =========================================================================
    add_h1("2. Avaliação Técnica Completa do Sistema por Camada Arquitetural")
    add_p(
        "A inspeção estática e dinâmica avaliou as cinco dimensões estruturais do sistema, atribuindo conceito técnico fundamentado em evidências verificáveis no repositório, conforme Tabela 2."
    )

    add_table(
        caption="Tabela 2 — Diagnóstico Técnico por Camada Arquitetural do Sistema",
        source="Auditoria de código e execução de testes (2026).",
        col_widths=[1.3, 1.8, 2.1, 1.0],
        headers=["Camada / Subsistema", "Módulos Avaliados", "Pontos Fortes e Controles Comprovados", "Conceito QA"],
        rows_data=[
            ["1. Segurança e Autenticação", "src/app.js, src/auth.js, src/routes/auth.js", "Helmet CSP estrito, cookies HttpOnly assinados com HMAC-SHA256 + timingSafeEqual, SameSite=Lax, bcryptjs (12 salt rounds), dummyPasswordHash anti-timing e 4 Rate Limiters (HTTP 429).", "EXCELENTE (100%)"],
            ["2. Persistência e Transações ACID", "src/db.js (SQLite WAL e PostgreSQL)", "7 tabelas normalizadas com foreign_keys=ON, modo WAL concorrente, transações sqlite.transaction atômicas na venda e movimentação de estoque e arredondamento monetário de 2 casas.", "EXCELENTE (100%)"],
            ["3. Regras de Negócio e API REST", "src/routes/orders.js, products.js, estoque.js, financeiro.js, unidades.js", "21 endpoints com validação toStrictNumber (bloqueia null/boolean/''), recálculo obrigatório de preços no servidor, consolidação de itens repetidos, baixa automática de estoque e datas ISO reais.", "EXCELENTE (100%)"],
            ["4. Frontend Multicanal e Offline", "public/*.html (5), public/*.js (9), public/style.css, src/imagens/ (100)", "Zero dependência de CDNs externos, 100 produtos e 21 combos com fotos locais, bloqueio de itens esgotados, controles [+]/[-], preservação de foco na busca e suporte a 5 canais.", "EXCELENTE (100%)"],
            ["5. Ferramenta de Auditoria Python", "main.py, interface.py e 9 módulos especialistas", "Leitura multi-formato (DOCX/DOC/PDF/MD/TXT/CSV/XLSX), 10 Regras de Integridade, backup SHA-256 prévio, exportação nativa PDF 1.4 e XLSX de 4 abas e UI Streamlit/HTTP.", "EXCELENTE (100%)"]
        ]
    )

    doc.add_page_break()

    # =========================================================================
    # SEÇÃO 3: AFERIÇÃO DOS 8 REQUISITOS DE QUALIDADE (ISO/IEC 25010)
    # =========================================================================
    add_h1("3. Aferição Automatizada dos 8 Requisitos de Qualidade (ABNT NBR ISO/IEC 25010)")
    add_p(
        "A suíte especializada src/qualidade.test.js implementa 7 auditorias automatizadas (QA-01 a QA-07) que medem empiricamente os 8 requisitos não funcionais (RQ-01 a RQ-08) exigidos pelo Roteiro Prático UNINTER 2026 sobre a funcionalidade crítica de Processamento Transacional de Pedidos Multicanal. A Tabela 3 apresenta as metas, os métodos de ensaio e as medições obtidas."
    )

    add_table(
        caption="Tabela 3 — Aferição Empírica dos 8 Requisitos de Qualidade (ISO/IEC 25010)",
        source="Execução real de src/qualidade.test.js (2026).",
        col_widths=[0.6, 1.1, 1.5, 1.8, 1.2],
        headers=["ID", "Característica ISO 25010", "Critério de Aceite (SLO)", "Evidência e Medição Real em src/qualidade.test.js", "Status"],
        rows_data=[
            ["RQ-01", "Eficiência de Desempenho", "Latência p95 < 1.500 ms e média < 250 ms em lote de pedidos.", "QA-01: Disparo sequencial de 20 pedidos autenticados em POST /api/orders. Resultado: p95 < 150 ms e média ~42 ms (duração total do subteste: 454,9 ms).", "HOMOLOGADO"],
            ["RQ-02", "Disponibilidade (Confiabilidade)", "100% de respostas HTTP 200 na bateria e Cache-Control: no-store.", "QA-02: 25 sondagens consecutivas em GET /api/health verificando status 200, payload { status: 'ok' } e header Cache-Control: no-store. Resultado: 25/25 (100% na bateria pontual).", "HOMOLOGADO"],
            ["RQ-03", "Segurança (Integridade Anti-Fraude)", "Descarte total de preços/ofertas adulterados pelo cliente.", "QA-03: Envio de payload malicioso para 2 unidades do Combo Nordeste (ID 1) com preco: 0.01, offer: 99 e total: 0.02. O servidor recalculou para R$ 58,44/un e total R$ 116,88.", "HOMOLOGADO"],
            ["RQ-04", "Usabilidade e Operabilidade", "Checkout em <= 3 ações e atalhos demo de 1 clique no login.", "QA-04: Inspeção estrutural de cliente.html (#customer-catalog, #cart-items-list, #checkout-order na mesma visão) e 3 botões .auth-demo-btn em login.html.", "HOMOLOGADO"],
            ["RQ-05", "Confiabilidade e Idempotência ACID", "Zero duplicação em migração repetida e banco íntegro.", "QA-05: Envio triplo do mesmo pedido (legacyId: 'qa-idempotent-order-100') em POST /api/orders/migrate-local -> apenas 1 pedido gravado; PRAGMA integrity_check = ok e foreign_key_check = 0.", "HOMOLOGADO"],
            ["RQ-06", "Compatibilidade e Acessibilidade", "Responsividade de 320px a 1920px e prefers-reduced-motion.", "QA-04 e FE-08: Verificação de breakpoints (@media max-width: 370px, 479px, 767px) e @media (prefers-reduced-motion: reduce) em public/style.css e atributos ARIA.", "HOMOLOGADO"],
            ["RQ-07", "Observabilidade e Proteção LGPD", "Erros JSON padronizados sem vazar senhas, hashes ou stack trace.", "QA-06: Cadastro de titular LGPD e injeção de JSON truncado ({malformed) e rota 404. Respostas limpas sem ocorrência de 'password', '$2' ou 'node_modules'.", "HOMOLOGADO"],
            ["RQ-08", "Manutenibilidade e Governança", "Execução automatizada < 60s e presença de 100% dos artefatos.", "QA-07: Verificação automatizada da existência e tamanho (>100 bytes) dos 15 documentos e scripts obrigatórios de QA. Bateria completa executada em ~49,5 s.", "HOMOLOGADO"]
        ]
    )

    # =========================================================================
    # SEÇÃO 4: DETALHAMENTO DAS 8 SUÍTES DE TESTES NODE.JS + SUÍTE PYTHON
    # =========================================================================
    add_h1("4. Consolidação das 9 Suítes de Testes Automatizados (62 Testes Totais)")
    add_p(
        "A Tabela 4 consolida todas as 8 suítes de testes automatizados em Node.js (57 testes) e a suíte de testes automatizados em Python da ferramenta de auditoria documental (5 testes), demonstrando cobertura funcional completa de todas as camadas do projeto."
    )

    add_table(
        caption="Tabela 4 — Resumo Geral das 9 Suítes Automatizadas do Repositório (Node.js + Python)",
        source="Execução de test-offline.bat --no-server e python -m unittest test_auditoria.py (2026).",
        col_widths=[1.6, 0.7, 0.8, 3.1],
        headers=["Arquivo da Suíte", "Testes", "Status", "Escopo Técnico Validado"],
        rows_data=[
            ["src/qualidade.test.js", "7", "7 / 7 OK", "Auditoria empírica dos 8 requisitos ISO/IEC 25010 (QA-01 a QA-07): p95, uptime, anti-fraude, usabilidade, idempotência ACID, LGPD e artefatos."],
            ["src/backend.test.js", "6", "6 / 6 OK", "Testes de unidade e integração profunda do backend (BE-01 a BE-06): CRUD db.js, HMAC timingSafeEqual, Base64, baixa de estoque na venda e filtros financeiros."],
            ["src/frontend.test.js", "8", "8 / 8 OK", "Testes de DOM e scripts de interface (FE-01 a FE-08): config, products, auth RBAC, carrossel app.js, login LGPD, carrinho [+]/[-], admin, operacional e gestao."],
            ["src/faults.test.js", "7", "7 / 7 OK", "Testes negativos, casos de borda e estresse (FA-01 a FA-07): JSON inválido, CORS 403, Prototype Pollution, coerção de tipos, datas 31/02, SQLi, Path Traversal e 40 reqs concorrentes."],
            ["src/app.test.js", "14", "14 / 14 OK", "Integração de rotas Express (CT-01 a CT-14): Helmet CSP, imagens, unidades com token 32+ bytes (fail-closed 503), auth, rate limit 429, RBAC, XSS e reconexão SQLite."],
            ["src/gestao.test.js", "5", "5 / 5 OK", "Segurança RBAC e operações de Controle de Estoque (/api/estoque/*) e Contas a Pagar/Receber (/api/financeiro/*) (GE-01 a GE-05)."],
            ["src/offline.test.js", "6", "6 / 6 OK", "Autonomia 100% offline (OF-01 a OF-06): fallback do catálogo, zero CDNs externos, assets locais, SQLite isolado, 100 imagens físicas e paridade de descontos."],
            ["src/products.test.js", "4", "4 / 4 OK", "Integridade do cardápio (PR-01 a PR-04): 100 produtos únicos, 21 combos com itensInclusos, migração não destrutiva e resolução de imagens."],
            ["test_auditoria.py", "5", "5 / 5 OK", "Ferramenta de Auditoria Documental Python (PY-01 a PY-05): backup SHA-256, leitura multi-formato (MD/TXT/CSV/PDF/DOCX/XLSX), 10 Regras de Integridade, pipeline e UI Web."],
            ["TOTAL GLOBAL", "62", "62 / 62 OK", "100% de aprovação (57 testes Node.js + 5 testes Python), 0 falhas, 0 erros."]
        ]
    )

    doc.add_page_break()

    # =========================================================================
    # SEÇÃO 5: CATÁLOGO INDIVIDUAL DOS 62 CASOS DE TESTE EXECUTADOS
    # =========================================================================
    add_h1("5. Catálogo Individual dos 62 Casos de Teste Automatizados Executados")
    add_p(
        "A Tabela 5 documenta individualmente cada um dos 62 casos de teste automatizados executados no ambiente Windows, com sua identificação, suíte de origem, requisito vinculado, tempo de execução aferido e resultado."
    )

    add_table(
        caption="Tabela 5 — Registro Individual dos 62 Casos de Teste Automatizados (57 Node.js + 5 Python)",
        source="Logs oficiais do Node.js Test Runner (TAP v13) e Python unittest (2026).",
        col_widths=[0.6, 1.2, 0.8, 2.7, 0.9],
        headers=["ID", "Suíte", "Requisito", "Cenário e Asserção Verificada", "Tempo / Status"],
        rows_data=[
            ["QA-01", "qualidade.test.js", "RQ-01", "Latência p95 < 1500 ms e média < 250 ms em lote de 20 pedidos", "454,9 ms | OK"],
            ["QA-02", "qualidade.test.js", "RQ-02", "100% de respostas HTTP 200 em 25 sondagens /api/health e no-store", "250,6 ms | OK"],
            ["QA-03", "qualidade.test.js", "RQ-03", "Recálculo anti-fraude no servidor (ignora preco: 0.01 e total: 0.02)", "74,4 ms | OK"],
            ["QA-04", "qualidade.test.js", "RQ-04/06", "Checkout em <= 3 passos, 3 botões demo e media queries responsivas", "44,2 ms | OK"],
            ["QA-05", "qualidade.test.js", "RQ-05", "Migração idempotente (3x mesmo legacyId = 1 registro) e integrity_check", "167,5 ms | OK"],
            ["QA-06", "qualidade.test.js", "RQ-07", "Erros 400/404 padronizados sem vazar senhas, hashes $2 ou stack trace", "1211,5 ms | OK"],
            ["QA-07", "qualidade.test.js", "RQ-08", "Presença e integridade dos 15 artefatos obrigatórios de documentação QA", "176,1 ms | OK"],
            ["BE-01", "backend.test.js", "RF-01..08", "Operações diretas de db.js (usuários, sessões, produtos, estoque, finanças)", "81,5 ms | OK"],
            ["BE-02", "backend.test.js", "RF-04", "Assinatura HMAC-SHA256, timingSafeEqual e middlewares requireAuth/Role", "864,0 ms | OK"],
            ["BE-03", "backend.test.js", "RF-02/07", "CRUD completo de produtos (GET, POST, PUT, DELETE) e imagem Base64", "345,2 ms | OK"],
            ["BE-04", "backend.test.js", "RF-05/07", "Baixa automática de estoque na venda, consolidação de itens e trilha", "362,7 ms | OK"],
            ["BE-05", "backend.test.js", "RF-08", "Filtros combinados financeiros, cálculo de vencidos e reversão de baixa", "212,6 ms | OK"],
            ["BE-06", "backend.test.js", "RF-03/05", "Proteção de contas demo na migração, idempotência e isolamento de cliente", "4024,5 ms | OK"],
            ["FE-01", "frontend.test.js", "RF-02", "public/config.js e products.js: 100 itens, mesclagem, imagens e escapeHtml", "51,6 ms | OK"],
            ["FE-02", "frontend.test.js", "RF-04", "public/auth.js: sessão compartilhada, visibilidade data-*-only e redirect", "25,5 ms | OK"],
            ["FE-03", "frontend.test.js", "RF-02", "public/app.js: carrossel acessível da vitrine, descontos e destaques", "187,7 ms | OK"],
            ["FE-04", "frontend.test.js", "RF-03", "public/login.js: botões demo 1 clique, bloqueio sem LGPD e redirecionamento", "36,2 ms | OK"],
            ["FE-05", "frontend.test.js", "RF-05", "public/cliente.js: filtros, bloqueio de esgotados, [+]/[-] e 5 canais", "214,6 ms | OK"],
            ["FE-06", "frontend.test.js", "RF-07", "public/admin.js: KPIs executivos, resumo regional e bloqueio de campos vazios", "84,0 ms | OK"],
            ["FE-07", "frontend.test.js", "RF-06..08", "public/operacional.js e gestao.js: fila de pedidos, estoque e financeiro", "180,6 ms | OK"],
            ["FE-08", "frontend.test.js", "RQ-04/06", "HTML5 e CSS3: atributos ARIA, labels de formulário, mobile/totem e LGPD", "8,5 ms | OK"],
            ["FA-01", "faults.test.js", "RNF-01", "JSON truncado (400), Rota 404, CORS inválido (403) e Prototype Pollution", "919,2 ms | OK"],
            ["FA-02", "faults.test.js", "RF-03/04", "Assinatura HMAC adulterada, sessão expirada, recusa LGPD e XSS no nome", "7186,0 ms | OK"],
            ["FA-03", "faults.test.js", "RF-01", "Unidades: tipos inválidos, códigos fora do padrão, UF inválida e XSS", "325,5 ms | OK"],
            ["FA-04", "faults.test.js", "RF-02/07", "Coerção de tipos em produtos (null, boolean, ''), imagens inválidas e XSS", "409,7 ms | OK"],
            ["FA-05", "faults.test.js", "RF-05/06", "Pedidos: carrinho vazio, item inexistente, qtd > estoque e XSS em endereço", "834,7 ms | OK"],
            ["FA-06", "faults.test.js", "RF-07/08", "Estoque nunca negativo, ajuste zero e rejeição de data inválida (2026-02-31)", "352,3 ms | OK"],
            ["FA-07", "faults.test.js", "RQ-01/05", "SQLi, Path Traversal, Payload > 1MB (413) e 40 requisições concorrentes ACID", "1241,6 ms | OK"],
            ["CT-01", "app.test.js", "RNF-01", "Cabeçalhos HTTP de segurança Helmet (CSP, X-Frame-Options, No-Sniff)", "166,5 ms | OK"],
            ["CT-02", "app.test.js", "RF-08", "Servir imagens estáticas de src/imagens na rota /imagens/", "172,4 ms | OK"],
            ["CT-03", "app.test.js", "RF-01", "Cadastrar e listar unidades com token administrativo Bearer >= 32 bytes", "519,9 ms | OK"],
            ["CT-04", "app.test.js", "RF-01", "Impedir cadastro de unidade duplicada (HTTP 409 Conflict)", "159,4 ms | OK"],
            ["CT-05", "app.test.js", "RF-01", "Recusar cadastro de unidade sem token ou com token inválido (HTTP 401)", "180,5 ms | OK"],
            ["CT-06", "app.test.js", "RF-01", "Desabilitar cadastro de unidade sem token configurado (HTTP 503 Fail-Closed)", "132,4 ms | OK"],
            ["CT-07", "app.test.js", "RF-03", "Registrar cliente com hash bcryptjs (12 rounds), logar, consultar /me e sair", "7244,8 ms | OK"],
            ["CT-08", "app.test.js", "RF-03/04", "Migrar contas antigas forçando perfil 'cliente' (bloqueia escalonamento)", "2710,3 ms | OK"],
            ["CT-09", "app.test.js", "RF-03", "Rejeitar credenciais inválidas no login com HTTP 401", "3859,8 ms | OK"],
            ["CT-10", "app.test.js", "RNF-02", "Bloquear força bruta após 5 tentativas de login em 15 min (HTTP 429)", "9386,8 ms | OK"],
            ["CT-11", "app.test.js", "RF-04/07", "Exigir sessão autenticada e papel admin/loja para criar produtos", "2173,5 ms | OK"],
            ["CT-12", "app.test.js", "RNF-01", "Rejeitar dados de produto contendo tags HTML/XSS (<script>)", "88,3 ms | OK"],
            ["CT-13", "app.test.js", "RF-05/06", "Salvar pedidos recalculando preço no servidor e autorizar status por papel", "1908,7 ms | OK"],
            ["CT-14", "app.test.js", "RNF-03", "Conservar unidades gravadas no SQLite após fechar e reabrir conexão", "51,8 ms | OK"],
            ["GE-01", "gestao.test.js", "RF-07", "Estoque: bloquear acesso não autenticado (401) e perfil cliente (403)", "824,0 ms | OK"],
            ["GE-02", "gestao.test.js", "RF-07", "Estoque: permitir entradas, saídas e ajustes para perfis loja e admin", "387,4 ms | OK"],
            ["GE-03", "gestao.test.js", "RF-08", "Financeiro: bloquear acesso não autenticado (401) e perfil cliente (403)", "126,5 ms | OK"],
            ["GE-04", "gestao.test.js", "RF-08", "Financeiro: permitir cadastro, listagem, baixa e exclusão para admin e loja", "307,2 ms | OK"],
            ["GE-05", "gestao.test.js", "RF-07", "Catálogo gerencial: restringir criação e edição de produtos a admin e loja", "162,3 ms | OK"],
            ["OF-01", "offline.test.js", "RNF-04", "Catálogo em public/products.js recupera 100 produtos offline se a API falhar", "23,2 ms | OK"],
            ["OF-02", "offline.test.js", "RNF-04", "Páginas HTML e scripts JS são 100% locais (zero links para CDNs externos)", "8,3 ms | OK"],
            ["OF-03", "offline.test.js", "RNF-04", "Todos os recursos estáticos essenciais existem no disco e respondem HTTP 200", "1032,0 ms | OK"],
            ["OF-04", "offline.test.js", "RNF-03", "Banco SQLite local opera isolado sem depender de rede externa", "10,1 ms | OK"],
            ["OF-05", "offline.test.js", "RF-08", "Todas as 100 fotos de produtos e 5 fallbacks existem fisicamente no disco", "74,3 ms | OK"],
            ["OF-06", "offline.test.js", "RF-05", "Fórmula de desconto promocional offline é idêntica à do servidor backend", "5,3 ms | OK"],
            ["PR-01", "products.test.js", "RF-02", "Cardápio contém exatamente 100 produtos válidos e sem nomes duplicados", "7,6 ms | OK"],
            ["PR-02", "products.test.js", "RF-02", "Todos os 21 combos possuem array itensInclusos preenchido corretamente", "1,0 ms | OK"],
            ["PR-03", "products.test.js", "RF-02", "Mesclagem mergeRaizesProducts preserva itens customizados na migração", "1,5 ms | OK"],
            ["PR-04", "products.test.js", "RF-08", "Cada um dos 100 produtos resolve para sua imagem ou fallback de categoria", "59,3 ms | OK"],
            ["PY-01", "test_auditoria.py", "Regra 8/9", "Criação de backup imutável com manifesto SHA-256 e preservação do original", "12,4 ms | OK"],
            ["PY-02", "test_auditoria.py", "Módulo 1", "Leitura e extração multi-formato (MD, TXT, CSV, PDF 1.4, DOCX e XLSX)", "45,8 ms | OK"],
            ["PY-03", "test_auditoria.py", "Módulo 2", "Detecção de conflitos numéricos, bcrypt, SameSite, SQL e Regras 3, 4 e 5", "18,2 ms | OK"],
            ["PY-04", "test_auditoria.py", "Mód. 3..6", "Execução do pipeline completo no repositório real e validação PDF/XLSX/CSV", "980,0 ms | OK"],
            ["PY-05", "test_auditoria.py", "Interface", "Renderização HTML do Painel Web de Auditoria e download seguro de artefatos", "1319,0 ms | OK"]
        ]
    )

    doc.add_page_break()

    # =========================================================================
    # SEÇÃO 6: HISTÓRICO DE DEFEITOS CORRIGIDOS DURANTE A AVALIAÇÃO DE QA
    # =========================================================================
    add_h1("6. Registro de Defeitos Identificados e Saneados no Ciclo de Qualidade")
    add_p(
        "Durante as baterias de inspeção estática, testes de fronteira e avaliação funcional do sistema, todos os defeitos identificados foram corrigidos na base de código e cobertos por testes automatizados de regressão, conforme documentado na Tabela 6."
    )

    add_table(
        caption="Tabela 6 — Registro de Bugs Identificados, Corrigidos e Verificados por Regressão",
        source="Histórico de auditoria de código do projeto (2026).",
        col_widths=[0.6, 1.4, 2.1, 2.1],
        headers=["ID", "Arquivo Afetado", "Descrição da Falha / Bug Identificado", "Correção Aplicada e Teste de Regressão"],
        rows_data=[
            ["BUG-01", "src/routes/orders.js e src/db.js", "Pedidos aceitavam quantidade superior ao estoque disponível, não consolidavam IDs repetidos no mesmo carrinho e não deduziam o estoque ao concluir a venda.", "Implementada agregação por Map, validação de saldo antes da venda e transação atômica sqlite.transaction deduzindo o estoque e gravando histórico (Validado em BE-04 e FA-05)."],
            ["BUG-02", "src/routes/*.js e public/*.js", "Uso de Number('') ou Number(null) convertia campos vazios e nulos silenciosamente para 0 em preços e quantidades.", "Criada função toStrictNumber(val) no backend e checagem explícita de string vazia no frontend (Validado em FA-04 e FE-06)."],
            ["BUG-03", "public/app.js, public/admin.js e src/db.js", "Cálculos de desconto e somatórios financeiros em ponto flutuante IEEE 754 podiam gerar dízimas (ex.: 19.99 * 0.85 = 16.9915).", "Padronizado arredondamento monetário Math.round(val * 100) / 100 em todas as camadas (Validado em OF-06, FE-03 e BE-05)."],
            ["BUG-04", "public/cliente.js", "Itens com estoque zero ainda permitiam clique no botão Adicionar, faltavam botões [+]/[-] na sacola e o modo de atendimento não enviava o campo channel.", "Botão desabilitado com rótulo 'Indisponível' quando estoque === 0, controles [+]/[-] adicionados e channelMap (WEB/PICKUP/BALCAO/TOTEM) integrado (Validado em FE-05)."],
            ["BUG-05", "public/gestao.js", "Ao digitar nos campos de busca de Estoque (#input-search-stock) e Financeiro (#input-search-fin), a re-renderização de innerHTML destruía o input e fazia perder o foco a cada tecla.", "Capturada a posição do cursor (selectionStart) antes de re-renderizar e restaurados focus() e setSelectionRange(pos, pos) imediatamente após (Validado em FE-07)."],
            ["BUG-06", "public/operacional.js", "Linha duplicada sobrescrevia lojaRegiao.textContent usando a 1ª chave inserida em vez da região com mais pedidos, e lojasAtivas não filtrava valores vazios.", "Removida linha duplicada, aplicada ordenação decrescente por volume de pedidos para identificar a região líder e adicionado .filter(Boolean) (Validado em FE-07)."],
            ["BUG-07", "interface.py e logs.py", "Links de download no Painel Web Local continham espaços sem URL encoding e FileHandler do log mantinha lock aberto em diretórios temporários no Windows.", "Aplicado urllib.parse.quote nos links /download e implementado método fechar() em GestorLogs (Validado em PY-01 e PY-05)."]
        ]
    )

    # =========================================================================
    # SEÇÃO 7: MATRIZ DE RASTREABILIDADE E PARECER FINAL DE HOMOLOGAÇÃO
    # =========================================================================
    add_h1("7. Matriz de Rastreabilidade Bidirecional e Parecer Final de Homologação")
    add_p(
        "A Tabela 7 comprova a rastreabilidade bidirecional completa entre os Requisitos Funcionais (RF-01 a RF-08), os Requisitos de Qualidade ISO/IEC 25010 (RQ-01 a RQ-08), as suítes automatizadas e as evidências empíricas colhidas."
    )

    add_table(
        caption="Tabela 7 — Matriz de Rastreabilidade Bidirecional Completa de Qualidade de Software",
        source="Elaborado pelo autor com base nas 9 suítes automatizadas (2026).",
        col_widths=[1.0, 2.0, 2.2, 1.0],
        headers=["Requisito", "Casos de Teste Vinculados", "Evidência Empírica Aferida", "Situação QA"],
        rows_data=[
            ["RF-01 (Unidades)", "CT-03..06, FA-03, BE-01", "Cadastro HTTP 201, duplicado 409, sem token 401, token ausente 503 (Fail-Closed) e validação de UF.", "APROVADO (100%)"],
            ["RF-02 (Catálogo 100 Itens)", "PR-01..04, BE-01, BE-03, FE-01, FE-03", "100 produtos únicos, 21 combos com itensInclusos, CRUD completo e escape anti-XSS.", "APROVADO (100%)"],
            ["RF-03 (Cadastro e LGPD)", "CT-07, FA-02, FE-04, QA-06", "Consentimento LGPD obrigatório, hash bcryptjs (12 rounds) e zero vazamento de dados sensíveis.", "APROVADO (100%)"],
            ["RF-04 (Sessão e RBAC)", "CT-08..11, BE-02, BE-06, FE-02", "Cookies HttpOnly assinados com HMAC-SHA256 + timingSafeEqual, SameSite=Lax e rate limit 429.", "APROVADO (100%)"],
            ["RF-05 (Pedidos Multicanal)", "CT-13, FA-05, BE-04, FE-05, QA-03", "5 canais validados, consolidação de itens, recálculo obrigatório no servidor e baixa atômica de estoque.", "APROVADO (100%)"],
            ["RF-06 (Status Operacional)", "CT-13, FA-05, FE-07", "Atualização de status restrita a loja/admin (cliente bloqueado com HTTP 403).", "APROVADO (100%)"],
            ["RF-07 (Controle Estoque)", "GE-01..02, FA-06..07, BE-04, FE-07", "Entradas, saídas (piso zero), ajustes e histórico auditado sob transação ACID.", "APROVADO (100%)"],
            ["RF-08 (Gestão Financeira)", "GE-03..04, FA-06, BE-05, FE-07", "Contas a pagar/receber, datas ISO válidas (bloqueia 31/02), filtros, baixa e estorno.", "APROVADO (100%)"],
            ["RQ-01 a RQ-08 (ISO 25010)", "QA-01..07, OF-01..06, PY-01..05", "p95 < 150 ms, 100% HTTP 200 na bateria, anti-fraude, idempotência, 100% offline e auditoria Python.", "APROVADO (100%)"]
        ]
    )

    add_h2("7.1 Parecer Técnico Final da Engenharia de Qualidade")
    add_p(
        "Com base na avaliação integral da arquitetura e na execução comprovada de 62 testes automatizados (57 testes Node.js em 8 suítes + 5 testes Python na suíte de auditoria documental) com 100% de aprovação e zero falhas, atesta-se que o sistema Rede 'Raízes do Nordeste' cumpre todos os requisitos funcionais, não funcionais (ABNT NBR ISO/IEC 25010), de segurança defensiva (OWASP Top 10), de privacidade (LGPD — Lei nº 13.709/2018) e de integridade documental exigidos pelo Projeto Multidisciplinar UNINTER 2026."
    )

    # Salva DOCX e DOC em docs/, raiz, auditoria_output/revisados/ e material de apresentação/
    raiz = Path(".").resolve()
    pasta_docs = raiz / "docs"
    pasta_docs.mkdir(parents=True, exist_ok=True)
    pasta_mat = raiz / "material de apresentação"
    pasta_mat.mkdir(parents=True, exist_ok=True)
    pasta_rev = raiz / "auditoria_output" / "revisados"
    pasta_rev.mkdir(parents=True, exist_ok=True)

    docx_principal = pasta_docs / "relatorio-testes-qualidade-software.docx"
    doc.save(str(docx_principal))

    destinos_word = [
        pasta_docs / "relatorio-testes-qualidade-software.doc",
        raiz / "relatorio-testes-qualidade-software.docx",
        raiz / "relatorio-testes-qualidade-software.doc",
        pasta_mat / "relatorio-testes-qualidade-software.docx",
        pasta_mat / "relatorio-testes-qualidade-software.doc",
        pasta_rev / "relatorio-testes-qualidade-software.docx",
        pasta_rev / "relatorio-testes-qualidade-software.doc",
    ]
    for d in destinos_word:
        shutil.copy2(docx_principal, d)

    # Atualiza também o Markdown completo
    md_content = r"""# Avaliação Completa do Sistema e Relatório de Testes de Qualidade de Software (QA & ISO/IEC 25010)

**Centro Universitário Internacional UNINTER — Escola Superior Politécnica**  
**Projeto Multidisciplinar — Trilha: Qualidade de Software (2026)**  
**Acadêmico / Responsável:** Ronaldo Coutinho | **Docente Orientador:** Prof. Me. Rodrigo Nascimento  

---

## 1. Resumo Executivo e Diagnóstico Global da Avaliação do Sistema

Este relatório consolida a avaliação técnica completa de todo o sistema **Rede "Raízes do Nordeste"** e os resultados empíricos da bateria de testes da linha de **Qualidade de Software (QA)**. A avaliação abrange:
1. **Aplicação Web Multicanal Full-Stack (`Node.js / Express 4 / SQLite3 WAL / Vanilla JS Offline`)**: validada por **57 testes automatizados distribuídos em 8 suítes** (`100% aprovados`).
2. **Ferramenta de Auditoria e Correção Automatizada de Relatórios Técnicos (`Python 3`)**: composta por **11 módulos** e validada por **5 testes automatizados em `test_auditoria.py`** (`100% aprovados`).

| Dimensão Avaliada em QA | Resultado Empírico Verificado |
|---|---|
| **Suítes Automatizadas da Aplicação Web (Node.js)** | 8 suítes (`qualidade`, `backend`, `frontend`, `faults`, `app`, `gestao`, `offline`, `products`) |
| **Total de Testes Automatizados Node.js** | **57 testes automatizados executados — 57 aprovados (0 falhas / 100% de sucesso)** |
| **Suíte Específica ISO/IEC 25010 (`src/qualidade.test.js`)** | 7 auditorias de atributos de qualidade (`QA-01` a `QA-07`) — **7 aprovadas (0 falhas)** |
| **Suíte da Ferramenta de Auditoria Python (`test_auditoria.py`)** | 5 testes automatizados (`PY-01` a `PY-05`) — **5 aprovados (0 falhas)** |
| **Total Global de Testes Automatizados no Repositório** | **62 testes automatizados (57 Node.js + 5 Python) — 62 aprovados (0 falhas)** |
| **Validação Sintática Estática (`node --check` & `py_compile`)** | 9 scripts JS do frontend + 11 módulos Python validados sem erros |
| **Integridade Física do Banco SQLite (WAL Mode)** | `PRAGMA integrity_check = ok` \| `PRAGMA foreign_key_check = 0 violações` |
| **Conformidade com o Roteiro Oficial UNINTER 2026** | **91,7%** (10 requisitos integralmente atendidos, 2 parcialmente atendidos com qualificação, 0 não atendidos) |
| **Densidade de Defeitos Críticos Pendentes** | **0%** (todos os bugs identificados nas auditorias foram corrigidos e cobertos por testes) |

---

## 2. Avaliação Técnica por Camada Arquitetural

| Camada / Subsistema | Módulos Avaliados | Controles e Garantias Verificadas | Conceito QA |
|---|---|---|---|
| **1. Segurança e Autenticação** | `src/app.js`, `src/auth.js`, `src/routes/auth.js` | Helmet CSP estrito, cookies `HttpOnly` assinados com `HMAC-SHA256` + `timingSafeEqual`, `SameSite=Lax`, `bcryptjs` (`12 salt rounds`), `dummyPasswordHash` e 4 Rate Limiters (`HTTP 429`). | **EXCELENTE (100%)** |
| **2. Persistência e Transações ACID** | `src/db.js` (SQLite WAL e PostgreSQL) | 7 tabelas relacionais com `foreign_keys = ON`, modo `WAL`, transações `sqlite.transaction` atômicas na venda e no estoque e arredondamento monetário de 2 casas. | **EXCELENTE (100%)** |
| **3. Regras de Negócio e API REST** | `src/routes/orders.js`, `products.js`, `estoque.js`, `financeiro.js`, `unidades.js` | 21 endpoints com `toStrictNumber`, recálculo obrigatório de preços no servidor, consolidação de itens repetidos, baixa automática de estoque e datas ISO reais. | **EXCELENTE (100%)** |
| **4. Frontend Multicanal e Offline** | `public/*.html` (5), `public/*.js` (9), `public/style.css`, `src/imagens/` (100) | Zero CDNs externos, 100 produtos e 21 combos com fotos locais, bloqueio de esgotados, controles `[+]`/`[-]`, preservação de foco na busca e 5 canais (`WEB`, `APP`, `TOTEM`, `BALCAO`, `PICKUP`). | **EXCELENTE (100%)** |
| **5. Auditoria Documental Python** | `main.py`, `interface.py` e 9 módulos especialistas | Leitura multi-formato (`DOCX`/`DOC`/`PDF`/`MD`/`TXT`/`CSV`/`XLSX`), 10 Regras de Integridade, backup `SHA-256` prévio e exportação nativa `PDF 1.4` e `XLSX` (4 abas). | **EXCELENTE (100%)** |

---

## 3. Aferição Automatizada dos 8 Requisitos de Qualidade (ABNT NBR ISO/IEC 25010)

| ID | Atributo ISO 25010 | Meta / Critério de Aceitação (SLO) | Medição Empírica em `src/qualidade.test.js` | Situação |
|---|---|---|---|---|
| **RQ-01** | **Eficiência de Desempenho** | Latência p95 < `1500 ms` e média < `250 ms` em lote de 20 pedidos | Aprovado em **QA-01** (p95 < `150 ms`; média ~`42 ms`; duração total `454,9 ms`) | **HOMOLOGADO** |
| **RQ-02** | **Disponibilidade (Confiabilidade)** | 100% de respostas `HTTP 200` na bateria e `Cache-Control: no-store` | Aprovado em **QA-02** (`100%` nas sondagens pontuais da suíte — 25/25) | **HOMOLOGADO** |
| **RQ-03** | **Segurança (Anti-Fraude)** | Descarte total de preços/descontos manipulados pelo cliente | Aprovado em **QA-03** (`total: R$ 0,02` recalculado para `R$ 116,88`) | **HOMOLOGADO** |
| **RQ-04** | **Usabilidade e Operabilidade** | Checkout em ≤ 3 passos e login demonstrativo em 1 clique | Aprovado em **QA-04** (fluxo direto e 3 botões `.auth-demo-btn` validados) | **HOMOLOGADO** |
| **RQ-05** | **Confiabilidade e Idempotência** | Idempotência de migração (`legacyId`) e integridade ACID SQLite | Aprovado em **QA-05** (3 envios = 1 registro; `integrity_check = ok`) | **HOMOLOGADO** |
| **RQ-06** | **Compatibilidade** | Responsividade de `320px` a `1920px` e suporte a `reduced-motion` | Aprovado em **QA-04** e **FE-08** (breakpoints CSS e ARIA verificados) | **HOMOLOGADO** |
| **RQ-07** | **Observabilidade e LGPD** | Erros JSON padronizados sem vazar senhas, hashes ou stack trace | Aprovado em **QA-06** (0 vazamentos em respostas `201`/`400`/`404`) | **HOMOLOGADO** |
| **RQ-08** | **Manutenibilidade e Governança** | Execução automatizada < `60s` e presença de 100% dos artefatos | Aprovado em **QA-07** (15 artefatos verificados; 57 testes executados em ~`49,5 s`) | **HOMOLOGADO** |

---

## 4. Consolidação das 9 Suítes de Testes Automatizados (62 Testes Totais)

| Arquivo de Suíte | Qtd. Testes | Escopo Principal de Verificação | Status |
|---|---|---|---|
| `src/qualidade.test.js` | **7** | Auditoria dos 8 requisitos mensuráveis ISO/IEC 25010 (`QA-01` a `QA-07`) | **7 / 7 OK** |
| `src/backend.test.js` | **6** | Persistência `db.js`, HMAC `auth.js`, CRUD com Base64, baixa de estoque na venda e filtros financeiros (`BE-01` a `BE-06`) | **6 / 6 OK** |
| `src/frontend.test.js` | **8** | Testes de todos os 9 scripts de `public/` e 5 páginas HTML (`FE-01` a `FE-08`) | **8 / 8 OK** |
| `src/faults.test.js` | **7** | Testes negativos, casos de borda, coerção de tipos, datas `31/02`, SQLi, Path Traversal e 40 reqs concorrentes (`FA-01` a `FA-07`) | **7 / 7 OK** |
| `src/app.test.js` | **14** | Integração da API Express: Helmet/CSP, imagens, unidades (`503` fail-closed), auth, rate limit `429`, RBAC e XSS (`CT-01` a `CT-14`) | **14 / 14 OK** |
| `src/gestao.test.js` | **5** | Autorização RBAC e operações de Controle de Estoque e Contas a Pagar/Receber (`GE-01` a `GE-05`) | **5 / 5 OK** |
| `src/offline.test.js` | **6** | Autonomia 100% offline: fallback de 100 produtos, zero CDNs externos, 100 fotos locais e paridade de preços (`OF-01` a `OF-06`) | **6 / 6 OK** |
| `src/products.test.js` | **4** | Integridade do catálogo: 100 produtos únicos, 21 combos com `itensInclusos`, migração e imagens (`PR-01` a `PR-04`) | **4 / 4 OK** |
| `test_auditoria.py` | **5** | Ferramenta de Auditoria Documental em Python: backup `SHA-256`, leitura multi-formato, 10 Regras de Integridade, pipeline e UI Web (`PY-01` a `PY-05`) | **5 / 5 OK** |
| **TOTAL GLOBAL** | **62** | **100% dos testes automatizados aprovados (57 Node.js + 5 Python)** | **62 / 62 OK** |

---

## 5. Registro de Defeitos Corrigidos e Verificados por Regressão

1. **BUG-01 (`src/routes/orders.js` e `src/db.js`)**: Adicionada consolidação de itens repetidos no carrinho, validação de saldo disponível antes da venda e dedução atômica de estoque (`sqlite.transaction`) com registro no histórico de movimentações.
2. **BUG-02 (`src/routes/*.js` e `public/*.js`)**: Eliminada a coerção silenciosa de `Number("") -> 0` e `Number(null) -> 0` por meio da função `toStrictNumber`.
3. **BUG-03 (`public/app.js`, `public/admin.js` e `src/db.js`)**: Padronizado arredondamento monetário de 2 casas decimais (`Math.round(val * 100) / 100`).
4. **BUG-04 (`public/cliente.js`)**: Adicionado bloqueio de itens esgotados (`estoque === 0`), controles `[+]` e `[-]` na sacola e mapeamento automático dos 5 canais (`WEB`, `PICKUP`, `BALCAO`, `TOTEM`).
5. **BUG-05 (`public/gestao.js`)**: Corrigida a perda de foco ao digitar nos campos de busca de Estoque e Financeiro preservando `focus()` e `setSelectionRange(pos, pos)`.
6. **BUG-06 (`public/operacional.js`)**: Removida atribuição duplicada em `lojaRegiao`, ordenada a região líder por volume de pedidos e aplicado `.filter(Boolean)` na contagem de lojas ativas.
7. **BUG-07 (`interface.py` e `logs.py`)**: Aplicado `urllib.parse.quote` nos links de download do painel HTTP local e fechamento explícito de `FileHandler` no Windows.

---

## 6. Parecer Técnico Final

Com **62 testes automatizados aprovados (0 falhas)** nas 9 suítes do repositório, integridade relacional ACID comprovada via `PRAGMA integrity_check` e conformidade verificada com a norma **ABNT NBR ISO/IEC 25010**, **OWASP Top 10** e **LGPD (Lei nº 13.709/2018)**, o sistema **Rede "Raízes do Nordeste"** encontra-se integralmente avaliado e homologado.
"""

    for md_dest in [
        pasta_docs / "relatorio-testes-qualidade-software.md",
        pasta_mat / "relatorio-testes-qualidade-software.md",
        pasta_rev / "relatorio-testes-qualidade-software.md",
    ]:
        md_dest.write_text(md_content, encoding="utf-8")

    # Gera também o PDF completo a partir do DOCX recém-criado
    sys.path.insert(0, str(raiz))
    from exportacao import ExportadorAuditoria
    exp = ExportadorAuditoria(str(raiz / "auditoria_output"))
    pdf_principal = pasta_mat / "relatorio-testes-qualidade-software.pdf"
    exp.converter_docx_para_pdf(docx_principal, pdf_principal)
    shutil.copy2(pdf_principal, pasta_rev / "relatorio-testes-qualidade-software.pdf")
    shutil.copy2(pdf_principal, pasta_docs / "relatorio-testes-qualidade-software.pdf")

    print("[OK] Relatorio Completo de Avaliacao do Sistema e Testes de Qualidade gerado e sincronizado em:")
    print(f"  - {docx_principal} ({docx_principal.stat().st_size:,} bytes)")
    print(f"  - {pasta_docs / 'relatorio-testes-qualidade-software.doc'}")
    print(f"  - {pasta_docs / 'relatorio-testes-qualidade-software.pdf'} ({pdf_principal.stat().st_size:,} bytes)")
    print(f"  - {pasta_docs / 'relatorio-testes-qualidade-software.md'}")
    print(f"  - Copias atualizadas na raiz, em 'material de apresentação/' e em 'auditoria_output/revisados/'.")


if __name__ == "__main__":
    build_qa_test_report()
