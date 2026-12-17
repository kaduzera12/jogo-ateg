# Instruções para o Gemini: criar a arte do jogo ATeG Tycoon

Você (Gemini) vai gerar **todas as imagens** de um jogo de navegador. O código será feito depois por outro assistente (Claude), que vai carregar os arquivos **pelo nome e pelo caminho descritos aqui**. Nome ou pasta diferente quebra o jogo.

Você só faz a arte. **Não escreva código, não mude as regras e não invente arquivos fora da lista.**

---

## 1. O que é o jogo

Jogo de gestão e decisões, no navegador (PC), jogado em rede local. Cada jogador é um **coordenador de ATeG** (Assistência Técnica e Gerencial rural). O coordenador comanda supervisores, que comandam técnicos de campo, que visitam produtores rurais todo mês.

O jogador recebe cartas de decisão (aprovar um relatório suspeito, contratar, demitir, pegar um edital), cresce a regional, compete com os amigos, visita o escritório deles e pode fazer rebirth (ser promovido e recomeçar mais forte).

A **tela principal é o escritório** do coordenador, que evolui de uma salinha improvisada até um prédio impressionante. É inspirado no ritmo da Colheita Feliz e na progressão dos tycoons.

## 2. Direção de arte (vale para TODAS as imagens)

- **Estilo:** ilustração 2D isométrica, cartunesca, com humor. Formas arredondadas, contorno escuro fino, sombreado suave em 2 ou 3 tons. Sensação de jogo social de fazenda dos anos 2010, com acabamento atual.
- **Ambientação:** interior do Brasil, Mato Grosso do Sul. Terra avermelhada, pasto, ipês, tereré, chapéu, botina, caminhonete suja de barro, filtro de barro, ventilador.
- **Luz:** quente, vindo do canto superior esquerdo, igual em todas as imagens.
- **Câmera** (cenários e objetos): isométrica, cerca de 30°, mesmo ângulo sempre.
- **Humor:** está nas expressões e nos detalhes (impressora com fita crepe, pilha de papel torta). Nunca ofensivo, nunca ridicularizando o produtor rural.

### Paleta

| Uso | Cor |
|---|---|
| Verde principal | `#2E7D32` |
| Verde claro / pasto | `#8BC34A` |
| Terra vermelha | `#B5522B` |
| Amarelo ipê (destaques) | `#F6C445` |
| Creme (paredes, papel) | `#FFF4DC` |
| Azul céu | `#7EC8E3` |
| Contorno e sombras | `#3B2F2F` |

### Proibido

- **Nenhum texto, letra ou número dentro das imagens.** Placas, papéis e telas levam rabiscos ilegíveis. Os textos serão colocados pelo código.
- Nenhuma logomarca real (SENAR, CNA, marcas de carro, de máquina etc.).
- Nenhuma pessoa real nem rosto parecido com o de alguém real.
- Nenhuma marca d'água ou assinatura.
- Nada de fotorrealismo, 3D realista ou pixel art.

## 3. Regras técnicas

1. Formato **PNG**.
2. Nomes em minúsculas, sem acento, sem espaço, com `_`. Use **exatamente** o nome da lista.
3. Imagens marcadas **[recorte]**: um único elemento, inteiro, centralizado, com margem de ~8%, sobre **fundo magenta liso `#FF00FF`**, sem sombra no chão, sem degradê e sem nenhum magenta no próprio desenho. O fundo será removido depois por código. **Não desenhe xadrez de transparência.**
4. Imagens marcadas **[cena]**: preenchem o quadro todo, com fundo próprio.
5. Uma imagem por arquivo. Nada de folha com vários itens juntos.
6. Personagens da mesma categoria com mesmo enquadramento, mesma escala e mesma altura de olhos.

## 3.1 Coerência física: erros que NÃO podem acontecer

Já aconteceu neste projeto: um cachorro na tela de um celular **com as orelhas saindo para fora do aparelho**, e com o céu e o pasto de trás **continuando por dentro da tela**, como se o celular fosse uma moldura vazia. Previna esse tipo de erro em todas as imagens.

