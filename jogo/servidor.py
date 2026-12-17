# -*- coding: utf-8 -*-
"""Servidor do ATeG Tycoon para rede local. Só biblioteca padrão do Python."""
import hashlib
import hmac
import json
import mimetypes
import os
import secrets
import shutil
import socket
import sys
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlparse

import regras as R

AQUI = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.realpath(os.path.join(AQUI, "..", "assets"))
WEB = os.path.join(AQUI, "web", "index.html")
DADOS = os.environ.get("ATEG_DADOS") or os.path.join(AQUI, "dados")
SAVE = os.path.join(DADOS, "save.json")
CONFIG = os.path.join(AQUI, "config.json")
PORTA = int(os.environ.get("ATEG_PORTA", "3000"))
HOST = os.environ.get("ATEG_HOST", "0.0.0.0")

trava = threading.Lock()
mundo = {"jogadores": {}}
sessoes = {}


def config():
    padrao = {"minutos_por_mes": 0, "meses_acumulaveis": 7}
    try:
        with open(CONFIG, encoding="utf-8") as f:
            padrao.update(json.load(f))
    except (OSError, ValueError):
        pass
    return padrao


def carregar():
    global mundo
    if os.path.exists(SAVE):
        with open(SAVE, encoding="utf-8") as f:      # save corrompido: melhor parar do que começar vazio
            mundo = json.load(f)


def salvar():
    os.makedirs(DADOS, exist_ok=True)
    with open(SAVE + ".tmp", "w", encoding="utf-8") as f:
        json.dump(mundo, f, ensure_ascii=False)
    os.replace(SAVE + ".tmp", SAVE)
    backup_diario()


def backup_diario():
    """Uma cópia do save por dia em dados/backup/, guardando as 14 mais recentes."""
    try:
        pasta = os.path.join(DADOS, "backup")
        os.makedirs(pasta, exist_ok=True)
        alvo = os.path.join(pasta, "save_%s.json" % time.strftime("%Y-%m-%d"))
        if not os.path.exists(alvo):
            shutil.copyfile(SAVE, alvo)
        antigos = sorted(f for f in os.listdir(pasta) if f.startswith("save_") and f.endswith(".json"))[:-14]
        for f in antigos:
            os.remove(os.path.join(pasta, f))
    except OSError:
        pass                          # backup nunca pode derrubar o jogo


def hash_pin(pin, sal):
    return hashlib.pbkdf2_hmac("sha256", pin.encode(), bytes.fromhex(sal), 120000).hex()


def atualizar_relogio(j):
    c = config()
    agora = time.time()
    if c["minutos_por_mes"] > 0:
        j["creditos"] = min(c["meses_acumulaveis"], j["creditos"] + (agora - j["relogio"]) / (c["minutos_por_mes"] * 60))
    j["relogio"] = agora


def online(chave):
    return any(s["j"] == chave and time.time() - s["visto"] < 40 for s in sessoes.values())


def crescimento_30d(j):
    corte = time.time() - 30 * 86400
    return sum(n for t, n in j["historico"] if t >= corte)


def resumo(chave, j):
    return {"id": chave, "nome": j["nome"], "regional": j["regional"], "avatar": j["avatar"],
            "titulo": R.VIDAS[j["vida"]]["titulo"], "produtores": R.produtores(j), "tecnicos": R.n_tec(j),
            "qual": j["qual"], "formados": j["formados"], "mes30": crescimento_30d(j),
            "sede": R.nivel_sede(j), "online": online(chave)}


def carta_publica(c):
    if not c:
        return None
    p = {k: c[k] for k in ("id", "titulo", "html", "arte", "quem", "tecnico", "produtor", "fotos", "aula", "relatorio") if k in c}
    p["ops"] = [{"icone": o["icone"], "t": o["t"], "s": o["s"]} for o in c["ops"]]
    return p


