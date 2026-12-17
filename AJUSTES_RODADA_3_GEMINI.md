# Ajustes de imagem: rodada 3

Gemini, leia este arquivo inteiro antes de gerar qualquer coisa. As regras do `INSTRUCOES_GEMINI.md` continuam valendo (estilo, paleta, nada de texto, coerência física da seção 3.1 e revisão da 6.3). As 115 imagens do jogo já existem. **Este arquivo só corrige 5 delas.** Não gere nenhuma outra.

Pasta raiz: `C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg\assets\`

## O que NÃO mexer

Todas as outras imagens estão aprovadas, em especial `foto_recomendacao_ok.png`, `foto_horta_ok.png` e `historia_3.png`.

## Ordem de trabalho

1. Ajuste 1: `foto_produtor_ok.png` (editar)
2. Ajuste 2: `historia_1.png` (refazer sem o personagem)
3. Ajuste 3: `historia_2.png` (refazer sem o personagem)
4. Ajuste 4: `carta_clima.png` (editar)
5. Ajuste 5: `produtor_08.png` (editar)

Faça um por vez. Ao fim de cada um, diga o que fez e espere o usuário mandar seguir. **Sobrescreva o arquivo existente, com o mesmo nome e na mesma pasta.** Esta é a única situação em que sobrescrever é permitido.

---

## Ajuste 1: `foto_produtor_ok.png`

Pasta: `04_fotos_relatorio\` · 800x600 · cena

### Erro
O técnico segura a prancheta com a **folha virada para o espectador**, como se ele mostrasse o papel para a câmera. Fisicamente ele não consegue ler o que está segurando. Nas outras duas fotos "certas" (`foto_recomendacao_ok.png` e `foto_horta_ok.png`) a prancheta está do jeito certo: ele a segura **de frente para si mesmo**, então quem vê a foto enxerga o **verso** da prancheta e o prendedor metálico no alto. As três fotos aparecem juntas nos relatórios e precisam ser consistentes.

### Solução
1. **Edite a imagem existente. Não gere uma nova.** Envie `foto_produtor_ok.png` como imagem a editar e `foto_recomendacao_ok.png` como referência de como o técnico segura a prancheta.
2. Gire a prancheta: o verso (madeira lisa, prendedor no alto) fica virado para o espectador, e a folha de papel fica voltada para o técnico, como quem lê. Ele continua segurando com as duas mãos, de cinco dedos, à frente do peito.
3. Todo o resto permanece idêntico: os dois homens, as roupas, o curral, as vacas, o ipê, o céu e o enquadramento.

### Prompt de edição
> Edit the first image, do not create a new one. Use the second image only as reference for how the clipboard is held. Change only the clipboard in the technician's hands: it must be held facing the technician himself, so the viewer sees the plain wooden back of the clipboard with the metal clip at the top, and the paper is not visible. Both hands hold it in front of his chest, five fingers on each hand, actually gripping the board. Keep both men, their clothes, faces, poses, the corral, cows, yellow ipe tree, sky and framing exactly identical. No text, no logos. Physically coherent scene. Correct occlusion and object boundaries, nothing crossing or breaking out of frames, no merged objects, anatomically correct hands with five fingers, no extra limbs.

### Conferir antes de entregar
- [ ] O espectador vê o verso da prancheta e o prendedor, igual à `foto_recomendacao_ok.png`
- [ ] As duas mãos seguram a prancheta de verdade, com cinco dedos
- [ ] O produtor e o resto da cena não mudaram
- [ ] Continua 800x600, com o nome `foto_produtor_ok.png`

---

## Ajuste 2: `historia_1.png`

Pasta: `10_entrada\` · 1920x1080 · cena

### Erro
A imagem mostra, de costas, **um coordenador específico**: homem jovem, cabelo castanho curto, camisa verde, calça cáqui. Mas o jogador escolhe entre 6 avatares (homens e mulheres, de idades e etnias diferentes). Quem escolheu a coordenadora negra de cabelo cacheado ou o coordenador indígena vê na história **outra pessoa** como se fosse ele. A história precisa funcionar para qualquer avatar.

### Solução
A história passa a ser vista **pelos olhos do jogador (câmera em primeira pessoa)**. **Nenhuma pessoa aparece na imagem**: nem de costas, nem de lado, nem só as mãos, os braços ou a sombra de alguém.

Refaça a cena com a mesma porta torta, o mesmo corredor, o banquinho e a planta. Troque o personagem por um **objeto que sirva para qualquer pessoa**: a maleta de couro marrom apoiada no chão, em primeiro plano, perto do espectador, como se o jogador a tivesse acabado de pôr ali. A câmera fica na altura dos olhos, olhando para a porta.

Mantenha: paleta, luz quente vindo da esquerda, azulejos de terracota, o letreiro de madeira na porta com rabiscos ilegíveis, a dobradiça solta e a porta caindo aos pedaços. O espaço à esquerda e abaixo, onde ficava o personagem, agora mostra mais corredor e piso.

### Prompt
> 2D isometric cartoon game art, rounded shapes, thin dark brown outline (#3B2F2F), soft cel shading in 2-3 tones, warm light from top-left, countryside of Mato Grosso do Sul, Brazil, palette of greens, red earth, ipe yellow and cream, friendly and humorous, consistent with the reference images. No text, no letters, no numbers, no logos, no watermark. First-person point of view in a small hallway of a rural union building: a battered wooden door hanging crooked in its frame, with a loose hinge, peeling varnish, a crack in a panel and a small hanging wooden sign with illegible scribbles. Terracotta floor tiles, cream walls, a small wooden stool and a potted plant next to the door. In the foreground on the floor, close to the viewer, a brown leather briefcase standing upright. There is no person anywhere in the image: no figure, no back, no hands, no arms, no shadow of a person. Camera at eye level looking at the door, 16:9. Physically coherent scene. Correct occlusion and object boundaries, nothing crossing or breaking out of frames or screens, no merged objects.

### Conferir antes de entregar
- [ ] Não existe nenhuma pessoa, parte do corpo ou sombra de pessoa
- [ ] A porta continua torta e caindo aos pedaços, com o letreiro sem letras legíveis
- [ ] A maleta está no chão, inteira, apoiada de verdade
- [ ] Mesmo estilo e luz das outras imagens da história
- [ ] 1920x1080, nome `historia_1.png`

---

## Ajuste 3: `historia_2.png`

Pasta: `10_entrada\` · 1920x1080 · cena

### Erro
Mesmo problema da `historia_1`: o coordenador aparece de costas em primeiro plano, com cabelo escuro curto e camisa verde, e não representa o avatar que o jogador escolheu.

### Solução
Mantenha a **Marta** exatamente como está (mesma personagem de `supervisor_marta.png`), a mesa de madeira, a pilha de pastas apoiada na mesa, a janela com o ipê, o filtro de barro no banquinho e a xícara. Marta continua sentada, sorrindo, olhando **para o espectador**, e **estende a chave com uma mão, em direção à câmera**, como se a entregasse ao jogador.

**Tire o coordenador por completo**: cabeça, ombros, camisa e qualquer parte do corpo dele. A câmera passa a ser o próprio jogador, sentado diante da mesa. **Não desenhe a mão de quem recebe a chave**, nem braço, nem sombra. A chave (com chaveiro verde) fica pendurada na mão da Marta, a meia distância entre ela e a câmera, e o primeiro plano mostra só a mesa vazia.

Marta apoia a outra mão sobre a mesa. A pilha de pastas fica apoiada na mesa, à direita, sem tocar nela de forma estranha.

### Prompt de edição
> Use the first image as the base and the reference `supervisor_marta.png` for Marta's face, glasses with cord, hair and green vest. Redo the scene from the player's first-person point of view: completely remove the person in the foreground (head, shoulders, green shirt, everything). Marta sits behind the wooden desk, smiling and looking straight at the viewer, holding out a key with a green keychain in one hand toward the camera, the other hand resting flat on the desk. Five fingers on each hand, the key actually pinched between her fingers. The foreground shows only the empty wooden desk. No second person, no hand, arm or shadow of the receiving person anywhere. Keep the window with the yellow ipe tree, the clay water filter on its stool with a cup, the tall pile of folders resting on the desk, the warm light and the style identical. No text, no logos. Physically coherent scene. Correct occlusion and object boundaries, nothing crossing or breaking out of frames or screens, no merged objects, anatomically correct hands with five fingers, no extra limbs.

### Conferir antes de entregar
- [ ] Só a Marta aparece na imagem, e ela é reconhecivelmente a mesma
- [ ] Nenhuma outra pessoa, mão, braço ou sombra
- [ ] A chave está presa nos dedos dela, e a mão tem cinco dedos
- [ ] A pilha de pastas está apoiada na mesa
- [ ] 1920x1080, nome `historia_2.png`

---

## Ajuste 4: `carta_clima.png`

Pasta: `05_cartas\` · 1024x768 · cena

### Erro
O texto da carta diz que a caminhonete está **atolada**, mas a imagem mostra uma caminhonete **andando** numa estrada enlameada: as rodas aparecem inteiras e só há um pouco de lama por perto.

### Solução
1. **Edite a imagem existente.** Mantenha a caminhonete (mesma cor e faixa verde), a estrada, a cerca, o ipê, a porteira, as casas ao longe, a chuva e o céu cinzento.
2. Faça a caminhonete **afundada na lama**: a lama grossa e marrom sobe **até a borda de baixo das portas**, cobrindo as quatro rodas. De cada roda só aparece um pedaço do alto do pneu, saindo da lama.
3. A **carroceria continua inteira, reta e alinhada**, parada, sem inclinação estranha. Nada de roda solta, torta ou fora do lugar.
4. Mostre o esforço: lama espirrada na lateral da caminhonete e atrás de uma das rodas, sulcos fundos na estrada atrás dela, e poças em volta.

### Prompt de edição
> Edit the existing image, do not create a new one. Keep the white pickup truck with the green stripe, the dirt road, fence, yellow ipe tree, gate, distant houses, rain and grey sky. Change only the truck's situation: it is now stuck in deep thick brown mud that reaches up to the bottom edge of the doors, covering all four wheels so only a small arc of the top of each tire shows above the mud. The truck body stays whole, level and perfectly aligned, parked and stuck, not tilted and not moving. Mud splattered on the lower side panels, deep ruts in the road behind the truck, puddles around it. No text, no logos. Physically coherent scene. Correct occlusion and object boundaries, no merged objects, no extra wheels, wheels symmetric and correctly seated in the wheel wells.

### Conferir antes de entregar
- [ ] Dá para ver de relance que a caminhonete está atolada
- [ ] A lama chega à borda de baixo das portas, e as rodas ficam quase escondidas
- [ ] A carroceria está inteira, reta e alinhada
- [ ] O resto da cena não mudou
- [ ] 1024x768, nome `carta_clima.png`

---

## Ajuste 5: `produtor_08.png`

Pasta: `02_personagens\produtores\` · 1024x1024 · recorte (fundo magenta `#FF00FF`)