1. **O que está dentro de uma tela, foto, quadro, monitor ou telão fica 100% dentro dele.** Nada atravessa a borda: nem orelha, cabelo, chapéu, mão ou objeto. O que não cabe é cortado pela borda.
2. **O conteúdo de uma tela é uma imagem independente.** Ele não continua o cenário que está atrás do aparelho. Céu, horizonte, cercas e linhas de fora não se alinham com os de dentro.
3. **Telas são opacas.** Não se vê através de celular, tablet, monitor ou telão. Já em janelas se vê o lado de fora, mas só dentro do vão, sem nada vazar por cima da esquadria.
4. **Objetos sólidos não se atravessam nem se fundem.** Chapéu não entra na cabeça, alça não entra no ombro, roda não entra no chão.
5. **Mãos com 5 dedos**, segurando o objeto de verdade: dedos da frente por cima, dedos de trás escondidos. Nada flutuando.
6. **Contagens certas:** pessoas com 2 braços e 2 pernas, animais com 4 patas, veículos com as rodas corretas. Nenhum membro sobrando ou sem dono.
7. **Objetos inteiros e contínuos.** Uma cerca, corda ou cabo que passa por trás de algo reaparece do outro lado no lugar certo.
8. **Humor vem da situação, nunca de quebrar a física.** A exceção é o que a descrição pede de propósito (ex.: `foto_montagem.png` deve parecer mal recortada).

Acrescente ao fim de **todo** prompt:

> Physically coherent scene. Correct occlusion and object boundaries, nothing crossing or breaking out of frames or screens, no merged objects, anatomically correct hands with five fingers, no extra limbs.

E quando houver tela, foto, quadro ou monitor, acrescente também:

> The screen is opaque. Its content is a separate picture, fully contained and clipped by the screen bezel, not continuing the background behind the device.

**Antes de entregar cada imagem, olhe o resultado e confira os 8 itens.** Se algum falhar, gere de novo sem perguntar. Atenção redobrada em: `teste_carta`, `foto_de_uma_foto`, `foto_selfie`, `carta_benchmarking`, `carta_proposta_rival`, `supervisor_03`, `tecnico_antonio`, `coordenador_04`, `sede_4` e `historia_4`.

---

## 4. Onde salvar

Pasta raiz:

```
C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg\assets\
```

As subpastas já existem. Se você tem acesso aos arquivos (Gemini CLI ou similar), salve direto no caminho. **Se você só gera imagens no chat**, escreva antes de cada imagem o caminho completo com o nome do arquivo, para o usuário salvar, e **não diga que salvou**.

## 5. Ordem de trabalho

1. **Etapa 0:** gere só as 3 imagens de teste e **pare**. Espere o usuário aprovar o estilo.
2. Depois de aprovado, use essas 3 como **imagem de referência em todas as gerações seguintes**.
3. Faça uma seção por vez, na ordem, em lotes de até 6 imagens. Ao fim de cada seção, liste o que ficou pronto e o que falta.
4. Se uma imagem sair fora do estilo, com texto ou com fundo errado, refaça antes de seguir.

## 6. Prompt base

Comece **todo** prompt com este bloco e acrescente a descrição do item:

