# ATeG Tycoon: continuar em casa

Comece por aqui. O detalhe completo do andamento está no `PROGRESSO.md`.

## 1. Preparar o PC (5 minutos)

1. Extraia o zip onde quiser. Você vai ter uma pasta `jogo-ateg`.
2. Instale o **Python 3** se não tiver: https://www.python.org/downloads/ (na instalação, marque **"Add python.exe to PATH"**). Não precisa de nenhuma biblioteca.
3. Dois cliques em `jogo-ateg\jogo\JOGAR.bat`. O jogo abre em `http://localhost:3000`. Deixe a janela preta aberta.
4. Se o Windows perguntar do firewall, permita em rede privada.

## 2. O que precisa ser feito

### Testar
- [ ] Abrir o `JOGAR.bat` (ele nunca foi executado; se não abrir, rode `python servidor.py` dentro da pasta `jogo`)
- [ ] Jogar até o mês 4 ou 5, quando a primeira auditoria volta
- [ ] Testar de outro PC ou notebook na mesma rede, pelo endereço que aparece na janela preta
- [ ] Testar o modo de 1 mês por dia (`"minutos_por_mes": 1440` no `jogo\config.json`; hoje está 0 = tempo liberado)
- [ ] Mostrar pra um colega sem explicar nada

### Imagens (103 de 115 prontas: o início do jogo está completo)
- [x] Lote 0: capa e 4 cenas da história (5)
- [x] Lote 1: avatares dos coordenadores (6)
- [x] Lote 2: produtores 03 a 08 (6, o 01 e o 02 estão prontos)
- [x] Lote 3: fotos de fraude (5) **pedir pro Claude conferir assim que sair**
- [x] Lote 4: ícones do início (12)
- [x] Lote 5: cartas de situação do início (8)
- [x] Lote 6: técnicos pra contratar (10)
- [x] Lote 7: cidade (3)
- [x] Lote 8: mapa (5)
- [x] Lote 9: frota (4)
- [x] Lote 10: troféus (8)
- [x] Lote 11: decoração (10)
- [ ] Depois: as 12 do meio e do fim (lista no fim do `INICIO_COMPLETO_GEMINI.md`)

### Melhorias no jogo
- [ ] Escrever mais cartas de situação (são 14, vai repetir)
- [ ] Resolver as fotos "certas": elas mostram o Valdir, mas aparecem em relatório de qualquer técnico
- [ ] Balancear depois que gente de verdade jogar

## 3. O que colar pro Gemini

Os `.md` dele foram escritos com o caminho do PC do trabalho. **Troque o caminho abaixo pelo da sua casa** e cole:

> A pasta do projeto neste computador é `COLE_AQUI_O_CAMINHO\jogo-ateg`. Nos arquivos .md, onde aparecer `C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg`, use esse caminho no lugar. Leia o INSTRUCOES_GEMINI.md e o INICIO_COMPLETO_GEMINI.md. Os Lotes 0 a 11 estão prontos; só gere as imagens de "Não gerar agora" quando eu pedir.

Se usar o Gemini pelo site, anexe o `INSTRUCOES_GEMINI.md`, o `INICIO_COMPLETO_GEMINI.md` e as imagens de referência que o lote pedir, e salve cada imagem na pasta com o nome exato.

## 4. O que colar pro Claude

O Claude de casa não sabe nada desta conversa. Abra ele dentro da pasta `jogo-ateg` e cole:

> Vamos continuar o jogo do ATeG. Leia o CONTINUAR_EM_CASA.md e o PROGRESSO.md antes de fazer qualquer coisa.

### Contexto pra ele (já decidido, não precisa perguntar de novo)
- Jogo de navegador em rede local, tycoon de decisões com tema SENAR ATeG, sessões curtas.
- Dentro do jogo todo mundo é coordenador, mas quem joga pode não conhecer o trabalho. **Uma regra só pode ser cobrada depois de ensinada.**
- 1 técnico atende até 30 produtores; 1 supervisor gere até 15 técnicos. As 4h de visita são informação do relatório, não tempo de espera.
- Jogo infinito, ficando com o progresso, com rebirth opcional ("promoção").
- Arte: 2D isométrica, cartunesca com humor, jogada no PC. Tela principal é o escritório.
- A arte é gerada no Gemini e o Claude confere em lotes. Problema de imagem vai no `AJUSTES_GEMINI.md`, **com o erro e a solução**.
- Os logos de marca nas caminhonetes da `sede_4.png` podem ficar.
- Imagens de recorte vêm com fundo magenta de propósito: o jogo remove por filtro na tela.