### Erro
A estrutura de madeira parece um **caixote** (quadrada, com quatro cantos pregados e uma diagonal), e não uma **porteira de fazenda**. O produtor é o que nunca está em casa: ele deve estar espiando por trás de uma porteira.

### Solução
Mantenha o **mesmo produtor**: mesmo rosto, chapéu de palha com faixa marrom e expressão. Troque só a estrutura:

1. Uma **porteira de fazenda** bem mais larga que alta (cerca de 2,5 vezes mais larga que alta), com **4 tábuas horizontais largas**, quase encostadas umas nas outras, com só uma fresta fina e escura entre elas, para continuar opaca e o corpo dele não aparecer.
2. Uma **trava diagonal** que sobe de um canto até o canto oposto, como as de porteira de verdade.
3. **Dois mourões de cerca** altos e redondos nas pontas, mais altos que a porteira, com **dobradiças de metal** de um lado, uma **corrente com cadeado** do outro, e **dois trechos curtos de cerca** (tábuas ou arame) saindo para os lados, cortados limpos pela margem.
4. O produtor aparece **só com o chapéu e os olhos acima da tábua de cima**, sem boca e sem ombros.
5. Fundo magenta liso, sem sombra no chão. Os mourões terminam em corte reto embaixo, sem chão. Sem nenhum magenta no desenho. Margem de uns 8%.

