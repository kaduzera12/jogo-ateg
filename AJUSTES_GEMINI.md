# Ajustes de imagem: rodada 2 (fotos dos relatórios)

Gemini, leia este arquivo inteiro antes de gerar qualquer coisa. As regras do `INSTRUCOES_GEMINI.md` continuam valendo. A rodada 1 (sedes) está concluída.

## O que NÃO mexer

- `foto_produtor_ok.png`, `foto_cachorro.png` e `foto_selfie.png`: aprovadas.
- Todas as sedes e todos os supervisores: aprovados.

## Ajuste único: `foto_recomendacao_ok.png`

Pasta: `C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg\assets\04_fotos_relatorio\`

### Erro
O produtor desta foto é uma pessoa diferente do produtor da `foto_produtor_ok.png`:

| | `foto_produtor_ok` (correto) | `foto_recomendacao_ok` (errado) |
|---|---|---|
| Bigode | grisalho | não tem |
| Camisa | xadrez bege e marrom | creme lisa |
| Calça | jeans azul | cinza escura |
| Chapéu | feltro/palha bege com faixa escura | palha simples |

A calça do técnico também mudou: é marrom escura na primeira e cáqui clara na segunda.

### Por que é um problema
As duas fotos aparecem **lado a lado no mesmo relatório** e representam a mesma visita. A mecânica do jogo é o jogador procurar inconsistências para descobrir fraude. Com pessoas diferentes, ele vai recusar um relatório correto achando que encontrou uma irregularidade.

### Solução
1. **Edite a imagem existente. Não gere uma nova.** Envie ao editor duas imagens: `foto_recomendacao_ok.png` como imagem a editar e `foto_produtor_ok.png` como referência dos personagens.
2. Troque o produtor (homem à direita) pelo produtor da referência: mesmo rosto, bigode grisalho, chapéu, camisa xadrez, calça jeans e botinas. Mantenha a pose atual, com as mãos na cintura.
3. Troque a cor da calça do técnico para o marrom escuro da referência.
4. Todo o resto permanece idêntico: cocho, cerca, vaca, ipê, céu, enquadramento e o gesto de apontar.

### Prompt de edição
> Edit the first image, do not create a new one. Use the second image only as character reference. Replace the farmer on the right with the exact same farmer from the reference: same face, grey mustache, same hat, same beige and brown plaid shirt, blue jeans and boots, keeping his current pose with hands on hips. Change the technician's trousers to the same dark brown as in the reference. Keep the feeding trough, fence, cow, tree, sky, framing and the pointing gesture exactly identical. Physically coherent, five fingers on each hand, no merged objects, no text, no logos.

### Conferir antes de entregar
- [ ] Colocando as duas fotos lado a lado, o produtor é reconhecivelmente o mesmo homem
- [ ] O técnico está com a mesma roupa nas duas
- [ ] Continua claro que o técnico está apontando para o cocho
- [ ] Mãos com cinco dedos, sobretudo a que aponta
- [ ] Nada mais mudou
- [ ] Continua 800x600, com o nome `foto_recomendacao_ok.png`, na mesma pasta

## Depois do ajuste

Siga o `PRIORIDADE_GEMINI.md`: gere `tecnico_junior.png` e depois o Lote 5 (ícones). **Pare para o usuário conferir.**
