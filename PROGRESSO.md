# ATeG Tycoon: onde paramos

Salvo em 16/12/2026. Atualizado em 17/12/2026: projeto no GitHub (https://github.com/kaduzera12/jogo-ateg) com `README.md` e `docs/DESIGN.md`; todas as **115/115 imagens** do jogo geradas, conferidas e aprovadas pelo Claude (Lotes 0 a 14 e as rodadas de ajustes 3 e 4). Traços dos técnicos e limite de 2 investigações por mês já estão no jogo.

## Para retomar

1. **Imagens:** o Gemini lê o **`INICIO_COMPLETO_GEMINI.md`** (a fila) junto com o **`INSTRUCOES_GEMINI.md`** (estilo, regras e descrição de cada imagem). Mandar:
   > A pasta do projeto neste computador é `CAMINHO_DESTE_PC\jogo-ateg`. Nos arquivos .md, onde aparecer `C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg`, use esse caminho no lugar. Leia o INSTRUCOES_GEMINI.md e o INICIO_COMPLETO_GEMINI.md.

   O `INICIO_COMPLETO_GEMINI.md` é a única fila. **Não há mais nenhuma imagem pendente**: os Lotes 0 a 14 (115/115) estão prontos e conferidos. Só mande o Gemini gerar de novo se for pedir um ajuste novo (use um arquivo `AJUSTES_...`).
2. **Imagens:** nada pendente. Ajuste opcional: `carta_clima` (a lama não chega à borda das portas).
3. **Jogar:** dois cliques em `jogo\JOGAR.bat`.

## Imagens: 115 de 115 prontas (17/12/2026)

Todas as **115 imagens** do jogo estão geradas no disco (117 arquivos PNG contando as 3 de teste em `00_teste/`, já que `teste_valdir.png` é o Valdir do jogo). Todas foram conferidas e aprovadas pelo Claude em 17/12/2026, incluindo os Lotes 12 a 14 e as rodadas de ajustes 3 e 4.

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

**Ajustes feitos em 17/12** (`AJUSTES_RODADA_3_GEMINI.md` e `AJUSTES_RODADA_4_GEMINI.md`):
- `historia_1` e `historia_2`: refeitas em primeira pessoa, sem o coordenador, para servirem a qualquer avatar escolhido.
- `produtor_08`: agora é uma porteira de fazenda de verdade.
- `foto_produtor_ok`, `foto_recomendacao_ok`, `foto_selfie` e `foto_montagem`: pessoas genéricas, sem rosto identificável, com o mesmo uniforme. A mesma foto serve a qualquer técnico e produtor, e a prancheta aparece sempre com o verso para a câmera.
- `carta_clima`: melhorou (rodas afundadas), mas a lama não chega à borda das portas. **Aprovada com ressalva; refazer só se incomodar.**

## Jogo

- [x] Jogo completo em `jogo\` (servidor Python + página). Regras em `jogo\regras.py`, tela em `jogo\web\index.html`
- [x] Imagens entram sozinhas: salvou com o nome certo, F5
- [x] Testado com 2 jogadores no mesmo PC: decisões, post-it, ajudar, denunciar, roubar técnico
- [x] Progressão testada por simulação
- [x] Servidor rodado em 17/12 (`py -3`): página, imagens e criação de conta funcionando. O `JOGAR.bat` agora usa o `py` quando existe
- [x] Fluxos de todas as telas testados em 17/12: todas têm saída (voltar, continuar ou cancelar), sem erros de JavaScript
- [x] Traços dos técnicos (chance de relatório irregular e erro mais comum, em `regras.py`, tabela `TRACOS`) e dica de perfil na tela Equipe
- [x] Limite de 2 "Mandar investigar" por mês (constante `LIMITE_INVEST`)
- [x] 17 dilemas novos (total 31: 11 início, 11 meio, 9 fim), 30 nomes de sítio e 15 falas de técnico. Usam as 12 artes de carta que já existem. Corrigido: o mesmo dilema não repete mais no mesmo mês
- [x] Botão "Sair" (encerra a sessão no servidor), "Voltar" nas Novidades e na história, e tecla Esc para fechar janelas
- [x] Auditoria de relatórios única: quando ela vem, cobra todos os relatórios irregulares pendentes de uma vez e zera a conta (não volta depois pelos mesmos erros). Os relatórios de um mesmo mês e os que esperam auditoria evitam repetir o tipo de erro. Dilemas de risco seguem no prazo próprio
- [x] Ilustração da carta de decisão e do aviso de fim de mês: inteira (4:3), grande e centralizada no topo, sem cortar nem esticar (antes aparecia uma faixa cortada e borrada)
- [x] Relatório de técnico sem nome mostra o ícone da botina (antes aparecia um quadrado vazio)
- [x] Recuperação de crise (moral baixa + caixa curto): com moral < 50 ou caixa < 3.000, todo dilema ganha uma 4ª opção grátis ("Conversa franca com a equipe", moral +4), caso ainda não tenha uma saída segura. Caixa negativo menor que uma folha de pagamento tira -8 de moral e -3 de qualidade (antes -15 e -5); rombo maior continua com a penalidade cheia
- [x] Backup automático: uma cópia do save por dia em `jogo\dados\backup\`, guarda as 14 mais recentes (não vai pro GitHub)
- [x] Simulação em 17/12: 300 jogadores aleatórios por 40 meses sem erro; um jogador competente simulado chega à 1ª promoção em torno do mês 39 (entre 21 e 105)
- [ ] Testar de um PC pro outro na rede (e o aviso do firewall)
- [ ] Testar o modo de 1 mês por dia (`"minutos_por_mes": 1440` no `jogo\config.json`; hoje está em 0 = tempo liberado)
- [ ] Mostrar pra um colega, sem explicar nada, até o mês 4 ou 5

## Melhorias anotadas, ainda não feitas

- Reavaliar a economia depois de jogar com gente de verdade (verba negativa aceita, intervenção da Central zera dívida; jogadores aleatórios ficam em torno de 1 técnico no mês 40)
- Se os dilemas repetirem demais com gente jogando, pedir ilustrações novas de carta ao Gemini (hoje as 31 situações dividem 12 artes)

## Arquivos

- `INSTRUCOES_GEMINI.md`: estilo, regras de imagem e a descrição de cada uma das 115
- `INICIO_COMPLETO_GEMINI.md`: **a fila atual do Gemini**
- `AJUSTES_GEMINI.md`: ajustes já feitos e aprovados (rodada 2 concluída)
- `AJUSTES_RODADA_3_GEMINI.md` e `AJUSTES_RODADA_4_GEMINI.md`: ajustes de 17/12, concluídos e aprovados
- `prototipo.html`: protótipo antigo de 6 meses
- `jogo\dados\save.json`: o save dos jogadores (criado na primeira partida)