### Prompt de edição
> Edit the existing image, do not create a new one. Keep exactly the same farmer: same face, same eyes and expression, same straw hat with the brown band. Replace the crate-like wooden box with a real farm gate: very wide and low, about 2.5 times wider than tall, made of 4 wide horizontal planks almost touching each other with only a thin dark gap, one diagonal brace running corner to corner, two tall round fence posts at both ends taller than the gate, metal hinge straps on one post, a chain with a padlock on the other post, and short sections of fence rail extending to both sides, cleanly cut by the image margin. Opaque gate, so the farmer's body is not visible: only his hat and eyes show above the top plank, no mouth, no shoulders. Single subject, fully visible, centered, isolated on a flat solid #FF00FF magenta background, no ground shadow, no magenta on the subject, posts end in a clean flat cut at the bottom. No text, no logos. Physically coherent scene. Correct occlusion and object boundaries, no merged objects.

### Conferir antes de entregar
- [ ] Parece uma porteira de fazenda, e não um caixote
- [ ] O produtor é o mesmo, com o mesmo chapéu e olhar
- [ ] Só o chapéu e os olhos aparecem acima da tábua de cima
- [ ] Fundo magenta liso e sem magenta no desenho
- [ ] 1024x1024, nome `produtor_08.png`

---

## Depois dos ajustes

Diga ao usuário o que gerou, o que pulou e o que simplificou, e **pare**. O Claude vai conferir.