def estado(chave):
    j = mundo["jogadores"][chave]
    atualizar_relogio(j)
    c = config()
    e = resumo(chave, j)
    e.update(verba=j["verba"], moral=j["moral"], mes=j["mes"], sups=j["sups"], vida=j["vida"],
             fase=R.fase(j), teto=R.teto_tecnicos(j), teto_vida=R.VIDAS[j["vida"]]["teto"],
             techs=[{"id": t, "nome": R.TECNICOS[t], "perfil": R.TRACOS.get(t, (0, None, ""))[2]} for t in j["techs"]],
             anonimos=j["anonimos"], invest_restam=max(0, R.LIMITE_INVEST - j.get("invest", 0)),
             turmas=j["turmas"], veiculo=j["veiculo"], deco=j["deco"], trofeus=j["trofeus"],
             caderno=[{"titulo": x[2], "texto": x[3]} for x in R.CONCEITOS if x[0] in j["caderno"]],
             pendentes=len(j["fila"]), carta=carta_publica(j["fila"][0] if j["fila"] else None),
             noticias=j["noticias"], postits=j["postits"],
             creditos=int(j["creditos"]), minutos_por_mes=c["minutos_por_mes"],
             proximo_min=int((1 - j["creditos"] % 1) * c["minutos_por_mes"]) + 1 if c["minutos_por_mes"] else 0,
             custos={"tecnico": R.CUSTO_TEC, "supervisor": R.CUSTO_SUP * (j["sups"] + 1)},
             veiculos=R.VEICULOS,
             loja=[{"id": k, "nome": v[0], "preco": v[1]} for k, v in R.DECORACAO.items()],
             lista_trofeus=[{"id": k, "nome": v[0], "como": v[1]} for k, v in R.TROFEUS.items()],
             lendarios=[{"id": k, "nome": R.TECNICOS[k], "preco": p,
                         "dono": next((o["regional"] for o in mundo["jogadores"].values() if k in o["techs"]), None)}
                        for k, p in R.LENDARIOS.items()])
    return e


def limite(j, chave_acao):
    dia = time.strftime("%Y-%m-%d")
    j["acoes"] = {k: v for k, v in j["acoes"].items() if v == dia}
    if j["acoes"].get(chave_acao) == dia:
        raise ValueError("Você já fez isso hoje. Amanhã pode de novo.")
    return dia


