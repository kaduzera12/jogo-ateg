# ATeG Tycoon

Jogo de navegador, em rede local, em que cada jogador é um **coordenador de ATeG** (Assistência Técnica e Gerencial rural). Você comanda supervisores e técnicos de campo, decide sobre relatórios de visita (aprovar, devolver ou investigar), contrata, cresce a regional, compete com os amigos e pode ser promovido (rebirth).

Sessões curtas, baseadas em decisões, com humor. A tela principal é o escritório do coordenador, que evolui de uma salinha improvisada até um prédio.

> Projeto de fã/estudo. Não é produto oficial de nenhuma instituição e as imagens não usam logomarcas reais.

---

## Como rodar

1. Instale o **Python 3** (https://www.python.org/downloads/). Na instalação, marque **"Add python.exe to PATH"**. Não precisa de nenhuma biblioteca: o servidor usa só a biblioteca padrão.
2. Dois cliques em `jogo\JOGAR.bat`. O jogo abre em `http://localhost:3000`. Deixe a janela preta aberta enquanto joga.
   - Se o `.bat` não abrir: dentro da pasta `jogo`, rode `python servidor.py`.
3. **Outros PCs na mesma rede** entram pelo endereço que aparece na janela preta. Se o Windows perguntar do firewall, permita em rede privada.

Cada jogador cria a conta com nome + PIN de 4 números. O save de todos fica em `jogo/dados/save.json`, criado na primeira partida (não vai pro git).

### Configuração (`jogo/config.json`)

| Chave | O que faz |
|---|---|
| `minutos_por_mes` | `0` = tempo liberado (fecha o mês quando quiser). `1440` = 1 mês do jogo por dia real. |
| `meses_acumulaveis` | Quantos meses o jogador pode acumular sem jogar, quando o tempo está limitado. |

Variáveis de ambiente opcionais: `ATEG_PORTA` (padrão 3000), `ATEG_HOST` (padrão 0.0.0.0), `ATEG_DADOS` (pasta do save).

---

## Estrutura

```
jogo-ateg/
├── jogo/
│   ├── JOGAR.bat          abre o servidor e o navegador
│   ├── servidor.py        servidor HTTP + API, contas, save, ações entre jogadores
│   ├── regras.py          TODAS as regras e números do jogo (não sabe nada de rede nem de tela)
│   ├── config.json        ritmo do tempo
│   └── web/index.html     a tela inteira (HTML + CSS + JS num arquivo só)
├── assets/                imagens, carregadas pelo nome; salvou com o nome certo, é só dar F5
├── prototipo.html         protótipo antigo de 6 meses (só referência)
├── docs/DESIGN.md         decisões de design, mecânicas e as regras reais que o jogo ensina
├── CHANGELOG.md           o que mudou, por data
├── PROGRESSO.md           ONDE PARAMOS: status das imagens, testes pendentes, melhorias
├── CONTINUAR_EM_CASA.md   guia de retomada em outro PC
├── INSTRUCOES_GEMINI.md   bíblia da arte: estilo, regras e descrição das 115 imagens
├── INICIO_COMPLETO_GEMINI.md  fila ATUAL de geração de imagens (Lotes 0 a 11)
├── AJUSTES_GEMINI.md      correções de imagem já feitas (formato erro + solução)
├── PROGRESSO_ARTE.md      relatório do Gemini de 16/12 (desatualizado, ver abaixo)
└── PRIORIDADE_GEMINI.md   fila antiga, SUBSTITUÍDA pelo INICIO_COMPLETO_GEMINI.md
```

**Qual arquivo vale quando dois discordam:** `PROGRESSO.md` é a fonte do status (103 de 115 imagens prontas e aprovadas em 17/12).

---

## Como o projeto é tocado

### Código
Mexer nas regras e nos números → `jogo/regras.py`. Mexer na tela → `jogo/web/index.html`. Nova rota da API → `servidor.py` (função `api`).

### Arte
1. As imagens são geradas no **Gemini**, seguindo `INSTRUCOES_GEMINI.md` e a fila do `INICIO_COMPLETO_GEMINI.md`, um lote por vez.
2. O **Claude** confere em lotes (2 ou 3 de uma vez). O **Lote 3 (fotos de fraude)** deve ser conferido assim que sair, porque erro ali quebra a mecânica.
3. Problema numa imagem vai pro `AJUSTES_GEMINI.md` sempre com **o erro e a solução**.
4. Imagens de recorte vêm com **fundo magenta `#FF00FF` de propósito**: o jogo remove por filtro na tela.

Os `.md` do Gemini têm o caminho do PC do trabalho (`C:\Users\carlos.reis\Documents\CARLOS EDUARDO\jogo-ateg`). Em outro PC, diga ao Gemini para trocar pelo caminho local (texto pronto no `CONTINUAR_EM_CASA.md`).

### Colaboração (GitHub)
Contribuições entram por **fork + Pull Request**, revisado e aprovado pelo dono do repositório. A branch `main` é protegida. O PR já abre com um modelo para preencher (o que mudou, por que, como testar), e toda mudança ganha uma linha no `CHANGELOG.md`.

**Uma vez só:**
1. No GitHub, clique em **Fork** (canto superior direito) para criar sua cópia.
2. Clone o seu fork e ligue ao repositório original:
   ```
   git clone https://github.com/SEU_USUARIO/jogo-ateg.git
   cd jogo-ateg
   git remote add upstream https://github.com/kaduzera12/jogo-ateg.git
   ```

**A cada mudança:**
```
git checkout main
git pull upstream main                # pega o que já entrou no original
git push origin main                  # deixa seu fork em dia
git checkout -b minha-mudanca         # trabalha numa branch
# ...edita...
git add .
git commit -m "descreve a mudança"
git push -u origin minha-mudanca      # vai pro SEU fork
```
Depois, no GitHub, clique em **Compare & pull request** para mandar ao repositório original. Se o dono pedir alterações, faça na mesma branch e dê `git push` de novo: o PR atualiza sozinho.

Como quase tudo está em `regras.py` e `index.html`, avise antes de uma mudança grande nesses dois para evitar conflito.

---

## Para assistentes de IA (Claude, Gemini etc.)

- Leia este README, o `docs/DESIGN.md` e o `PROGRESSO.md` antes de mexer em qualquer coisa. As decisões do DESIGN já foram tomadas: **não pergunte de novo**.
- **Nunca apague arquivo** sem autorização explícita e específica no momento, listando antes o que seria removido. Imagem existente em `assets/` nunca é sobrescrita.
- Em tarefas longas, trabalhe sem pedir confirmação a cada micro passo. Reporte quando terminar um bloco, quando algo falhar ou quando precisar de decisão.
- Imagens: o Gemini gera, o Claude revisa. Ajuste vai no `AJUSTES_GEMINI.md` com erro + solução.