> 2D isometric cartoon game art, rounded shapes, thin dark brown outline (#3B2F2F), soft cel shading in 2-3 tones, warm light from top-left, countryside of Mato Grosso do Sul, Brazil, palette of greens, red earth, ipe yellow and cream, friendly and humorous, consistent with the reference images. No text, no letters, no numbers, no logos, no watermark.

Para itens **[recorte]**, termine com:

> Single subject, fully visible, centered, isolated on a flat solid #FF00FF magenta background, no ground shadow, no magenta on the subject.

---

## 6.1 Como montar o prompt de cada imagem

As descrições nas tabelas dizem **o que** desenhar. **Nunca mande a descrição sozinha para o gerador.** Monte o prompt nesta ordem:

1. Prompt base (seção 6)
2. **Sujeito:** quem ou o que, quantos são, aparência
3. **Pose e contato:** onde está cada mão, o que ela segura e como, onde os pés ou rodas apoiam
4. **Composição:** enquadramento, o que está na frente, no meio e no fundo, o que precisa aparecer inteiro
5. **Bloco do tipo de imagem** (abaixo)
6. **Cuidado específico do arquivo**, se ele estiver na tabela 6.2
7. Fecho de coerência física (seção 3.1), e o de telas se houver tela

Declare **quantidades exatas** ("exactly two people, one dog") e descreva **o que deve aparecer**, em vez de deixar implícito. Quanto menos o gerador tiver que decidir sozinho, menos ele erra.

### Bloco por tipo de imagem

**Personagem (bustos):**
> Exactly one person, bust from mid-torso up, front three-quarter view, head and any hat fully inside the frame with space above. Symmetrical eyes looking in the same direction, two ears at the same height, glasses resting on nose and ears, hat sitting on top of the head with a clear brim line. If hands are visible, five fingers each, actually gripping the held object, connected to a visible arm.

**Cenário de sede e interiores:**
> Isometric interior, all parallel lines following the same two isometric axes. Every piece of furniture rests on the floor, every small object rests on a surface, chairs fit under desks, cables connect to something. Doors and windows aligned with their walls. Consistent scale between people-sized objects. No duplicated or half-formed furniture.

**Fachada e marcador de mapa:**
> Single isometric building, fully visible from roof to base, walls vertical, roof covering all walls, doors at ground level, windows in regular rows, same isometric angle as the reference images. Nothing cropped by the frame.

**Veículo:**
> Single vehicle, fully visible, isometric three-quarter view, round wheels of equal size correctly seated in the wheel wells, symmetrical body, doors and windows aligned, mirrors attached. Any cargo is strapped down and rests on the vehicle.

**Ícone:**
> One single object, front view, bold simple silhouette readable at 48 px, few details, closed outline, no small floating parts, no background elements.

**Troféu e decoração:**
> One single object, fully visible, isometric view, stable on its own base, all parts attached to the main object, no floating elements.

**Cena com pessoas, animais ou ação:**
> Clear single focal action readable in one second. Each character fully separated from the others with no shared or merged limbs, feet planted on the ground, hands touching objects believably, characters looking at what they interact with. Animals with four legs and one tail. Background simple and less detailed than the foreground.

## 6.2 Cuidados específicos por arquivo

| Arquivo | Erro provável | Escreva no prompt |
|---|---|---|
| `tecnico_antonio` | gerador "corrige" o celular ou deforma a mão | celular com a câmera para baixo, segurado de propósito ao contrário, uma mão só |
| `supervisor_03` | mãos fundidas, celular flutuando | um celular em cada mão, mãos afastadas uma da outra |
| `coordenador_04` | conteúdo vazando do tablet | tablet mostrado por trás, tela não visível |
| `tecnico_keila` | drone flutuando ou fundido aos dedos | drone desligado, apoiado na palma aberta |
| `tecnico_joca` | leitão fundido ao braço | dois braços visíveis por baixo do leitão, leitão com 4 patas |
| `tecnico_ze_do_leite` | latão atravessando o ombro | latão apoiado sobre o ombro, uma mão na alça; brilho dourado fino, sem névoa sobre o fundo magenta |
| `tecnico_dona_neusa` | couve fundida ao corpo, aura manchando o fundo | couve presa entre braço e tronco; brilho dourado fino, sem névoa |
| `produtor_07` | braços trocados entre as duas pessoas | exatamente duas pessoas lado a lado, braços ao longo do próprio corpo |
| `produtor_08` | corpo pela metade | porteira opaca, só o chapéu e os olhos acima da tábua superior |
| `produtor_04` | cavalo deformado em um busto | sem cavalo, só a vaqueira de chapéu e colete de couro |
| `foto_produtor_ok` | braços fundidos | exatamente duas pessoas, pequeno espaço entre elas |
| `foto_dedo` | dedo com anatomia estranha | mancha rosada desfocada vinda de uma borda, sem unha nem mão definida |
| `foto_noite` | vaca aparecendo demais | fundo quase preto, exatamente dois pontos de luz lado a lado |
| `foto_selfie` | braço impossível | câmera frontal, um braço saindo do quadro em direção à lente, celular não aparece |
| `foto_de_uma_foto` | paisagem vazando do monitor | monitor opaco com moldura grossa, escritório em volta, foto cortada pela moldura |
| `foto_montagem` | gerador faz uma foto normal | contorno branco serrilhado em volta do técnico, iluminação diferente, pés sem tocar o chão. Só esses defeitos, anatomia correta |
| `carta_auditoria` | lupa distorcendo rostos | lupa segurada ao lado do corpo, lente sem ninguém atrás |
| `carta_edital` | emaranhado de mãos | exatamente três braços, cada um vindo de uma borda diferente, nenhum se toca |
| `carta_conflito` | duas caminhonetes ou membros trocados | uma caminhonete no centro, uma pessoa de cada lado |
| `carta_proposta_rival` | tela e mão deformadas | celular encostado na orelha, tela não visível |
| `carta_clima` | rodas fora do lugar | lama cobrindo a metade de baixo das rodas, carroceria inteira e alinhada |
| `carta_benchmarking` | gráfico com texto ou vazando do telão | telão opaco com 5 barras verdes simples, sem eixos nem rótulos |
| `carta_produtor_desistiu` | corrente atravessando a madeira | corrente dando a volta na porteira e no mourão, um cadeado |
| `carta_capacitacao` | rostos derretidos no fundo | no máximo 5 pessoas, todas grandes o bastante para ter rosto definido |
| `historia_2` | mãos e pastas fundidas | pilha apoiada na mesa, Marta entrega só a chave, com uma mão |
| `historia_3` | escada atravessando o teto | escada deitada sobre o bagageiro, presa com duas cordas |
| `historia_4` | prédio vazando por cima da janela | prédio visível só pelos vidros, esquadria inteira na frente |
| `sede_4` | gráfico vazando do telão | telão opaco, caminhonetes só dentro do vão das janelas |
| `sede_5` | helicóptero cortado pela esquadria de forma errada | helicóptero pousado lá fora, inteiro dentro de um único vidro |
| `lobby_cidade` | casas ocupando os lotes | 8 lotes de grama totalmente vazios, sem nada construído, do mesmo tamanho |
| `deco_aquario` | peixe saindo do vidro | peixe inteiro dentro da água, com folga até o vidro |
| `deco_fliperama` | texto ou cena vazando da tela | tela opaca com um trator simples desenhado, sem letras |
| `icone_alerta` | gerador escreve letras | balão vermelho com uma única barra e um ponto brancos |

## 6.3 Revisão obrigatória antes de entregar

Gere, **abra e olhe a imagem**, e responda para você mesmo:

1. Algo atravessa uma borda, tela ou moldura que não deveria?
2. O conteúdo de alguma tela continua o cenário de fora?
3. Todas as mãos têm 5 dedos e seguram o que deveriam?
4. Sobra ou falta algum braço, perna, pata ou roda?
5. Dois objetos ou personagens se fundiram?
6. Algo flutua sem motivo?
7. Apareceu letra, número, logo ou marca d'água?
8. O fundo está certo (magenta liso em [recorte], quadro cheio em [cena])?
9. O elemento principal está inteiro, sem corte acidental?
10. Parece do mesmo jogo que as imagens de referência?

Qualquer falha: **gere de novo dizendo qual foi o erro**. Após 3 tentativas ruins, simplifique a pose ou tire o objeto problemático e avise o usuário do que simplificou. **Não entregue uma imagem que você sabe que tem erro.**

Personagens que reaparecem (Marta, Valdir, Júnior) usam **o PNG já aprovado deles como referência**, para manter rosto e roupa.

---

## ETAPA 0: teste de estilo (3 imagens) → `assets/00_teste/`

| Arquivo | Tipo | Tamanho | Descrição |
|---|---|---|---|
| `teste_sede.png` | cena | 1920x1080 | Salinha emprestada no sindicato rural: uma mesa velha, ventilador, impressora com fita crepe, filtro de barro, pilha de papéis, janela mostrando pasto |
| `teste_valdir.png` | recorte | 1024x1024 | Técnico de campo, ~45 anos, bigode, chapéu, camisa verde, sorriso de quem acabou de inventar um relatório, prancheta na mão. Busto |
| `teste_carta.png` | cena | 1024x768 | Mão segurando um celular no campo. A tela opaca mostra a "foto da visita": só o rosto de um cachorro caramelo feliz, com orelhas inclusas e folga em volta, inteiro dentro da tela, sobre um fundo próprio (parede de madeira), diferente do pasto atrás do celular |

**PARE AQUI e espere a aprovação.**

---

## SEÇÃO 1: sedes (5) → `assets/01_sedes/`
Tipo **cena**, 1920x1080. É o fundo da tela principal. Mesmo ângulo em todas, para parecer o mesmo lugar evoluindo. Deixar os ~20% da direita com menos detalhes (ali entra o painel do jogo).

| Arquivo | Descrição |
|---|---|
| `sede_1.png` | Salinha emprestada no sindicato: 1 mesa, ventilador, impressora com fita crepe, filtro de barro |
| `sede_2.png` | Sala própria: 4 mesas, ar-condicionado de janela, mural com mapa, garrafa de café |
| `sede_3.png` | Andar inteiro: baias, sala de reunião de vidro, computadores, plantas |
| `sede_4.png` | Prédio próprio, interior amplo: mezanino, telão com gráficos, caminhonetes visíveis pela janela |
| `sede_5.png` | Sede lendária: pé-direito duplo, parede de troféus, estátua dourada de uma vaca, vista panorâmica, helicóptero lá fora |

## SEÇÃO 2: personagens (30) → `assets/02_personagens/`
Tipo **recorte**, 1024x1024, busto, de frente em leve 3/4. Homens e mulheres, idades, tons de pele e tipos físicos variados, incluindo pessoas indígenas, negras, brancas e de ascendência asiática.

### `coordenadores/` (avatares que o jogador escolhe)
| Arquivo | Descrição |
|---|---|
| `coordenador_01.png` | Homem jovem, camisa social verde, confiante |
| `coordenador_02.png` | Mulher de 40 anos, óculos, crachá, determinada |
| `coordenador_03.png` | Homem negro de 50 anos, barba grisalha, sereno |
| `coordenador_04.png` | Mulher jovem de ascendência asiática, tablet na mão |
| `coordenador_05.png` | Homem indígena de 35 anos, colete de campo, sorridente |
| `coordenador_06.png` | Mulher negra de 30 anos, cabelo cacheado, garrafa de tereré |

### `supervisores/`
| Arquivo | Descrição |
|---|---|
| `supervisor_marta.png` | Marta, a tutora do jogo. ~55 anos, óculos com cordinha, caderno na mão, paciente e esperta. É a personagem que mais aparece |
| `supervisor_02.png` | Homem alto, sério, braços cruzados |
| `supervisor_03.png` | Mulher jovem, energética, dois celulares |
| `supervisor_04.png` | Homem gordinho, bonachão, xícara de café |

### `tecnicos/`
| Arquivo | Descrição |
|---|---|
| `tecnico_valdir.png` | O do teste aprovado: bigode, chapéu, sorriso suspeito |
| `tecnico_cleide.png` | Impecável, coque, prancheta perfeitamente organizada |
| `tecnico_junior.png` | Recém-formado, assustado, mochila grande demais |
| `tecnico_antonio.png` | Seu Antônio, idoso, querido por todos, celular segurado de cabeça para baixo |
| `tecnico_bia.png` | Veterinária, macacão, luva longa, animada |
| `tecnico_tiao.png` | Queimado de sol, botina enlameada, sempre cansado |
| `tecnico_keila.png` | Agrônoma, drone na mão, fã de tecnologia |
| `tecnico_joca.png` | Zootecnista grandalhão, gentil, com um leitão no colo |
| `tecnico_luana.png` | Jovem indígena, muda de planta na mão, concentrada |
| `tecnico_edson.png` | Ambicioso, óculos escuros, cara de quem vai aceitar proposta do concorrente |
| `tecnico_ze_do_leite.png` | Lendário: aura dourada contida no contorno, latão de leite no ombro, heroico |
| `tecnico_dona_neusa.png` | Lendária: aura dourada contida no contorno, senhora baixinha de olhar de quem já viu tudo, couve gigante debaixo do braço |

### `produtores/`
| Arquivo | Descrição |
|---|---|
| `produtor_01.png` | Pecuarista de leite, homem, chapéu de palha |
| `produtor_02.png` | Pecuarista de leite, mulher, avental e botas |
| `produtor_03.png` | Pecuarista de corte, homem idoso, cara desconfiada |
| `produtor_04.png` | Pecuarista de corte, mulher, chapéu e colete de couro de vaqueira |
| `produtor_05.png` | Horticultora, caixa de tomates |
| `produtor_06.png` | Horticultor jovem, pé de alface na mão |
| `produtor_07.png` | Casal de produtores, orgulhosos (os dois no mesmo busto) |
| `produtor_08.png` | Produtor que nunca está em casa: só o chapéu espiando por trás de uma porteira |

## SEÇÃO 3: veículos (4) → `assets/03_veiculos/`
Tipo **recorte**, 1024x1024, isométrico, sem marca.

| Arquivo | Descrição |
|---|---|
| `veiculo_1.png` | Hatch velho com escada amarrada no teto |
| `veiculo_2.png` | Moto de trilha cheia de barro |
| `veiculo_3.png` | Caminhonete média, usada e honesta |
| `veiculo_4.png` | Caminhonete grande, nova, brilhando, adesivo verde liso |

## SEÇÃO 4: fotos dos relatórios (10) → `assets/04_fotos_relatorio/`
Tipo **cena**, 800x600. São as "fotos" que o técnico anexa e o jogador avalia. **O problema de cada uma precisa ser entendido de relance.**

| Arquivo | Descrição |
|---|---|
| `foto_produtor_ok.png` | Técnico e produtor lado a lado, sorrindo, em frente ao curral |
| `foto_recomendacao_ok.png` | Técnico apontando para um cocho recém-arrumado, produtor observando |
| `foto_horta_ok.png` | Técnico mostrando irrigação nova a uma produtora na horta |
| `foto_cachorro.png` | Só um cachorro caramelo feliz, bem de perto |
| `foto_dedo.png` | Um dedo cobrindo 80% da lente |
| `foto_noite.png` | Escuridão total, dois olhos de vaca brilhando |
| `foto_selfie.png` | Selfie do técnico sozinho dentro do carro |
| `foto_borrada.png` | Tudo tremido, impossível saber o que é |
| `foto_de_uma_foto.png` | Alguém fotografando uma foto de fazenda na tela de um computador |
| `foto_montagem.png` | Técnico recortado e colado de forma péssima ao lado de uma vaca |

## SEÇÃO 5: ilustrações das cartas de decisão (12) → `assets/05_cartas/`
Tipo **cena**, 1024x768.

| Arquivo | Descrição |
|---|---|
| `carta_relatorio.png` | Pilha de relatórios na mesa com um carimbo ao lado |
| `carta_auditoria.png` | Auditora entrando na sala com uma lupa enorme, todos congelados |
| `carta_contratacao.png` | Candidato entregando currículo, nervoso |
| `carta_demissao.png` | Técnico saindo com uma caixa de pertences |
| `carta_capacitacao.png` | Sala de treinamento, técnicos sentados, um dormindo |
| `carta_edital.png` | Envelope dourado chegando à mesa, mãos de vários concorrentes avançando |
| `carta_proposta_rival.png` | Técnico ao telefone olhando para os lados, desconfiado |
| `carta_conflito.png` | Dois técnicos discutindo por causa da mesma caminhonete |
| `carta_verba.png` | Cofrinho de porco em cima da mesa ao lado de uma calculadora |
| `carta_clima.png` | Caminhonete atolada até a porta numa estrada de terra, chuva |
| `carta_produtor_desistiu.png` | Porteira fechada com corrente, técnico parado do lado de fora |
| `carta_benchmarking.png` | Produtores reunidos num galpão diante de um telão com gráfico de barras |

## SEÇÃO 6: ícones (20) → `assets/06_icones/`
Tipo **recorte**, 512x512. Simples e legíveis mesmo em 48 px. Sem isometria, de frente.

| Arquivo | Descrição |
|---|---|
| `icone_verba.png` | Saco de moedas |
| `icone_produtores.png` | Chapéu de palha |
| `icone_qualidade.png` | Selo com visto verde |
| `icone_moral.png` | Coração sorridente |
| `icone_aprovar.png` | Carimbo verde |
| `icone_investigar.png` | Lupa |
| `icone_glosar.png` | Tesoura vermelha |
| `icone_devolver.png` | Seta curva de retorno amarela |
| `icone_denunciar.png` | Megafone |
| `icone_visitar.png` | Porteira aberta |
| `icone_ranking.png` | Pódio |
| `icone_caderno.png` | Caderno de capa verde |
| `icone_rebirth.png` | Broto saindo de uma moeda dourada |
| `icone_supervisor.png` | Prancheta com estrela |
| `icone_tecnico.png` | Botina |
| `icone_cadeia_leite.png` | Latão de leite |
| `icone_cadeia_corte.png` | Cabeça de boi simpática |
| `icone_cadeia_horta.png` | Cesta de verduras |
| `icone_alerta.png` | Exclamação em balão vermelho (só o sinal, sem letras) |
| `icone_logo.png` | Emblema do jogo: chapéu de palha sobre uma prancheta com um ramo verde |

## SEÇÃO 7: mapa (5) → `assets/07_mapa/`

| Arquivo | Tipo | Tamanho | Descrição |
|---|---|---|---|
| `mapa_regiao.png` | cena | 1920x1080 | Região rural fictícia vista de cima em isométrico: estradas de terra, rios, pastos, 5 ou 6 cidadezinhas. Não copiar mapa real |
| `marcador_leite.png` | recorte | 512x512 | Sítio pequeno com vaca leiteira |
| `marcador_corte.png` | recorte | 512x512 | Curral com boi |
| `marcador_horta.png` | recorte | 512x512 | Canteiros com estufa pequena |
| `marcador_sede.png` | recorte | 512x512 | Casinha verde com bandeira amarela |

## SEÇÃO 8: troféus (8) → `assets/08_trofeus/`
Tipo **recorte**, 512x512, isométrico.

| Arquivo | Descrição |
|---|---|
| `trofeu_primeira_turma.png` | Troféu de bronze com um broto |
| `trofeu_sem_glosa.png` | Carimbo dourado num pedestal |
| `trofeu_regional_modelo.png` | Taça de prata com folhas |
| `trofeu_melhor_do_mes.png` | Taça dourada com chapéu de palha |
| `trofeu_cacador_de_fraude.png` | Lupa dourada num pedestal |
| `trofeu_aprovou_o_cachorro.png` | Estatueta de um cachorro caramelo (troféu da vergonha) |
| `trofeu_promocao.png` | Botina dourada |
| `trofeu_lenda_ateg.png` | Vaca de cristal com coroa |

## SEÇÃO 9: decoração da sede (10) → `assets/09_decoracao/`
Tipo **recorte**, 512x512, isométrico. O jogador compra e coloca no escritório.

| Arquivo | Descrição |
|---|---|
| `deco_cafeteira.png` | Cafeteira com garrafa térmica |
| `deco_terere.png` | Conjunto de tereré: guampa e garrafa |
| `deco_samambaia.png` | Samambaia exagerada |
| `deco_ipe.png` | Ipê amarelo em vaso |
| `deco_ventilador.png` | Ventilador de coluna |
| `deco_poltrona.png` | Poltrona de couro |
| `deco_berrante.png` | Berrante em suporte |
| `deco_aquario.png` | Aquário com um pintado |
| `deco_galinha.png` | Uma galinha que ninguém sabe como entrou |
| `deco_fliperama.png` | Fliperama com tema de trator |

## SEÇÃO 10: entrada, história e lobby (11) → `assets/10_entrada/`

| Arquivo | Tipo | Tamanho | Descrição |
|---|---|---|---|
| `tela_inicial.png` | cena | 1920x1080 | Capa do jogo: estrada de terra ao amanhecer, ipê amarelo, caminhonete indo em direção às fazendas. Centro superior mais limpo (ali entra o título, por código) |
| `historia_1.png` | cena | 1920x1080 | Visão em primeira pessoa (o jogador recém-chegado) diante da porta caindo aos pedaços de uma salinha no sindicato rural, com a maleta no chão em primeiro plano. **Nenhuma pessoa aparece**: o jogador escolhe o avatar, então o coordenador nunca é desenhado |
| `historia_2.png` | cena | 1920x1080 | Marta (mesma personagem de `supervisor_marta.png`) entregando uma chave com uma mão, em direção à câmera, ao lado de uma pilha enorme de pastas apoiada na mesa. Visão em primeira pessoa: **o coordenador nunca aparece** (nem costas, nem mãos), porque o jogador escolhe o avatar |
| `historia_3.png` | cena | 1920x1080 | Dois técnicos, Valdir e Júnior, posando ao lado de um hatch velho com escada no teto. Essa é a equipe inteira |
| `historia_4.png` | cena | 1920x1080 | Vista de uma janela: ao longe, do outro lado da cidade, o prédio espelhado e imponente de uma regional concorrente |
| `lobby_cidade.png` | cena | 1920x1080 | Cidadezinha do interior em isométrico, praça central com ruas e **vários lotes vazios bem definidos** em volta. As sedes dos jogadores serão colocadas nesses lotes por código |
| `fachada_1.png` | recorte | 768x768 | Exterior isométrico: casinha do sindicato, simples, telhado torto |
| `fachada_2.png` | recorte | 768x768 | Exterior isométrico: casa comercial térrea, pintada, ar-condicionado na janela |
| `fachada_3.png` | recorte | 768x768 | Exterior isométrico: sobrado de dois andares com caminhonete na frente |
| `fachada_4.png` | recorte | 768x768 | Exterior isométrico: prédio de quatro andares com vidro verde |
| `fachada_5.png` | recorte | 768x768 | Exterior isométrico: prédio espelhado com heliponto e estátua dourada de vaca na entrada |

---

## 7. Checklist final

- [ ] 3 imagens de teste aprovadas
- [ ] Seção 1: 5 sedes
- [ ] Seção 2: 30 personagens (6 coordenadores, 4 supervisores, 12 técnicos, 8 produtores)
- [ ] Seção 3: 4 veículos
- [ ] Seção 4: 10 fotos de relatório
- [ ] Seção 5: 12 cartas
- [ ] Seção 6: 20 ícones
- [ ] Seção 7: 5 itens de mapa
- [ ] Seção 8: 8 troféus
- [ ] Seção 9: 10 itens de decoração
- [ ] Seção 10: 11 imagens de entrada, história e lobby
- [ ] **Total: 115 imagens** (fora as 3 de teste)
- [ ] Nenhuma com texto, logo real ou marca d'água
- [ ] Todos os nomes e pastas idênticos aos deste documento
