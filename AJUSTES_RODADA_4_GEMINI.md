# Ajustes de imagem: rodada 4 (fotos dos relatórios sem rosto identificável)

Gemini, leia este arquivo inteiro antes de gerar qualquer coisa. As regras do `INSTRUCOES_GEMINI.md` continuam valendo (estilo, paleta, nada de texto, coerência física da seção 3.1 e revisão da 6.3). **Este arquivo só corrige 4 imagens.** Não gere nenhuma outra.

Pasta raiz: `C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg\assets\04_fotos_relatorio\`

## Por que isso existe

No jogo, cada relatório de visita tem um **técnico diferente** (Cleide, Antônio, Bia, Tião e outros) e um **produtor diferente**. O rosto de cada um aparece no cabeçalho do relatório. Mas as fotos anexadas mostram **sempre o mesmo técnico de bigode, o Valdir, e o mesmo produtor**. Num jogo em que o jogador procura inconsistência para descobrir fraude, isso o faz recusar relatórios certos: "a foto é do Valdir, mas o relatório é da Cleide".

Não dá para gerar uma foto por técnico (seriam dezenas). **A solução é tirar o rosto identificável das fotos.** Assim a mesma foto serve para qualquer técnico e qualquer produtor, e o que o jogador analisa é só o que importa: a prova da visita.

## Regra de ouro desta rodada: ninguém pode ser reconhecível

Em todas as 4 imagens, qualquer pessoa que apareça deve ser **genérica**:

- **Sem bigode, sem barba, sem rugas marcadas, sem cabelo característico.**
- **Rostos simples**: olhos pequenos e boca em uma curva só, sem detalhes. Quando a pessoa está longe, o rosto é só uma forma lisa com pontos para os olhos.
- **O chapéu de palha lança sombra sobre os olhos.**
- **Uniforme do técnico (igual em todas as fotos):** camisa verde de manga dobrada, calça marrom escura, botina, chapéu de palha e prancheta.
- **Roupa do produtor (igual em todas as fotos):** camisa xadrez bege e marrom, calça jeans, botina, chapéu de feltro bege.
- Nada de texto, logo ou marca. Nenhuma pessoa real.

A prancheta do técnico é **sempre segurada de frente para ele mesmo**: quem vê a foto enxerga o **verso** de madeira lisa e o prendedor metálico no alto, nunca a folha de papel.

## O que NÃO mexer

Todas as outras fotos estão aprovadas e ficam como estão: `foto_cachorro`, `foto_dedo`, `foto_noite`, `foto_borrada`, `foto_de_uma_foto` (essa não tem pessoa) e `foto_horta_ok`. Todas as outras imagens do jogo também.

## Relação com a rodada 3

O **Ajuste 1 da rodada 3** (`AJUSTES_RODADA_3_GEMINI.md`, a prancheta de `foto_produtor_ok.png`) **é substituído por este arquivo**. Se ainda não foi feito, **não faça**: o Ajuste 1 abaixo já inclui a correção da prancheta. Os Ajustes 2, 3, 4 e 5 da rodada 3 continuam valendo.

## Ordem de trabalho

1. Ajuste 1: `foto_produtor_ok.png`
2. Ajuste 2: `foto_recomendacao_ok.png`
3. Ajuste 3: `foto_selfie.png`
4. Ajuste 4: `foto_montagem.png`

Faça um por vez. Ao fim de cada um, diga o que fez e espere o usuário mandar seguir. **Sobrescreva o arquivo existente, com o mesmo nome e na mesma pasta.** Esta é a única situação em que sobrescrever é permitido.

Todas as 4 imagens: cena, **800x600**, PNG.

---

## Ajuste 1: `foto_produtor_ok.png`

### Como está
Técnico (Valdir, de bigode) e produtor (de bigode grisalho) lado a lado, de frente, grandes e sorrindo, em frente ao curral. A prancheta está com a folha virada para o espectador.

### Como deve ficar
A **mesma cena e o mesmo enquadramento geral**: curral à esquerda, vacas, ipê amarelo à direita, estrada de terra, céu azul. Mas os dois homens ficam **mais distantes da câmera**: cada um ocupa cerca de **35% da altura do quadro** (hoje ocupam quase 85%). Continuam lado a lado, de frente, posando para a foto, com um pequeno espaço entre eles.

- Rostos simples, genéricos, sorrindo de forma discreta, sombra do chapéu sobre os olhos, **sem bigode**.
- Técnico à esquerda, com o uniforme descrito acima, segurando a prancheta com **o verso virado para a câmera**.
- Produtor à direita, com a roupa descrita acima, braços ao longo do corpo.
- **Exatamente duas pessoas**, com um pequeno espaço entre elas, sem braços fundidos.

### Prompt de edição
> Edit the existing image. Keep the same location and composition: wooden corral on the left with cows, yellow ipe tree on the right, red dirt road, blue sky. Redraw the two men smaller and farther from the camera, each about 35% of the frame height, standing side by side facing the camera with a small gap between them. Both are generic and not recognizable: simplified faces with small eyes and a simple smile, shadow of the straw hat across the eyes, no mustache, no beard, no wrinkles. The technician on the left wears a green shirt with rolled sleeves, dark brown trousers, boots, a straw hat, and holds a clipboard in front of his chest with the plain wooden back and metal clip facing the camera, the paper not visible. The farmer on the right wears a beige and brown plaid shirt, blue jeans, boots and a beige felt hat, arms at his sides. Exactly two people. No text, no logos. Physically coherent scene. Correct occlusion and object boundaries, nothing crossing or breaking out of frames, no merged objects, anatomically correct hands with five fingers, no extra limbs.

### Conferir antes de entregar
- [ ] Exatamente duas pessoas, bem menores no quadro, sem bigode e sem traços marcantes
- [ ] Nenhum dos dois lembra o Valdir da `teste_valdir.png`
- [ ] O verso da prancheta aparece, e a folha não
- [ ] Uniforme do técnico e roupa do produtor conforme descrito
- [ ] Curral, vacas, ipê e céu continuam no lugar
- [ ] 800x600, nome `foto_produtor_ok.png`

---

## Ajuste 2: `foto_recomendacao_ok.png`

### Como está
O técnico (bigode) aponta para o cocho recém-arrumado, e o produtor (bigode grisalho, mãos na cintura) observa. Os dois estão de frente e grandes.

### Como deve ficar
A **mesma cena**: cocho com cobertura de zinco no centro, cerca, vaca ao fundo, ipê, céu. Os dois homens ficam em **vista de três quartos por trás**, olhando para o cocho, e ocupam cerca de **40% da altura do quadro**. Assim o rosto de ninguém aparece.

- Técnico à esquerda, de costas em três quartos, **braço estendido apontando para o cocho**, prancheta na outra mão com o verso visível.
- Produtor à direita, também de costas em três quartos, mãos na cintura, olhando para o cocho.
- Se algum perfil ficar visível, o rosto é só uma forma lisa, sem bigode e com a aba do chapéu cobrindo.
- A mão que aponta tem **cinco dedos** e o gesto é legível de relance.

### Prompt de edição
> Edit the existing image. Keep the same scene: the roofed wooden feeding trough in the center with hay and mineral salt, wooden fence, cow grazing in the background, yellow ipe tree, blue sky. Redraw the two men smaller, about 40% of the frame height, seen from behind in three-quarter view, both looking at the trough, so no face is recognizable. The technician on the left wears a green shirt with rolled sleeves, dark brown trousers, boots and a straw hat; one arm is extended pointing at the trough with a clearly readable gesture, the other hand holds a clipboard with its plain wooden back and metal clip visible. The farmer on the right wears a beige and brown plaid shirt, blue jeans, boots and a beige felt hat, hands on his hips, looking at the trough. Generic simplified look, no mustache, no beard. Exactly two people. No text, no logos. Physically coherent scene. Correct occlusion and object boundaries, nothing crossing or breaking out of frames, no merged objects, anatomically correct hands with five fingers, no extra limbs.

### Conferir antes de entregar
- [ ] Exatamente duas pessoas, de costas em três quartos, sem rosto identificável
- [ ] Continua claro que o técnico aponta para o cocho
- [ ] A mão que aponta tem cinco dedos
- [ ] Mesmo uniforme e mesma roupa do Ajuste 1
- [ ] Cocho, cerca, vaca, ipê e céu no lugar
- [ ] 800x600, nome `foto_recomendacao_ok.png`

---

## Ajuste 3: `foto_selfie.png`

### Como está
O técnico de bigode, de chapéu e camisa verde, faz uma selfie sorrindo dentro do carro, com a mão no volante. O rosto aparece inteiro e reconhecível.

### Como deve ficar
A **mesma cena**: interior do carro, volante, cinto de segurança, janelas com pasto e ipê. O defeito da foto continua sendo o mesmo: **é uma selfie dentro do carro, sozinho, e não prova a visita**. Mas o técnico fica **genérico**:

- **Óculos escuros grandes** cobrindo os olhos, chapéu de palha com a aba baixa, **sem bigode**, boca em uma curva simples. Rosto liso e simplificado.
- Camisa verde de manga dobrada, como no uniforme.
- Um braço estendido para fora do quadro, em direção à lente. **O celular não aparece.**
- A outra mão no volante, com cinco dedos, segurando de verdade.
- Nenhuma outra pessoa.

### Prompt de edição
> Edit the existing image. Keep the same car interior: steering wheel, seatbelt, side windows showing green pasture, a fence and a yellow ipe tree. Keep it a selfie of one man alone inside the car, one arm extended out of the frame toward the lens (the phone is not visible), the other hand gripping the steering wheel with five fingers. Make the man generic and not recognizable: large dark sunglasses covering his eyes, straw hat with the brim low, no mustache, no beard, no wrinkles, simplified smooth face with a simple small smile. He wears a green shirt with rolled sleeves. Exactly one person. No text, no logos. Physically coherent scene. Correct occlusion and object boundaries, nothing crossing or breaking out of frames, no merged objects, anatomically correct hands with five fingers, no extra limbs.

### Conferir antes de entregar
- [ ] Exatamente uma pessoa, de óculos escuros, sem bigode, sem traços marcantes
- [ ] Continua óbvio que é uma selfie dentro do carro
- [ ] O braço sai do quadro e o celular não aparece
- [ ] A mão no volante tem cinco dedos e segura de verdade
- [ ] 800x600, nome `foto_selfie.png`

---

## Ajuste 4: `foto_montagem.png`

### Como está
O técnico de bigode, de frente, recortado com contorno branco serrilhado e colado ao lado de uma vaca. O rosto é reconhecível.

### Como deve ficar
A **mesma cena e a mesma vaca**: estrada de terra, cerca, ipê, céu. O defeito continua o mesmo e **tem que ser entendido de relance**: um técnico **recortado e colado de forma péssima**. Mas agora o técnico aparece **de costas**, e portanto sem rosto:

- Contorno branco serrilhado em volta do técnico, como um recorte de tesoura mal feito.
- **Iluminação diferente** da do resto da cena: o técnico mais frio e chapado, o fundo quente.
- **Os pés não tocam o chão**: o técnico flutua um pouco acima da terra, sem sombra embaixo.
- Técnico de costas, uniforme completo: camisa verde, calça marrom escura, botina, chapéu de palha. Se a prancheta aparecer, mostra o verso.
- **Só esses defeitos.** A anatomia do técnico e a da vaca ficam corretas (cinco dedos, dois braços, duas pernas; vaca com quatro patas).

### Prompt de edição
> Edit the existing image. Keep the same background and the same cow: red dirt road, wooden fence, yellow ipe tree, blue sky. Redraw the technician seen from behind, so his face is not visible, as a badly pasted cutout next to the cow: a thick jagged white scissor-cut outline around his whole body, cooler and flatter lighting than the warm lit scene, and his feet hovering slightly above the ground with no contact shadow. He wears a green shirt with rolled sleeves, dark brown trousers, boots and a straw hat. Only these defects: the cutout outline, the mismatched lighting and the floating feet. Correct anatomy for the man and the cow (cow with four legs and one tail), five fingers on any visible hand, no extra limbs. Exactly one person and one cow. No text, no logos, no watermark.

### Conferir antes de entregar
- [ ] O técnico está de costas, sem rosto visível
- [ ] Contorno branco serrilhado, luz diferente e pés flutuando: os três defeitos aparecem de relance
- [ ] Nenhum outro defeito (anatomia certa, vaca com quatro patas)
- [ ] Mesmo uniforme dos outros ajustes
- [ ] 800x600, nome `foto_montagem.png`

---

## Depois dos ajustes

Diga ao usuário o que gerou, o que pulou e o que simplificou, e **pare**. O Claude vai conferir as 4 imagens lado a lado e verificar se a mesma foto funciona em relatórios de técnicos diferentes.
