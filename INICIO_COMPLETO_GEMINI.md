# Início do jogo 100% pronto: o que gerar e em que ordem

Gemini, **este é o único arquivo de fila**. Ignore qualquer outra lista de ordem. **Todos os Lotes 0 a 14 (115/115 imagens) estão gerados** em 17/12/2026 (Lotes 0 a 11 já conferidos e aprovados pelo Claude; Lotes 12 a 14 gerados e revisados pelo checklist 6.3, aguardando conferência final do Claude).

**A Etapa 0 (teste de estilo) do `INSTRUCOES_GEMINI.md` já foi feita e aprovada.** Não refaça, não pare nela e ignore o checklist final de lá. As imagens de `00_teste\` são referência de estilo.

**Não gere `tecnico_valdir.png`.** O Valdir do jogo é o `00_teste\teste_valdir.png`, e o jogo já procura lá.

Descrição, tipo e tamanho de cada arquivo estão no `INSTRUCOES_GEMINI.md`, na seção indicada em cada lote. **Todas as regras de lá continuam valendo**, em especial 3.1, 6.1, 6.2 e 6.3.

Raiz: `C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg\assets\`

**Antes de cada lote, olhe a pasta e pule o que já existir.** Nunca sobrescreva uma imagem que já está lá.

## Parte A: o que o jogador vê jogando

### Lote 0: capa e história (5) · Seção 10 → `10_entrada\`
- [x] `tela_inicial.png`
- [x] `historia_1.png` (referência de materiais e cores: `01_sedes\sede_1.png`)
- [x] `historia_2.png` (referência obrigatória: `supervisor_marta.png`)
- [x] `historia_3.png` (referências obrigatórias: `00_teste\teste_valdir.png` e `tecnico_junior.png`)
- [x] `historia_4.png`

### Lote 1: avatares (6) · Seção 2 → `02_personagens\coordenadores\`
- [x] `coordenador_01.png` a `coordenador_06.png`

Referência: `supervisor_marta.png` e `tecnico_junior.png`.

### Lote 2: produtores (8) · Seção 2 → `02_personagens\produtores\`
- [x] `produtor_01.png` (pronto e aprovado)
- [x] `produtor_02.png` (pronto e aprovado)
- [x] `produtor_03.png` a `produtor_08.png`

Aparecem em todo relatório. Ver os cuidados de 04, 07 e 08 na tabela 6.2.

### Lote 3: fotos de fraude (5) · Seção 4 → `04_fotos_relatorio\`
- [x] `foto_dedo.png`
- [x] `foto_noite.png`
- [x] `foto_borrada.png`
- [x] `foto_de_uma_foto.png`
- [x] `foto_montagem.png`

**Referência obrigatória:** `foto_produtor_ok.png` e `foto_recomendacao_ok.png`. Onde aparecer técnico, é o mesmo técnico delas, com a mesma roupa. O único problema de cada foto deve ser o descrito. Qualquer outra inconsistência confunde o jogador, que está procurando fraude.

### Lote 4: ícones (12) · Seção 6 → `06_icones\`
- [x] `icone_logo.png`
- [x] `icone_alerta.png`
- [x] `icone_aprovar.png`
- [x] `icone_devolver.png`
- [x] `icone_investigar.png`
- [x] `icone_glosar.png`
- [x] `icone_tecnico.png`
- [x] `icone_supervisor.png`
- [x] `icone_caderno.png`
- [x] `icone_visitar.png`
- [x] `icone_ranking.png`
- [x] `icone_denunciar.png`

Referência de estilo: os 4 ícones que já estão na pasta.

### Lote 5: situações (8) · Seção 5 → `05_cartas\`
- [x] `carta_clima.png`
- [x] `carta_capacitacao.png`
- [x] `carta_conflito.png`
- [x] `carta_produtor_desistiu.png`
- [x] `carta_verba.png`
- [x] `carta_auditoria.png`
- [x] `carta_demissao.png`
- [x] `carta_proposta_rival.png`

### Lote 6: técnicos que podem ser contratados (10) · Seção 2 → `02_personagens\tecnicos\`
- [x] `tecnico_cleide.png`
- [x] `tecnico_antonio.png`
- [x] `tecnico_bia.png`
- [x] `tecnico_tiao.png`
- [x] `tecnico_keila.png`
- [x] `tecnico_joca.png`
- [x] `tecnico_luana.png`
- [x] `tecnico_edson.png`
- [x] `tecnico_ze_do_leite.png`
- [x] `tecnico_dona_neusa.png`

## Parte B: o que o jogador vê clicando no menu

### Lote 7: cidade (3) · Seção 10 → `10_entrada\`
- [x] `lobby_cidade.png`
- [x] `fachada_1.png`
- [x] `fachada_2.png`

### Lote 8: mapa (5) · Seção 7 → `07_mapa\`
- [x] `mapa_regiao.png`
- [x] `marcador_leite.png`
- [x] `marcador_corte.png`
- [x] `marcador_horta.png`
- [x] `marcador_sede.png`

### Lote 9: frota (4) · Seção 3 → `03_veiculos\`
- [x] `veiculo_1.png` a `veiculo_4.png`

### Lote 10: troféus (8) · Seção 8 → `08_trofeus\`
- [x] Os 8 da Seção 8

### Lote 11: decoração (10) · Seção 9 → `09_decoracao\`
- [x] Os 10 da Seção 9

## Como trabalhar

- Um lote por vez, na ordem.
- Revise cada imagem pelo checklist 6.3 antes de entregar.
- Ao fim de cada lote, diga o que gerou, o que pulou e o que precisou simplificar, e **espere o usuário mandar seguir**.

## Parte C: meio e fim do jogo (12 imagens que faltam)

### Lote 12: fachadas (3) · Seção 10 → `10_entrada\`
- [x] `fachada_3.png`
- [x] `fachada_4.png`
- [x] `fachada_5.png`

**Referência obrigatória:** `fachada_1.png` e `fachada_2.png` (mesmo ângulo isométrico, mesmo estilo). Tipo recorte, 768x768, fundo magenta. Use o bloco "Fachada e marcador de mapa" da seção 6.1.

### Lote 13: cartas (4) · Seção 5 → `05_cartas\`
- [x] `carta_relatorio.png`
- [x] `carta_contratacao.png`
- [x] `carta_edital.png` (cuidado da tabela 6.2: exatamente três braços, cada um vindo de uma borda diferente, nenhum se toca)
- [x] `carta_benchmarking.png` (cuidado da tabela 6.2: telão opaco com 5 barras verdes simples, sem eixos nem rótulos; usar o bloco de tela)

**Referência de estilo:** as 8 cartas já prontas na mesma pasta. Tipo cena, 1024x768.

### Lote 14: ícones e foto (5)
- [x] `06_icones\icone_rebirth.png` (broto saindo de uma moeda dourada)
- [x] `06_icones\icone_cadeia_leite.png` (latão de leite)
- [x] `06_icones\icone_cadeia_corte.png` (cabeça de boi simpática)
- [x] `06_icones\icone_cadeia_horta.png` (cesta de verduras)
- [x] `04_fotos_relatorio\foto_horta_ok.png` (técnico mostrando irrigação nova a uma produtora na horta)

**Ícones:** recorte 512x512, referência de estilo os ícones já prontos da pasta.
**foto_horta_ok:** cena 800x600. Referência obrigatória: `foto_produtor_ok.png` e `foto_recomendacao_ok.png`. O técnico é o mesmo delas, com a mesma roupa. Foto "certa": sem nenhum defeito.
