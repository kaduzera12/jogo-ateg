# ATeG Tycoon: onde paramos

Salvo em 16/12/2026, quando o Gemini bateu no limite de uso. Atualizado em 16/12 à noite: projeto no GitHub (https://github.com/kaduzera12/jogo-ateg), com `README.md` e `docs/DESIGN.md`; `produtor_01` e `produtor_02` conferidos e aprovados.

## Para retomar

1. **Imagens:** o Gemini lê o **`INICIO_COMPLETO_GEMINI.md`** (a fila) junto com o **`INSTRUCOES_GEMINI.md`** (estilo, regras e descrição de cada imagem). Mandar:
   > A pasta do projeto neste computador é `CAMINHO_DESTE_PC\jogo-ateg`. Nos arquivos .md, onde aparecer `C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg`, use esse caminho no lugar. Leia o INSTRUCOES_GEMINI.md e o INICIO_COMPLETO_GEMINI.md. Retome pelo Lote 0, pulando o que já existe na pasta. Pare quando terminar o lote.

   Ignorar o `PRIORIDADE_GEMINI.md` (fila antiga).
2. **Revisão:** juntar 2 ou 3 lotes e pedir pro Claude analisar de uma vez. O Lote 3 (fotos de fraude) vale olhar assim que sair.
3. **Jogar:** dois cliques em `jogo\JOGAR.bat`.

## Imagens: 21 de 115 prontas, todas conferidas e aprovadas

| Grupo | Prontas | Falta |
|---|---|---|
| Sedes | 5/5 | nada |
| Supervisores | 4/4 | nada |
| Técnicos | 2/12 (Valdir e Júnior) | 10 |
| Produtores | 2/8 (01 e 02) | 03 a 08 |
| Coordenadores (avatares) | 0/6 | 6 |
| Fotos de relatório | 4/10 (produtor, recomendação, cachorro, selfie) | dedo, noite, borrada, de_uma_foto, montagem, horta_ok |
| Cartas de situação | 0/12 | 12 |
| Ícones | 4/20 (verba, produtores, qualidade, moral) | 16 |
| Entrada, história e cidade | 0/11 | 11 |
| Veículos | 0/4 | 4 |
| Mapa | 0/5 | 5 |
| Troféus | 0/8 | 8 |
| Decoração | 0/10 | 10 |

O Valdir usa o arquivo `assets\00_teste\teste_valdir.png`; o jogo já procura lá, não precisa gerar de novo.

Para o **início do jogo ficar 100%** faltam 82 imagens (Lotes 0 a 11 do `INICIO_COMPLETO_GEMINI.md`). As outras 12 são do meio e do fim.

## Jogo

- [x] Jogo completo em `jogo\` (servidor Python + página). Regras em `jogo\regras.py`, tela em `jogo\web\index.html`
- [x] Imagens entram sozinhas: salvou com o nome certo, F5
- [x] Testado com 2 jogadores no mesmo PC: decisões, post-it, ajudar, denunciar, roubar técnico
- [x] Progressão testada por simulação
- [ ] Abrir o `JOGAR.bat` pela primeira vez (nunca foi executado)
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
