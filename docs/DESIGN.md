# ATeG Tycoon: design

Este documento junta o que foi decidido na conversa de design (16/12/2026), como o jogo funciona hoje (conforme `jogo/regras.py` e `jogo/servidor.py`) e as regras reais da ATeG em que o jogo se baseia.

---

## 1. Decisões já tomadas (não reabrir)

- **Formato:** jogo de navegador no PC, em rede local, um servidor Python e uma página HTML.
- **Gênero:** tycoon de decisões, sessões curtas. Ritmo inspirado na Colheita Feliz, progressão de tycoon.
- **Papel:** todo jogador é **coordenador**. Quem joga pode não conhecer o trabalho, então **uma regra só é cobrada depois de ensinada** (a supervisora Marta ensina, o jogador anota no caderno, depois vem um relatório de treino).
- **Proporções reais:** 1 técnico atende até **30 produtores** (uma turma). 1 supervisor gere até **15 técnicos**. As ~4h de visita são informação do relatório, **não tempo de espera** no jogo.
- **Duração:** infinito, com o progresso guardado, e **rebirth opcional** (a "promoção").
- **Arte:** 2D isométrica, cartunesca, com humor, ambientada no interior de Mato Grosso do Sul. Tela principal é o escritório. Sem texto dentro das imagens e sem logomarcas reais. Os logos de marca nas caminhonetes da `sede_4.png` podem ficar (decisão do Carlos).
- **Pipeline de arte:** Gemini gera, Claude revisa em lotes, ajustes registrados com erro + solução.

---

## 2. Loop principal

Cada **mês** o jogador recebe uma fila de cartas na mesa e responde uma por uma. Quando a mesa está vazia, **fecha o mês** e vê o balanço.

Três recursos, sempre na tela:

| Recurso | Faixa | O que mexe |
|---|---|---|
| **Verba** | livre (pode ficar negativa) | receita das turmas, salários, decisões, compras |
| **Qualidade** | 0 a 100 | acertar relatórios, cursos, auditorias. Libera supervisor (≥70) e repasse do benchmarking |
| **Moral** | 0 a 100 | decisões com a equipe. Abaixo de 30, técnico pede demissão |

### Cartas do mês
- **Aula da Marta** (quando há conceito novo liberado) + **relatório de treino** sobre ele, que sempre tem erro e não pune.
- **Relatórios de visita**: 50% chance de ter algum erro, sempre de uma regra que o jogador já aprendeu. Opções:
  - **Aprovar**: recebe o pagamento agora. Se estava errado, uma **auditoria** chega 2 meses depois (multa de 3x o pagamento e -12 de qualidade).
  - **Devolver**: sem pagamento. Certo se estava errado (+4 qualidade); se estava certo, o técnico refez à toa (-9 moral).
  - **Mandar investigar**: paga um custo e descobre a verdade.
- **Dilemas** (14 cartas hoje: carro quebrado, curso, conflito de carro, edital, proposta rival etc.), separados por fase (`early`, `mid`, `late`). Algumas opções têm risco que "explode" meses depois.
- Quantidade: 4 cartas nos meses 1 a 3, 6 no resto do início, 9 a partir do meio do jogo.

### Fechamento do mês
- Receita = turmas × 3.600 × bônus (rebirth +25% por nível, veículo até +18%). Menos salários (técnico 2.500, supervisor 4.000).
- Cada turma anda 1 mês. No **mês 12** de uma turma acontece o **benchmarking**: repasse que depende da qualidade (positivo acima de 55%).
- No mês 24 a turma **se forma**: produtores formados contam pro ranking, prêmio em verba, troféu.
- Auditorias e riscos agendados caem aqui.
- **Sempre tem volta:** dívida muito alta é zerada pela Central, qualidade abaixo de 25 recebe +15, moral abaixo de 15 recebe +20.

### Fases e crescimento
| Fase | Condição | Sede |
|---|---|---|
| early | sem supervisor (coordenador gere até 5 técnicos sozinho) | nível 1 |
| mid | com supervisor, menos de 25 técnicos | níveis 2 e 3 |
| late | 25 técnicos ou mais | níveis 4 e 5 |

Contratar técnico custa 4.000 e traz uma turma nova de 30 produtores. Supervisor custa 15.000 × (nº do supervisor), exige qualidade ≥70 e moral ≥40.

### Rebirth (promoção)
| Nível | Começa com | Teto de técnicos |
|---|---|---|
| Coordenador | 2 | 40 |
| Coordenador Sênior | 4 | 100 |
| Coordenador Master | 7 | 270 |
| Lenda da ATeG | 12 | 670 |

A promoção libera ao bater o teto. O jogador escolhe um técnico pra levar e recomeça numa regional maior.