def acao_social(eu_id, eu, d):
    alvo_id = str(d.get("alvo", ""))
    alvo = mundo["jogadores"].get(alvo_id)
    if not alvo or alvo_id == eu_id:
        raise ValueError("Jogador não encontrado.")
    tipo = d.get("tipo")
    if tipo == "postit":
        texto = str(d.get("texto", "")).strip()[:140]
        if not texto:
            raise ValueError("Escreva alguma coisa no post-it.")
        alvo["postits"] = ([{"de": eu["nome"], "texto": texto}] + alvo["postits"])[:12]
        return "Post-it colado na mesa."
    if tipo == "ajudar":
        dia = limite(eu, "ajudar:" + alvo_id)
        if eu["verba"] < 1000:
            raise ValueError("Ajudar custa 1.000 de verba.")
        eu["verba"] -= 1000
        R.aplicar(alvo, {"qual": 6, "moral": 8})
        eu["acoes"]["ajudar:" + alvo_id] = dia
        alvo["noticias"].append("🤝 A %s te emprestou um técnico. Qualidade +6, moral +8." % esc(eu["regional"]))
        return "Você mandou uma força pra %s." % alvo["regional"]
    if tipo == "denunciar":
        dia = limite(eu, "denunciar:" + alvo_id)
        podres = [b for b in alvo["bombas"] if b.get("relatorio")]
        eu["acoes"]["denunciar:" + alvo_id] = dia
        if podres:
            alvo["bombas"] = [b for b in alvo["bombas"] if not b.get("relatorio")]
            for b in podres[:8]:
                R.aplicar(alvo, {"verba": int(b["ef"]["verba"] * 1.3), "qual": b["ef"].get("qual", 0) // 2})
            alvo["noticias"].append("📢 <b>A %s te denunciou.</b> A auditoria achou %d relatório(s) irregular(es) que você aprovou." % (esc(eu["regional"]), len(podres)))
            premio = R.din(eu, 4000)
            eu["verba"] += premio
            R.trofeu(eu, "cacador_de_fraude")
            return "Você tinha razão: %d relatório(s) irregular(es). Recompensa de %d." % (len(podres), premio)
        multa = R.din(eu, 2500)
        eu["verba"] -= multa
        alvo["noticias"].append("📢 A %s te denunciou e não acharam nada. kkk" % esc(eu["regional"]))
        return "Auditaram e estava tudo limpo. Denúncia vazia: -%d." % multa
    if tipo == "assediar":
        dia = limite(eu, "assediar")
        if R.n_tec(alvo) <= 2:
            raise ValueError("Essa regional é pequena demais pra perder técnico. Deixa crescer.")
        if R.n_tec(eu) >= R.teto_tecnicos(eu):
            raise ValueError("Você não tem vaga pra mais um técnico.")
        if eu["verba"] < 8000:
            raise ValueError("Fazer uma proposta custa 8.000.")
        if any(c.get("de") for c in alvo["fila"] + alvo["extras"]):
            raise ValueError("Essa regional já está respondendo a uma proposta.")
        tid = next((t for t in alvo["techs"] if t not in R.LENDARIOS), None)
        nome = R.TECNICOS[tid] if tid else "Um técnico"
        eu["verba"] -= 8000
        eu["acoes"]["assediar"] = dia
        cobrir = R.din(alvo, 5000)
        c = R.carta("Proposta da " + esc(eu["regional"]),
                    "<p><i>“Chefe, a %s me chamou pra trabalhar lá.”</i></p><p>%s espera sua resposta. Se sair, a turma dele fica sem atendimento.</p>" % (esc(eu["regional"]), nome),
                    [R.op("verba", "Cobrir a proposta", "custa %d" % cobrir, "Ficou. E descobriu quanto vale.", {"verba": -cobrir, "moral": 6}),
                     R.op("moral", "“Vai com Deus”", "perde o técnico e a turma", "Foi.", {"moral": -8},
                          contraproposta={"tid": tid, "para": eu_id})],
                    arte="proposta_rival", de=eu_id)
        alvo["extras"].append(c)
        alvo["fila"].append(c)
        return "Proposta feita pra %s. Agora depende de como a %s responde." % (nome, alvo["regional"])
    raise ValueError("Ação desconhecida.")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def api(rota, d):
    if rota in ("criar", "entrar"):
        nome = " ".join(str(d.get("nome", "")).split())[:20]
        pin = str(d.get("pin", ""))
        chave = nome.casefold()
        if not nome or any(x in nome for x in "<>&\""):
            raise ValueError("Escolha um nome sem símbolos.")
        if len(pin) != 4 or not pin.isdigit():
            raise ValueError("O PIN são 4 números.")
        js = mundo["jogadores"]
        if rota == "criar":
            if chave in js:
                raise ValueError("Já existe alguém com esse nome. Se é você, use Entrar.")
            regional = " ".join(str(d.get("regional", "")).split())[:30] or ("Regional de " + nome)
            if any(x in regional for x in "<>&\""):
                raise ValueError("O nome da regional não pode ter símbolos.")
            av = d.get("avatar") if d.get("avatar") in ["%02d" % i for i in range(1, 7)] else "01"
            j = R.novo_jogador(nome, regional, av)
            j["sal"] = secrets.token_hex(16)
            j["pin"] = hash_pin(pin, j["sal"])
            js[chave] = j
            salvar()
        elif chave not in js or not hmac.compare_digest(js[chave]["pin"], hash_pin(pin, js[chave]["sal"])):
            time.sleep(0.8)
            raise ValueError("Nome ou PIN incorreto.")
        token = secrets.token_urlsafe(24)
        sessoes[token] = {"j": chave, "visto": time.time()}
        return {"token": token, "estado": estado(chave)}

    s = sessoes.get(str(d.get("token", "")))
    if not s or s["j"] not in mundo["jogadores"]:
        raise PermissionError("Sessão expirada. Entre de novo.")
    s["visto"] = time.time()
    eu_id = s["j"]
    j = mundo["jogadores"][eu_id]
    out = {}
    if rota == "sair":
        sessoes.pop(str(d.get("token", "")), None)
        return {}
    if rota == "estado":
        return {"estado": estado(eu_id)}
    elif rota == "cidade":
        todos = [resumo(k, o) for k, o in mundo["jogadores"].items()]
        lider = max(todos, key=lambda x: x["mes30"])
        if len(todos) > 1 and lider["id"] == eu_id and lider["mes30"] > 0:
            R.trofeu(j, "melhor_do_mes")
            salvar()
        return {"jogadores": todos}
    elif rota == "visitar":
        alvo = mundo["jogadores"].get(str(d.get("alvo", "")))
        if not alvo:
            raise ValueError("Jogador não encontrado.")
        v = resumo(str(d["alvo"]), alvo)
        v.update(deco=alvo["deco"], trofeus=alvo["trofeus"], techs=[{"id": t, "nome": R.TECNICOS[t]} for t in alvo["techs"]])
        return {"visita": v}
    elif rota == "decidir":
        indice = int(d.get("opcao", -1))
        roubo = None
        if j["fila"] and 0 <= indice < len(j["fila"][0]["ops"]):
            roubo = j["fila"][0]["ops"][indice].get("contraproposta")
        antes = R.n_tec(j)
        out["resultado"] = R.decidir(j, str(d.get("carta")), indice)
        ladrao = mundo["jogadores"].get(roubo["para"]) if roubo else None
        if ladrao and R.n_tec(j) < antes:
            tid = roubo.get("tid")
            R.ganhar_tecnico(ladrao, tid if tid not in ladrao["techs"] else None)
            ladrao["turmas"].append({"cadeia": "leite", "mes": 1})
            ladrao["noticias"].append("😎 Deu certo: o técnico da %s veio trabalhar com você." % esc(j["regional"]))
        j["extras"] = [c for c in j["extras"] if c["id"] != d.get("carta")]
    elif rota == "fechar":
        atualizar_relogio(j)
        if config()["minutos_por_mes"] > 0 and j["creditos"] < 1:
            raise ValueError("O próximo mês ainda não chegou. Volte mais tarde.")
        out["fechamento"] = R.fechar_mes(j)
        if config()["minutos_por_mes"] > 0:
            j["creditos"] -= 1
    elif rota == "gestao":
        t = d.get("tipo")
        if t == "tecnico":
            out["aviso"] = R.contratar_tecnico(j, d.get("qtd", 1))
        elif t == "supervisor":
            out["aviso"] = R.contratar_supervisor(j)
        elif t == "veiculo":
            out["aviso"] = R.comprar_veiculo(j)
        elif t == "deco":
            out["aviso"] = R.comprar_deco(j, str(d.get("item")))
        elif t == "promocao":
            out["aviso"] = R.promover(j, d.get("levar"))
        elif t == "lendario":
            tid = str(d.get("item"))
            if tid not in R.LENDARIOS:
                raise ValueError("Técnico inválido.")
            if any(tid in o["techs"] for o in mundo["jogadores"].values()):
                raise ValueError("Esse técnico já trabalha pra alguém. Só existe um.")
            if R.n_tec(j) >= R.teto_tecnicos(j):
                raise ValueError("Você não tem vaga pra mais um técnico.")
            if j["verba"] < R.LENDARIOS[tid]:
                raise ValueError("Verba insuficiente: precisa de %d." % R.LENDARIOS[tid])
            j["verba"] -= R.LENDARIOS[tid]
            R.ganhar_tecnico(j, tid)
            j["turmas"].append({"cadeia": "leite", "mes": 1})
            out["aviso"] = "%s agora trabalha pra você." % R.TECNICOS[tid]
        else:
            raise ValueError("Ação desconhecida.")
    elif rota == "social":
        carta_antes = None
        out["aviso"] = acao_social(eu_id, j, d)
    elif rota == "lido":
        j["noticias"] = []
    else:
        raise ValueError("Rota desconhecida.")
    salvar()
    out["estado"] = estado(eu_id)
    return out


class Pedido(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def responder(self, codigo, corpo, tipo):
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(corpo)

    def arquivo(self, caminho):
        with open(caminho, "rb") as f:
            corpo = f.read()
        tipo = "text/html; charset=utf-8" if caminho.endswith(".html") else (mimetypes.guess_type(caminho)[0] or "application/octet-stream")
        self.responder(200, corpo, tipo)

    def do_HEAD(self):
        self.responder(405, b"", "text/plain")

    def do_GET(self):
        p = unquote(urlparse(self.path).path)
        if p in ("/", "/index.html"):
            return self.arquivo(WEB)
        if p.startswith("/assets/") and p.lower().endswith(".png"):
            alvo = os.path.realpath(os.path.join(ASSETS, p[len("/assets/"):]))
            if alvo.startswith(ASSETS + os.sep) and os.path.isfile(alvo):
                return self.arquivo(alvo)
        self.responder(404, b"nao encontrado", "text/plain")

    def do_POST(self):
        p = urlparse(self.path).path
        codigo = 200
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if not p.startswith("/api/") or n > 20000 or "application/json" not in (self.headers.get("Content-Type") or ""):
                raise ValueError("Pedido inválido.")
            d = json.loads(self.rfile.read(n) or b"{}")
            if not isinstance(d, dict):
                raise ValueError("Pedido inválido.")
            with trava:
                r = api(p[5:], d)
                corpo = json.dumps(r, ensure_ascii=False).encode()
        except PermissionError as e:
            codigo, corpo = 401, json.dumps({"erro": str(e)}, ensure_ascii=False).encode()
        except (ValueError, TypeError) as e:
            codigo, corpo = 400, json.dumps({"erro": str(e)}, ensure_ascii=False).encode()
        self.responder(codigo, corpo, "application/json; charset=utf-8")


def ip_local():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


if __name__ == "__main__":
    carregar()
    try:
        srv = ThreadingHTTPServer((HOST, PORTA), Pedido)
    except OSError as e:
        sys.exit("Nao consegui abrir a porta %d (%s). O jogo ja esta aberto em outra janela?" % (PORTA, e))
    print()
    print("  ATeG Tycoon rodando!")
    print("  Neste computador:  http://localhost:%d" % PORTA)
    print("  Pros colegas:      http://%s:%d" % (ip_local(), PORTA))
    print()
    print("  Deixe esta janela aberta. Para desligar, feche a janela.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
