# Changelog

O que mudou no ATeG Tycoon, do mais recente para o mais antigo. Quem faz a mudança acrescenta as linhas no próprio Pull Request, em linguagem simples.

## 17/12/2026
- Imagens do início do jogo completas: Lotes 1 a 11 gerados e aprovados (avatares, produtores, técnicos, fotos de fraude, ícones, cartas, cidade, mapa, frota, troféus e decoração). 103 de 115 prontas; faltam só as 12 do meio e do fim
- Lobby: as fachadas agora caem dentro dos 8 lotes cercados do `lobby_cidade.png` (antes eram 12 posições que não batiam com a imagem)
- `JOGAR.bat` usa o `py` quando o comando `python` não existe no PC

## 16/12/2026
- Projeto publicado no GitHub, com `README.md` (como rodar, estrutura, fluxo de arte e de colaboração por fork) e `docs/DESIGN.md` (decisões, mecânicas e regras reais da ATeG que o jogo ensina)
- `produtor_01` e `produtor_02` conferidos e aprovados: 21 de 115 imagens prontas
- `PROGRESSO.md` indica a fila atual do Gemini (`INICIO_COMPLETO_GEMINI.md`, a partir do Lote 0)
- Modelo de Pull Request e este changelog criados
- Lote 0 aprovado: capa (`tela_inicial`) e as 4 cenas da história (`historia_1` a `historia_4`). 26 de 115 imagens prontas; o Gemini segue pelo Lote 1 (avatares dos coordenadores)
- Jogo completo em `jogo/` (servidor Python + página): relatórios com regras ensinadas pela Marta, dilemas, fechamento do mês, turmas de 24 meses, supervisores, rebirth, troféus e ações entre jogadores (post-it, ajudar, denunciar, roubar técnico)
