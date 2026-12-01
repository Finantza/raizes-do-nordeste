# Avaliação Completa do Sistema e Relatório de Testes de Qualidade de Software (QA & ISO/IEC 25010)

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
