# Progresso da Arte — ATeG Tycoon

> Atualizado em: **17/12/2026**
> Status: **115/115 imagens finais geradas** (+ 3/3 de teste = **117 PNGs em `assets/`**, já que `00_teste/teste_valdir.png` é usado pelo jogo como `tecnico_valdir`).

---

## Rodada 4 de ajustes executada em 17/12/2026 (`AJUSTES_RODADA_4_GEMINI.md` — 4 fotos de relatório sem rosto identificável)

Gerador do Antigravity estava em cota esgotada (`HTTP 429`); todas as 4 foram executadas via Chrome CDP (Gemini Web), revisadas pelo checklist de cada item e prontas para conferência do Claude:

- [x] `assets/04_fotos_relatorio/foto_produtor_ok.png` (`800x600`) — dois personagens bem menores (~35% da altura), rostos genéricos sem bigode com sombra do chapéu sobre os olhos; técnico segurando prancheta pelo verso de madeira + prendedor
- [x] `assets/04_fotos_relatorio/foto_recomendacao_ok.png` (`800x600`) — dois personagens de costas em três quartos olhando para o cocho; técnico apontando com a mão direita (5 dedos) e segurando a prancheta pelo verso de madeira na mão esquerda ao lado do corpo
- [x] `assets/04_fotos_relatorio/foto_selfie.png` (`800x600`) — técnico genérico sozinho no carro com óculos escuros grandes, chapéu aba baixa, sem bigode, braço estendido para a lente (sem celular) e outra mão no volante (5 dedos)
- [x] `assets/04_fotos_relatorio/foto_montagem.png` (`800x600`) — técnico de costas (sem rosto visível) recortado com contorno branco serrilhado, luz fria/chapada e pés flutuando sem sombra; anatomia e vaca corretas

---

## Rodada 3 de ajustes executada em 17/12/2026 (`AJUSTES_RODADA_3_GEMINI.md` — 5 imagens)

Todas executadas via Chrome CDP (Gemini Web), revisadas pelo checklist de cada ajuste e prontas para conferência do Claude:

- [x] `assets/04_fotos_relatorio/foto_produtor_ok.png` (`800x600`) — prancheta virada para o técnico (verso de madeira + prendedor visíveis, igual a `foto_recomendacao_ok.png` e `foto_horta_ok.png`)
- [x] `assets/10_entrada/historia_1.png` (`1920x1080`) — primeira pessoa, sem nenhum personagem/sombra; maleta marrom apoiada no chão diante da porta torta
- [x] `assets/10_entrada/historia_2.png` (`1920x1080`) — primeira pessoa, sem o coordenador em primeiro plano; apenas Marta estendendo a chave com chaveiro verde em direção à câmera
- [x] `assets/05_cartas/carta_clima.png` (`1024x768`) — caminhonete afundada na lama grossa até a borda inferior das portas, carroceria reta e alinhada
- [x] `assets/02_personagens/produtores/produtor_08.png` (`1024x1024`) — porteira de fazenda opaca (4 tábuas com frestas escuras sem magenta vazando, trava diagonal, mourões com corte reto, dobradiças, corrente com cadeado e trechos curtos de cerca)

---

## Última rodada executada em 17/12/2026 (Lotes 12, 13 e 14 — 12 imagens)

Todas revisadas pelo checklist 6.3 do `INSTRUCOES_GEMINI.md` e prontas para conferência final do Claude:

- **Lote 12 — Fachadas (`assets/10_entrada/`, 768x768, recorte magenta `#FF00FF`):**
  - [x] `fachada_3.png` *(gerada via Nano Banana)*
  - [x] `fachada_4.png` *(gerada via Nano Banana)*
  - [x] `fachada_5.png` *(gerada via Nano Banana — heliponto com círculo amarelo sem letra H e estátua dourada de vaca na entrada)*
- **Lote 13 — Cartas (`assets/05_cartas/`, 1024x768, cena):**
  - [x] `carta_relatorio.png` *(gerada via Nano Banana)*
  - [x] `carta_contratacao.png` *(gerada via Nano Banana)*
  - [x] `carta_edital.png` *(gerada via Nano Banana — 3 braços separados de 3 bordas diferentes, 5 dedos por mão)*
  - [x] `carta_benchmarking.png` *(gerada via Nano Banana — telão opaco com 5 barras verdes sem eixos/texto, 4 produtores + 1 apresentador)*
- **Lote 14 — Ícones e foto (`assets/06_icones/` 512x512 e `assets/04_fotos_relatorio/` 800x600):**
  - [x] `icone_rebirth.png` *(gerada via Nano Banana)*
  - [x] `icone_cadeia_leite.png` *(gerada via Nano Banana)*
  - [x] `icone_cadeia_horta.png` *(gerada via Nano Banana)*
  - [x] `icone_cadeia_corte.png` *(gerada via Chrome CDP / Gemini Web após limite de cota)*
  - [x] `foto_horta_ok.png` *(gerada via Chrome CDP / Gemini Web após limite de cota — mesmo técnico de `foto_produtor_ok.png` e `foto_recomendacao_ok.png`)*

---

## Resumo geral por seção (`INSTRUCOES_GEMINI.md`)

Total no disco: **3/3 de teste** + **115/115 imagens finais** (`117` arquivos PNG, pois `teste_valdir.png` cobre `tecnico_valdir`).

| Seção | Pasta | Prontas | Total | Observação |
|---|---|---:|---:|---|
| Etapa 0 (Teste) | `assets/00_teste/` | 3 | 3 | Todas aprovadas (`teste_sede`, `teste_valdir`, `teste_carta`) |
| Seção 1: Sedes | `assets/01_sedes/` | 5 | 5 | Todas aprovadas |
| Seção 2: Coordenadores | `assets/02_personagens/coordenadores/` | 6 | 6 | Todos aprovados |
| Seção 2: Supervisores | `assets/02_personagens/supervisores/` | 4 | 4 | Todos aprovados |
| Seção 2: Técnicos | `assets/02_personagens/tecnicos/` | 12 | 12 | 11 arquivos + `00_teste/teste_valdir.png` (todos aprovados) |
| Seção 2: Produtores | `assets/02_personagens/produtores/` | 8 | 8 | Todos aprovados |
| Seção 3: Veículos | `assets/03_veiculos/` | 4 | 4 | Todos aprovados |
| Seção 4: Fotos relatório | `assets/04_fotos_relatorio/` | 10 | 10 | 9 aprovadas + `foto_horta_ok.png` gerada em 17/12/2026 |
| Seção 5: Cartas | `assets/05_cartas/` | 12 | 12 | 8 aprovadas + 4 do Lote 13 geradas em 17/12/2026 |
| Seção 6: Ícones | `assets/06_icones/` | 20 | 20 | 16 aprovados + 4 do Lote 14 gerados em 17/12/2026 |
| Seção 7: Mapa | `assets/07_mapa/` | 5 | 5 | Todos aprovados |
| Seção 8: Troféus | `assets/08_trofeus/` | 8 | 8 | Todos aprovados |
| Seção 9: Decoração | `assets/09_decoracao/` | 10 | 10 | Todos aprovados |
| Seção 10: Entrada/História/Lobby | `assets/10_entrada/` | 11 | 11 | 8 aprovadas + 3 fachadas do Lote 12 geradas em 17/12/2026 |