### Técnicos
Nomeados: Valdir, Júnior, Cleide, Seu Antônio, Bia, Tião, Keila, Joca, Luana, Edson. **Lendários** (existe só um no servidor inteiro, quem comprar primeiro leva): Zé do Leite (40.000) e Dona Neusa (60.000). Lendários aumentam a qualidade todo mês.

### Compras
- **Frota:** hatch com escada → moto de trilha (+5%) → caminhonete usada (+10%) → caminhonete nova (+18%).
- **Decoração do escritório:** 10 itens, de cafeteira (1.500) a fliperama (50.000). Inclui uma galinha por 7.777.

### Social (entre jogadores)
- **Cidade/ranking:** todos os jogadores com título, produtores, técnicos, qualidade e sede. O líder do mês é quem mais formou produtores nos últimos 30 dias.
- **Visitar** o escritório de outro jogador (decoração, troféus, técnicos).
- **Post-it** na mesa do outro (até 140 caracteres).
- **Ajudar** (1x por dia por jogador): custa 1.000, dá +6 qualidade e +8 moral pro outro.
- **Denunciar** (1x por dia por jogador): se o outro aprovou relatório irregular que ainda não foi auditado, ele toma a auditoria na hora com multa maior e você ganha recompensa. Se não tinha nada, você paga multa.
- **Roubar técnico** (1x por dia): custa 8.000, o outro recebe uma carta pra cobrir a proposta ou deixar o técnico ir.

### Troféus
Primeira turma, Olho de lince (25 relatórios certos seguidos), Regional modelo (95% de qualidade depois do mês 12), Melhor do mês, Caçador de fraude, Aprovou o cachorro, Promoção, Lenda da ATeG.

---

## 3. Regras reais que o jogo ensina

Os conceitos abaixo vêm do *Documento Norteador da ATeG de Excelência* (SENAR, versão 2026) e são ensinados pela Marta nesta ordem, no mês indicado:

| Mês | Conceito | Regra real | Erro que aparece no relatório |
|---|---|---|---|
| 1 | As duas fotos | Toda visita presencial tem 2 fotos: técnico com o produtor + a recomendação dada | sem foto, foto repetida, foto ruim (cachorro, dedo na lente, escuro, borrada, foto de monitor, montagem, selfie) |
| 2 | Check-in e check-out | Visita registrada na chegada e na saída. Na modalidade mensal dura ~4h. Ninguém está em duas propriedades ao mesmo tempo | visita de 8 a 35 minutos, horários sobrepostos |
| 3 | Visita remota | Por telefone/vídeo, válida com chuva forte, estrada interditada ou calamidade. Não tem foto no local | remota com desculpa ("estava muito calor") |
| 4 | Orientações | No mínimo 2 técnicas (produção) e 1 gerencial (custo, registro, venda) por visita | 3 técnicas e 0 gerencial, só 1 técnica |
| 6 | Sincronização | Registro sincronizado em até 7 dias após a visita | sincronizou 9 a 31 dias depois |
| 8 | Receitas e despesas | A partir da 2ª visita, no mínimo 4 lançamentos no mês. Na 1ª não é exigido | 0 a 3 lançamentos |
| 10 | Visita de coleta | Só recupera dado que faltou. Não é remunerada e não entra no relatório mensal | coleta pedindo pagamento |

Outras bases reais usadas no design:
- **Estrutura:** Coordenador → Supervisor (até 15 técnicos) → Técnico de campo (até 30 produtores). Grupos ideais de 25 a 30 produtores.
- **Duração da ATeG:** 24 meses em 2 ciclos de 12. Por isso a turma se forma no mês 24.
- **Benchmarking oficial** aos 12 meses ("Como estamos começando?") e aos 24 ("O que mudou com a ATeG?").
- **Tipos de visita:** padrão, retorno, remota (remuneradas, entram no relatório) e coleta de dados (não remunerada, não entra).
- **Rotinas do supervisor:** visita mensal com o técnico e sem o técnico, análise semanal de inconsistências. Inspiração pra cartas futuras.
- **Avaliação de técnicos** trimestral (qualidade das orientações, prazos, consistência de lançamentos). Inspiração pra mecânicas futuras.

---

## 4. Pendências conhecidas

Ver também `PROGRESSO.md`.

- **Nunca testado de verdade:** abrir o `JOGAR.bat`, jogar de outro PC na rede, modo de 1 mês por dia, colega jogando sem explicação até o mês 4 ou 5 (quando a primeira auditoria volta).
- **Poucas cartas de dilema** (14): vão repetir rápido.
- **Fotos "certas" mostram o Valdir**, mas aparecem em relatórios de qualquer técnico. Precisa de versões por técnico ou fotos sem técnico identificável.
- **Balanceamento** depois que gente de verdade jogar.
- **Imagens:** 103 de 115 prontas; o início do jogo está completo (ver `PROGRESSO.md`). A fila está no `INICIO_COMPLETO_GEMINI.md`.
