# ATeG Tycoon: onde paramos

Salvo em 16/12/2026. Atualizado em 17/12: projeto no GitHub (https://github.com/kaduzera12/jogo-ateg) com `README.md` e `docs/DESIGN.md`; todas as imagens do início do jogo (Lotes 0 a 11) geradas, conferidas e aprovadas.

## Para retomar

1. **Imagens:** o Gemini lê o **`INICIO_COMPLETO_GEMINI.md`** (a fila) junto com o **`INSTRUCOES_GEMINI.md`** (estilo, regras e descrição de cada imagem). Mandar:
   > A pasta do projeto neste computador é `CAMINHO_DESTE_PC\jogo-ateg`. Nos arquivos .md, onde aparecer `C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg`, use esse caminho no lugar. Leia o INSTRUCOES_GEMINI.md e o INICIO_COMPLETO_GEMINI.md. Os Lotes 0 a 11 estão prontos; só gere as imagens de "Não gerar agora" quando o Carlos pedir.

   Ignorar o `PRIORIDADE_GEMINI.md` (fila antiga).
2. **Revisão:** juntar 2 ou 3 lotes e pedir pro Claude analisar de uma vez. O Lote 3 (fotos de fraude) vale olhar assim que sair.
3. **Jogar:** dois cliques em `jogo\JOGAR.bat`.

## Imagens: 103 de 115 prontas, todas conferidas e aprovadas (17/12)

O **início do jogo está 100% coberto** (Lotes 0 a 11 do `INICIO_COMPLETO_GEMINI.md`). Faltam só as 12 do meio e do fim, que ainda não devem ser geradas.

| Grupo | Prontas | Falta |
|---|---|---|
| Sedes | 5/5 | nada |
| Supervisores | 4/4 | nada |
| Coordenadores (avatares) | 6/6 | nada |
| Técnicos | 12/12 | nada |
| Produtores | 8/8 | nada |
| Fotos de relatório | 9/10 | horta_ok |
| Cartas de situação | 8/12 | relatorio, contratacao, edital, benchmarking |
| Ícones | 16/20 | rebirth, cadeia_leite, cadeia_corte, cadeia_horta |
| Entrada, história e cidade | 8/11 | fachada_3, fachada_4, fachada_5 |
| Veículos | 4/4 | nada |
| Mapa | 5/5 | nada |
| Troféus | 8/8 | nada |
| Decoração | 10/10 | nada |

O Valdir usa o arquivo `assets\00_teste\teste_valdir.png`; o jogo já procura lá, não precisa gerar de novo.

**Ajustes opcionais** anotados na revisão de 17/12 (não bloqueiam nada):
- `carta_clima`: a caminhonete parece só andando na lama, não atolada até a porta.
- `produtor_08`: a porteira parece um caixote de madeira.

## Jogo

- [x] Jogo completo em `jogo\` (servidor Python + página). Regras em `jogo\regras.py`, tela em `jogo\web\index.html`
- [x] Imagens entram sozinhas: salvou com o nome certo, F5
- [x] Testado com 2 jogadores no mesmo PC: decisões, post-it, ajudar, denunciar, roubar técnico
- [x] Progressão testada por simulação
- [x] Servidor rodado em 17/12 (`py -3`): página, imagens e criação de conta funcionando. O `JOGAR.bat` agora usa o `py` quando existe
- [ ] Testar de um PC pro outro na rede (e o aviso do firewall)
- [ ] Testar o modo de 1 mês por dia (`"minutos_por_mes": 1440` no `jogo\config.json`; hoje está em 0 = tempo liberado)
- [ ] Mostrar pra um colega, sem explicar nada, até o mês 4 ou 5

## Melhorias anotadas, ainda não feitas

- Escrever mais cartas de situação (hoje são 14, vai repetir)
- As fotos "certas" mostram o Valdir, mas aparecem em relatórios de qualquer técnico. Precisa de versões por técnico ou de fotos sem técnico identificável

## Arquivos

- `INSTRUCOES_GEMINI.md`: estilo, regras de imagem e a descrição de cada uma das 115
- `INICIO_COMPLETO_GEMINI.md`: **a fila atual do Gemini**
- `AJUSTES_GEMINI.md`: ajustes já feitos e aprovados (rodada 2 concluída)
- `PRIORIDADE_GEMINI.md`: fila antiga, substituída
- `prototipo.html`: protótipo antigo de 6 meses
- `jogo\dados\save.json`: o save dos jogadores (criado na primeira partida)
