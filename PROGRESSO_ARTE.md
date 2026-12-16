# Progresso da Arte — ATeG Tycoon

> Atualizado em: **16/12/2026**
> Motivo da pausa: limite de geração de imagens atingido no Gemini Web ao tentar gerar `produtor_03.png`.

---

## Onde paramos (retomar daqui)

Estávamos gerando os **8 produtores** (`assets/02_personagens/produtores/`) usando `supervisor_marta.png`, `tecnico_junior.png` e `teste_valdir.png` como referências de estilo, escala e enquadramento.

- **Gerados e revisados (checklist 6.3 OK, aguardando aprovação do usuário):**
  - `assets/02_personagens/produtores/produtor_01.png` (`1024x1024`)
  - `assets/02_personagens/produtores/produtor_02.png` (`1024x1024`)
- **Próximo passo imediato ao retomar (6 imagens restantes do lote atual):**
  - [ ] `assets/02_personagens/produtores/produtor_03.png`
  - [ ] `assets/02_personagens/produtores/produtor_04.png` *(cuidado 6.2: sem cavalo, só a vaqueira de chapéu e colete de couro)*
  - [ ] `assets/02_personagens/produtores/produtor_05.png`
  - [ ] `assets/02_personagens/produtores/produtor_06.png`
  - [ ] `assets/02_personagens/produtores/produtor_07.png` *(cuidado 6.2: exatamente duas pessoas lado a lado, braços ao longo do próprio corpo)*
  - [ ] `assets/02_personagens/produtores/produtor_08.png` *(cuidado 6.2: porteira opaca, só o chapéu e os olhos acima da tábua superior)*

*(Os prompts completos de `produtor_03` a `produtor_08` já estão salvos em `C:\Users\carlos.reis\.gemini\antigravity-cli\brain\0b28562a-7197-4ee2-9c03-6e00be7ecd53\scratch\`.)*

---

## Status do `PRIORIDADE_GEMINI.md` (9/19 prontas e aprovadas)

- **Lote 1 (personagens):**
  - [x] `02_personagens/tecnicos/tecnico_junior.png` — aprovado
  - [ ] `02_personagens/coordenadores/coordenador_01.png`
  - [ ] `02_personagens/coordenadores/coordenador_02.png`
- **Lote 2 (capa e história):**
  - [ ] `10_entrada/tela_inicial.png`
  - [ ] `10_entrada/historia_1.png`
  - [ ] `10_entrada/historia_2.png` *(ref: `supervisor_marta.png`)*
  - [ ] `10_entrada/historia_3.png` *(refs: `teste_valdir.png` e `tecnico_junior.png`)*
  - [ ] `10_entrada/historia_4.png`
- **Lote 3 (fotos dos relatórios) — 4/4 aprovadas:**
  - [x] `04_fotos_relatorio/foto_produtor_ok.png`
  - [x] `04_fotos_relatorio/foto_recomendacao_ok.png` *(ajustada na rodada 2 com mesmo produtor e roupa do técnico)*
  - [x] `04_fotos_relatorio/foto_cachorro.png`
  - [x] `04_fotos_relatorio/foto_selfie.png`
- **Lote 4 (cartas de decisão):**
  - [ ] `05_cartas/carta_relatorio.png`
  - [ ] `05_cartas/carta_contratacao.png`
  - [ ] `05_cartas/carta_clima.png`
- **Lote 5 (ícones dos recursos) — 4/4 aprovados:**
  - [x] `06_icones/icone_verba.png`
  - [x] `06_icones/icone_produtores.png`
  - [x] `06_icones/icone_qualidade.png`
  - [x] `06_icones/icone_moral.png`

---

## Resumo geral por seção (`INSTRUCOES_GEMINI.md`)

Total no disco: **3/3 de teste** + **20/115 imagens finais** (sendo 18 aprovadas por Carlos + `produtor_01` e `produtor_02` aguardando conferência).

| Seção | Pasta | Prontas | Total | Observação |
|---|---|---:|---:|---|
| Etapa 0 (Teste) | `assets/00_teste/` | 3 | 3 | Todas aprovadas (`teste_sede`, `teste_valdir`, `teste_carta`) |
| Seção 1: Sedes | `assets/01_sedes/` | 5 | 5 | Todas aprovadas (`sede_3` editada na rodada 1) |
| Seção 2: Coordenadores | `assets/02_personagens/coordenadores/` | 0 | 6 | Faltam `coordenador_01` a `06` |
| Seção 2: Supervisores | `assets/02_personagens/supervisores/` | 4 | 4 | Todos aprovados (`marta`, `02`, `03`, `04`) |
| Seção 2: Técnicos | `assets/02_personagens/tecnicos/` | 1 | 12 | `tecnico_junior` aprovado; `tecnico_valdir` ainda só em `00_teste/teste_valdir.png` (falta copiar para `tecnicos/` quando fizer o lote) |
| Seção 2: Produtores | `assets/02_personagens/produtores/` | 2 | 8 | `produtor_01` e `produtor_02` gerados/revisados; faltam `03` a `08` |
| Seção 3: Veículos | `assets/03_veiculos/` | 0 | 4 | Faltam todos |
| Seção 4: Fotos relatório | `assets/04_fotos_relatorio/` | 4 | 10 | 4 aprovadas (`produtor_ok`, `recomendacao_ok`, `cachorro`, `selfie`); faltam 6 |
| Seção 5: Cartas | `assets/05_cartas/` | 0 | 12 | Faltam todas |
| Seção 6: Ícones | `assets/06_icones/` | 4 | 20 | 4 aprovados (`verba`, `produtores`, `qualidade`, `moral`); faltam 16 |
| Seção 7: Mapa | `assets/07_mapa/` | 0 | 5 | Faltam todos |
| Seção 8: Troféus | `assets/08_trofeus/` | 0 | 8 | Faltam todos |
| Seção 9: Decoração | `assets/09_decoracao/` | 0 | 10 | Faltam todos |
| Seção 10: Entrada/História/Lobby | `assets/10_entrada/` | 0 | 11 | Faltam todos |
