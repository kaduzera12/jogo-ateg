# ATeG Tycoon: onde paramos

Salvo em 16/12/2026. Atualizado em 17/12/2026: projeto no GitHub (https://github.com/kaduzera12/jogo-ateg) com `README.md` e `docs/DESIGN.md`; todas as **115/115 imagens** do jogo geradas (Lotes 0 a 11 conferidos e aprovados pelo Claude; Lotes 12 a 14 gerados e revisados pelo checklist 6.3, prontos para conferência final do Claude).

## Para retomar

1. **Imagens:** o Gemini lê o **`INICIO_COMPLETO_GEMINI.md`** (a fila) junto com o **`INSTRUCOES_GEMINI.md`** (estilo, regras e descrição de cada imagem). Mandar:
   > A pasta do projeto neste computador é `CAMINHO_DESTE_PC\jogo-ateg`. Nos arquivos .md, onde aparecer `C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg`, use esse caminho no lugar. Leia o INSTRUCOES_GEMINI.md e o INICIO_COMPLETO_GEMINI.md. Os Lotes 0 a 11 estão prontos; só gere as imagens de "Não gerar agora" quando o Carlos pedir.

   O `INICIO_COMPLETO_GEMINI.md` é a única fila. Todos os Lotes 0 a 14 (115/115 imagens) foram gerados em 17/12/2026.
2. **Revisão:** pedir para o Claude fazer a conferência final dos Lotes 12 a 14 (12 imagens).
3. **Jogar:** dois cliques em `jogo\JOGAR.bat`.

## Imagens: 115 de 115 prontas (17/12/2026)

Todas as **115 imagens** do jogo estão geradas no disco (117 arquivos PNG contando as 3 de teste em `00_teste/`, já que `teste_valdir.png` é o Valdir do jogo). Os Lotes 0 a 11 (103 imagens) já foram conferidos e aprovados pelo Claude; os Lotes 12 a 14 (12 imagens) foram gerados e revisados pelo checklist 6.3 em 17/12/2026 e aguardam conferência final do Claude.

| Grupo | Prontas | Falta |
|---|---|---|
| Sedes | 5/5 | nada |
| Supervisores | 4/4 | nada |
| Coordenadores (avatares) | 6/6 | nada |
| Técnicos | 12/12 | nada |
| Produtores | 8/8 | nada |
| Fotos de relatório | 10/10 | nada |
| Cartas de situação | 12/12 | nada |
| Ícones | 20/20 | nada |
| Entrada, história e cidade | 11/11 | nada |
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
- `prototipo.html`: protótipo antigo de 6 meses
- `jogo\dados\save.json`: o save dos jogadores (criado na primeira partida)
