# -*- coding: utf-8 -*-
"""Regras do ATeG Tycoon. Não sabe nada de rede nem de tela: recebe o mundo e altera."""
import random
import time
import uuid

# ------------------------------------------------------------------ números do jogo
PROD_POR_TECNICO = 30
TEC_POR_SUPERVISOR = 15
TEC_SEM_SUPERVISOR = 5          # quantos técnicos o coordenador aguenta sozinho
RECEITA_TURMA = 3600
SALARIO_TEC = 2500
SALARIO_SUP = 4000
CUSTO_TEC = 4000
CUSTO_SUP = 15000
QUAL_SUP = 70                   # qualidade mínima pra contratar supervisor
VIDAS = [
    {"titulo": "Coordenador", "inicio": 2, "teto": 40},
    {"titulo": "Coordenador Sênior", "inicio": 4, "teto": 100},
    {"titulo": "Coordenador Master", "inicio": 7, "teto": 270},
    {"titulo": "Lenda da ATeG", "inicio": 12, "teto": 670},
]
TECNICOS = {
    "valdir": "Valdir", "junior": "Júnior", "cleide": "Cleide", "antonio": "Seu Antônio",
    "bia": "Bia", "tiao": "Tião", "keila": "Keila", "joca": "Joca", "luana": "Luana",
    "edson": "Edson", "ze_do_leite": "Zé do Leite", "dona_neusa": "Dona Neusa",
}
LENDARIOS = {"ze_do_leite": 40000, "dona_neusa": 60000}
LIMITE_INVEST = 2               # "Mandar investigar" por mês
# traço de cada técnico: (chance de o relatório vir irregular, erro mais comum, dica mostrada na Equipe)
# o erro mais comum só vale se o jogador já aprendeu a regra (está no caderno)
TRACOS = {
    "valdir": (0.75, "fotos", "Experiente. Os relatórios dele são sempre bonitos demais."),
    "junior": (0.55, "orientacoes", "Recém-formado, ainda aprendendo o sistema."),
    "cleide": (0.10, None, "Organizadíssima. Quase nunca erra."),
    "antonio": (0.45, "fotos", "Querido por todos, mas o celular não colabora."),
    "bia": (0.30, None, "Animada e caprichosa, às vezes se empolga."),
    "tiao": (0.50, "horarios", "Sempre cansado, vive correndo contra o relógio."),
    "keila": (0.25, None, "Tecnológica e confiável."),
    "joca": (0.35, None, "Gentil, mas se distrai com os bichos."),
    "luana": (0.20, None, "Concentrada e cuidadosa."),
    "edson": (0.40, "remota", "Ambicioso, de olho no mercado."),
    "ze_do_leite": (0.05, None, "Lendário. Raramente erra."),
    "dona_neusa": (0.05, None, "Lendária. Já viu de tudo."),
}
CADEIAS = ["leite", "corte", "horta"]
VEICULOS = [
    {"nome": "Hatch com escada", "preco": 0, "bonus": 0},
    {"nome": "Moto de trilha", "preco": 12000, "bonus": 5},
    {"nome": "Caminhonete usada", "preco": 40000, "bonus": 10},
    {"nome": "Caminhonete nova", "preco": 120000, "bonus": 18},
]
DECORACAO = {
    "cafeteira": ("Cafeteira", 1500), "terere": ("Kit de tereré", 2000),
    "samambaia": ("Samambaia", 2500), "ventilador": ("Ventilador de coluna", 3500),
    "ipe": ("Ipê no vaso", 6000), "galinha": ("Uma galinha", 7777),
    "berrante": ("Berrante", 10000), "poltrona": ("Poltrona de couro", 15000),
    "aquario": ("Aquário com pintado", 25000), "fliperama": ("Fliperama", 50000),
}
TROFEUS = {
    "primeira_turma": ("Primeira turma", "Forme uma turma de 24 meses"),
    "sem_glosa": ("Olho de lince", "Acerte 25 relatórios seguidos"),
    "regional_modelo": ("Regional modelo", "Chegue a 95% de qualidade depois do mês 12"),
    "melhor_do_mes": ("Melhor do mês", "Lidere o ranking do mês com outro jogador na disputa"),
    "cacador_de_fraude": ("Caçador de fraude", "Acerte uma denúncia contra outro jogador"),
    "aprovou_o_cachorro": ("Aprovou o cachorro", "Você sabe o que fez"),
    "promocao": ("Promoção", "Faça o primeiro rebirth"),
    "lenda_ateg": ("Lenda da ATeG", "Chegue ao último rebirth"),
}

# ------------------------------------------------------------------ o que a Marta ensina
CONCEITOS = [
    ("fotos", 1, "As duas fotos",
     "Toda visita presencial precisa de <b>2 fotos</b>: uma do técnico com o produtor e outra da recomendação que ele deu. É assim que a gente comprova a visita."),
    ("horarios", 2, "Check-in e check-out",
     "O técnico faz check-in quando chega e check-out quando sai. Nessa modalidade a visita dura <b>cerca de 4 horas</b>. Visita de poucos minutos é problema, e <b>ninguém está em duas propriedades ao mesmo tempo</b>."),
    ("remota", 3, "Visita remota",
     "Existe visita por telefone ou vídeo, quando tem <b>chuva forte, estrada interditada ou calamidade</b>. Com justificativa dessas ela é válida e <b>não tem foto no local</b>. Remota sem justificativa não vale."),
    ("orientacoes", 4, "As orientações",
     "Em toda visita o técnico deixa no mínimo <b>2 orientações técnicas</b> (sobre a produção) e <b>1 gerencial</b> (custo, registro, venda). O G de ATeG é de Gerencial."),
    ("sincronizacao", 6, "Sincronização",
     "Depois da visita o técnico tem <b>até 7 dias</b> pra sincronizar o registro no sistema. Passou disso, o relatório está irregular."),
    ("lancamentos", 8, "Receitas e despesas",
     "A partir da <b>2ª visita</b>, o produtor precisa ter no mínimo <b>4 lançamentos de receita ou despesa no mês</b>. Na 1ª visita ainda não é exigido."),
    ("coleta", 10, "Visita de coleta",
     "A visita de <b>coleta de dados</b> só serve pra recuperar dado que faltou. Ela <b>não é remunerada e não entra no relatório mensal</b>. Se vier uma coleta te pedindo pagamento, devolva."),
]
ORDEM = [c[0] for c in CONCEITOS]

SITIOS = ["Sítio Boa Esperança", "Chácara São José", "Fazenda Primavera", "Sítio Três Irmãos",
          "Estância Ipê", "Chácara Santa Rita", "Fazenda Aurora", "Sítio Recanto", "Fazenda São Bento",
          "Chácara Boa Sorte", "Sítio Água Limpa", "Fazenda Guavira", "Sítio do Tuiuiú", "Estância Piúva",
          "Sítio Pé de Ipê", "Chácara Vale Verde", "Fazenda Rio Claro", "Sítio Cabeceira Alegre",
          "Chácara Beira-Rio", "Fazenda Santa Luzia", "Sítio Cerrado Doce", "Fazenda Nova Esperança",
          "Sítio Mata Verde", "Chácara Pôr do Sol", "Sítio Cantinho do Céu", "Fazenda Bela Vista",
          "Estância Nhandu", "Sítio Capim Dourado", "Chácara Dois Coqueiros", "Fazenda Água Boa"]
OR_TEC = ["ajustar a dieta das vacas", "piquetear o pasto", "vermifugar os bezerros", "cercar a nascente",
          "limpar o bebedouro", "separar as vacas secas", "trocar o sal mineral", "corrigir o solo",
          "instalar gotejamento", "fazer rotação nos canteiros", "vacinar o lote"]
OR_GER = ["anotar o gasto com ração", "montar o fluxo de caixa", "calcular o custo do litro",
          "guardar as notas fiscais", "cotar insumo em 3 lugares", "registrar as vendas da feira"]
CLIMA = ["ponte do córrego levada pela chuva", "estrada interditada por atoleiro",
         "temporal com alerta da Defesa Civil", "rio transbordou na estrada de acesso"]
DESCULPA = ["o produtor disse que por telefone tava bom", "estava muito calor",
            "a gasolina está cara", "era véspera de feriado"]
FALAS = ["Tudo dentro dos conformes, chefe.", "Visita excelente.", "Pode aprovar tranquilo.",
         "Produtor muito satisfeito.", "Dia puxado mas rendeu.", "Segue pra sua análise.",
         "Essa foi boa.", "Qualquer coisa me liga. De preferência não liga.",
         "O produtor mandou lembranças.", "Choveu, mas deu pra fazer.", "Registrei tudo certinho.",
         "Deu tudo certo, só o café que acabou.", "Produtor animado com o resultado.",
         "Foi uma visita tranquila.", "Tô devendo o almoço, mas a visita foi boa."]
FOTOS_RUINS = [
    ("cachorro", "A “foto da recomendação” era um cachorro."),
    ("dedo", "A foto da recomendação era o dedo do técnico na lente."),
    ("noite", "A foto da recomendação era o escuro e dois olhos de vaca."),
    ("borrada", "A foto da recomendação estava tão tremida que não comprova nada."),
    ("de_uma_foto", "A foto da recomendação era uma foto tirada de um monitor."),
    ("montagem", "A foto da recomendação era uma montagem, e das ruins."),
    ("selfie", "No lugar da foto da recomendação tinha uma selfie do técnico no carro."),
]


def hm(minutos):
    return "%02d:%02d" % (minutos // 60, minutos % 60)


# ------------------------------------------------------------------ jogador
def novo_jogador(nome, regional, avatar):
    j = {"nome": nome, "regional": regional, "avatar": avatar, "vida": 0,
         "caderno": [], "trofeus": [], "deco": [], "formados": 0, "historico": [],
         "noticias": [], "postits": [], "acoes": {}, "relogio": time.time(), "creditos": 3.0}
    comecar_vida(j, ["valdir", "junior"])
    return j


def comecar_vida(j, nomeados):
    v = VIDAS[j["vida"]]
    j.update(verba=8000, qual=70, moral=70, mes=1, sups=0, veiculo=0, sequencia=0,
             bombas=[], fila=[], extras=[], politicas=[], resultado=None)
    j["invest"] = 0
    j["techs"] = list(nomeados)[:v["inicio"]]
    j["anonimos"] = v["inicio"] - len(j["techs"])
    j["turmas"] = [{"cadeia": CADEIAS[i % 3], "mes": 1} for i in range(v["inicio"])]
    montar_mes(j)


def n_tec(j):
    return len(j["techs"]) + j["anonimos"]


def produtores(j):
    return len(j["turmas"]) * PROD_POR_TECNICO


def teto_tecnicos(j):
    por_supervisor = j["sups"] * TEC_POR_SUPERVISOR if j["sups"] else TEC_SEM_SUPERVISOR
    return min(por_supervisor, VIDAS[j["vida"]]["teto"])


def fase(j):
    if j["sups"] == 0:
        return "early"
    return "mid" if n_tec(j) < 25 else "late"


def nivel_sede(j):
    t = n_tec(j)
    if j["sups"] == 0:
        return 1
    if t >= 40:
        return 5
    if t >= 25:
        return 4
    if t >= 10:
        return 3
    return 2


def escala(j):
    """Prêmios e multas crescem com a regional, senão deixam de importar."""
    return max(1.0, (len(j["turmas"]) / 2) ** 0.75)


def din(j, valor):
    return int(round(valor * escala(j) / 100.0) * 100)


def aplicar(j, ef):
    for k, v in ef.items():
        if k in ("verba", "qual", "moral"):
            j[k] += v
    j["qual"] = max(0, min(100, j["qual"]))
    j["moral"] = max(0, min(100, j["moral"]))


def perder_tecnico(j, tid=None):
    if n_tec(j) <= 1:
        return None
    if tid in j["techs"]:
        j["techs"].remove(tid)
    elif j["anonimos"] > 0:
        j["anonimos"] -= 1
        tid = None
    else:
        tid = j["techs"].pop()
    if len(j["turmas"]) > n_tec(j):
        j["turmas"].sort(key=lambda t: t["mes"])
        j["turmas"].pop(0)
    return tid


def ganhar_tecnico(j, tid=None):
    if tid:
        j["techs"].append(tid)
    else:
        j["anonimos"] += 1


def trofeu(j, t):
    if t not in j["trofeus"]:
        j["trofeus"].append(t)
        j["noticias"].append("🏆 Troféu novo: <b>%s</b>" % TROFEUS[t][0])


# ------------------------------------------------------------------ cartas
def carta(titulo, html, ops, **extra):
    c = {"id": uuid.uuid4().hex[:12], "titulo": titulo, "html": html, "ops": ops}
    c.update(extra)
    return c


def op(icone, texto, sub, msg, ef=None, **extra):
    o = {"icone": icone, "t": texto, "s": sub, "msg": msg, "ef": ef or {}}
    o.update(extra)
    return o


def relatorio(j, conceito=None, treino=False, usados=None):
    usados = [] if usados is None else usados    # erros já usados nos outros relatórios do mesmo mês
    sabe = [c for c in ORDEM if c in j["caderno"] or c == conceito]
    tid = random.choice(j["techs"]) if j["techs"] and random.random() < 0.75 else None
    chance, tipico, _ = TRACOS.get(tid, (0.5, None, ""))
    ruim = True if treino else random.random() < chance
    erro = None
    if ruim:
        # evita repetir o mesmo tipo de erro nos relatórios do mês e nos que já esperam auditoria
        espera = [b.get("erro") for b in j["bombas"] if b.get("relatorio")] + usados
        livres = [e for e in sabe if e not in espera] or list(sabe)
        if treino:
            erro = conceito
        elif tipico in livres and random.random() < 0.5:
            erro = tipico
        elif conceito in livres and random.random() < 0.6:
            erro = conceito
        else:
            erro = random.choice(livres)
        if not treino:
            usados.append(erro)
    remota = (erro == "remota") or (erro is None and "remota" in sabe and random.random() < 0.18)
    r = {"fotos": ["produtor_ok", "recomendacao_ok"], "ini": random.randrange(7 * 60, 9 * 60, 5),
         "dur": random.randrange(230, 260, 5), "outras": [], "tec": 2, "ger": 1,
         "sync": random.randint(1, 6), "visita": random.randint(2, 20), "lanc": random.randint(4, 9),
         "tipo": "Visita padrão"}
    motivo, porque_ok = None, "Estava tudo dentro das regras."
    if remota:
        r["fotos"], r["tipo"] = [], "Visita remota, por vídeo"
        if erro == "remota":
            r["just"] = random.choice(DESCULPA)
            motivo = "Visita remota só vale com chuva forte, estrada interditada ou calamidade. A justificativa era: “%s”." % r["just"]
        else:
            r["just"] = random.choice(CLIMA)
            porque_ok = "Era visita remota com justificativa válida (%s)." % r["just"]
    if erro == "fotos":
        x = random.random()
        if x < 0.2:
            r["fotos"], motivo = [], "O relatório veio sem foto nenhuma. São obrigatórias 2."
        elif x < 0.4:
            r["fotos"], motivo = ["produtor_ok", "produtor_ok"], "As duas fotos eram a mesma. Faltava a foto da recomendação."
        else:
            f, motivo = random.choice(FOTOS_RUINS)
            r["fotos"] = ["produtor_ok", f]
    elif erro == "horarios":
        if treino or random.random() < 0.5:
            r["dur"] = random.randint(8, 35)
            motivo = "A visita durou %d minutos. O esperado são cerca de 4 horas." % r["dur"]
        else:
            r["outras"] = [r["ini"] + 25, r["ini"] + 55]
            motivo = "Os horários se sobrepõem: o técnico estava em três propriedades ao mesmo tempo."
    elif erro == "orientacoes":
        if random.random() < 0.6:
            r["tec"], r["ger"], motivo = 3, 0, "Tinha 3 orientações técnicas e nenhuma gerencial."
        else:
            r["tec"], motivo = 1, "Tinha só 1 orientação técnica. O mínimo são 2."
    elif erro == "sincronizacao":
        r["sync"] = random.randint(9, 31)
        motivo = "Sincronizou %d dias depois da visita. O prazo são 7." % r["sync"]
    elif erro == "lancamentos":
        r["lanc"] = random.randint(0, 3)
        motivo = "Era a %dª visita e o produtor tinha %d lançamento(s) no mês. O mínimo são 4." % (r["visita"], r["lanc"])
    elif erro == "coleta":
        r["tipo"], r["fotos"] = "Visita de coleta de dados", []
        motivo = "Era visita de coleta de dados, que não é remunerada."
    elif erro is None and "lancamentos" in sabe and random.random() < 0.15:
        r["visita"], r["lanc"] = 1, 0
        porque_ok = "Era a 1ª visita, quando os lançamentos ainda não são exigidos."

    sitios = random.sample(SITIOS, 3)
    h = "<p><i>“%s”</i></p>" % random.choice(FALAS)
    h += "<p class='tipo'><b>%s</b>" % r["tipo"]
    if "lancamentos" in sabe:
        h += " · %dª visita ao produtor" % r["visita"]
    h += "</p>"
    if "just" in r:
        h += "<p><b>Justificativa:</b> %s</p>" % r["just"]
    if "horarios" in sabe:
        linhas = [(sitios[0], r["ini"], r["ini"] + r["dur"])]
        for i, o_ in enumerate(r["outras"]):
            linhas.append((sitios[i + 1], o_, o_ + 245))
        h += "<table><tr><th>Propriedade</th><th>Check-in</th><th>Check-out</th></tr>"
        h += "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (a, hm(b), hm(c)) for a, b, c in linhas)
        h += "</table>"
    if "orientacoes" in sabe:
        h += "<ul>" + "".join("<li>🌱 Técnica: %s</li>" % x for x in random.sample(OR_TEC, r["tec"]))
        h += "".join("<li>📊 Gerencial: %s</li>" % x for x in random.sample(OR_GER, r["ger"])) + "</ul>"
    extra = []
    if "sincronizacao" in sabe:
        extra.append("🔄 Sincronizado <b>%d dia(s)</b> após a visita" % r["sync"])
    if "lancamentos" in sabe:
        extra.append("🧾 Lançamentos de receita/despesa no mês: <b>%d</b>" % r["lanc"])
    if extra:
        h += "<p>" + "<br>".join(extra) + "</p>"

    quem = TECNICOS[tid] if tid else "técnico da equipe"
    pag = din(j, 1500)
    if ruim:
        bomba = None
        if not treino:
            bomba = {"em": 2, "relatorio": True, "erro": erro,
                     "ef": {"verba": -3 * pag, "qual": -12},
                     "msg": "💥 <b>Auditoria</b> no relatório “%s” (%s), que você aprovou. %s" % (sitios[0], quem, motivo)}
        aprovar = op("aprovar", "Aprovar", "recebe o pagamento agora",
                     ("<b>Marta:</b> “Essa eu deixo passar porque é treino, chefe. %s”" % motivo) if treino
                     else "Aprovado. O dinheiro entrou.",
                     {"verba": pag}, bomba=bomba, acerto=False,
                     cachorro=(not treino and "cachorro" in r["fotos"]))
        devolver = op("devolver", "Devolver", "sem pagamento", "Boa. " + motivo, {"qual": 4}, acerto=True)
        investigar = op("investigar", "Mandar investigar", "custa %d" % din(j, 600),
                        "Foram conferir. " + motivo, {"verba": -din(j, 600), "qual": 7}, acerto=True)
    else:
        aprovar = op("aprovar", "Aprovar", "recebe o pagamento agora", "Aprovado. " + porque_ok,
                     {"verba": pag, "qual": 2}, acerto=True)
        devolver = op("devolver", "Devolver", "sem pagamento",
                      "Não tinha nada de errado. %s O técnico refez tudo à toa." % porque_ok, {"moral": -9}, acerto=False)
        investigar = op("investigar", "Mandar investigar", "custa %d" % din(j, 600),
                        "Foram conferir e estava certo. %s" % porque_ok,
                        {"verba": pag - din(j, 600), "moral": -3})
    return carta("Relatório: " + sitios[0], h, [aprovar, devolver, investigar], quem=quem, tecnico=tid,
                 produtor=random.randint(1, 8), fotos=r["fotos"], relatorio=True)


def aula(c):
    return carta("Marta: " + c[2], "<p>%s</p>" % c[3],
                 [op("caderno", "Entendi, anota no caderno", "", "", aprende=c[0])], aula=True)


def D(arte, titulo, texto, *ops_):
    return (arte, titulo, texto, ops_)


# Cada opção: (ícone, texto, verba, qualidade, moral, mensagem, extra)
DILEMAS = {
 "early": [
  D("clima", "O carro morreu", "O carro da equipe não liga. Tem técnico empurrando desde as 7h.",
    ("verba", "Retífica completa", -2500, 0, 12, "Ronca que é uma beleza.", {}),
    ("verba", "Gambiarra do mecânico", -700, 0, 0, "Ligou. O mecânico pediu pra você não fazer perguntas.", {"risco": (0.5, 2, -2800, 0, -10, "A gambiarra fundiu o motor no meio da estrada.")}),
    ("moral", "Eles se viram", 0, 0, -16, "Tem técnico indo pra visita de carona com o leiteiro.", {})),
  D("capacitacao", "Curso de gestão", "Abriu um curso de gestão rural e a equipe pediu pra ir.",
    ("verba", "Pagar o curso", -2200, 12, 7, "Voltaram sabendo. Os produtores notaram.", {}),
    ("tecnico", "Vai só um e repassa", -700, 4, 0, "Ele repassou em um áudio de 14 minutos.", {}),
    ("moral", "Ano que vem", 0, -3, -10, "Disseram que tudo bem. Não parecia tudo bem.", {})),
  D("conflito", "A caminhonete é de quem?", "Dois técnicos marcaram visita no mesmo dia e só tem um carro.",
    ("verba", "Alugar um segundo carro", -1500, 3, 5, "Resolvido com dinheiro, como manda a tradição.", {}),
    ("supervisor", "Você faz a escala", 0, 4, -6, "A escala é justa e todo mundo está insatisfeito.", {}),
    ("moral", "Par ou ímpar", 0, -6, 2, "O perdedor remarcou pra março.", {})),
  D("produtor_desistiu", "Porteira fechada", "Um produtor parou de receber o técnico. Diz que ATeG é perda de tempo.",
    ("visitar", "Ir tomar um tereré com ele", -400, 8, 3, "Três horas de conversa. Agora ele manda foto de bezerro todo dia.", {}),
    ("glosar", "Substituir o produtor", -900, 2, -2, "Entrou outro da fila de espera.", {}),
    ("devolver", "Registrar visita assim mesmo", 1500, -4, 0, "Entrou no relatório.", {"risco": (0.7, 2, -5000, -15, 0, "Auditoria: visita registrada em propriedade que não recebia o técnico.")})),
  D("verba", "Sobrou um dinheirinho", "O financeiro achou uma verba que precisa ser usada até sexta.",
    ("qualidade", "Celulares novos pra equipe", -1200, 9, 4, "As fotos agora têm foco.", {}),
    ("moral", "Churrasco", -900, 0, 15, "Historicamente, a melhor política pública.", {}),
    ("verba", "Guardar", 0, 0, -3, "Você guardou. Ninguém vai te agradecer por isso.", {})),
  D("clima", "A ponte caiu", "A ponte do córrego foi levada pela chuva e três sítios ficaram isolados. Os técnicos esperam sua ordem.",
    ("verba", "Alugar um trator pra abrir caminho", -1800, 5, 6, "O trator chegou, e os produtores agradeceram com queijo.", {}),
    ("tecnico", "Ir a pé, pela pinguela", -200, 3, -6, "Chegaram todos. Um deles perdeu a botina no córrego e ainda não superou.", {}),
    ("moral", "Esperar a água baixar", 0, -4, -2, "Choveu mais três dias. Os sítios continuam isolados e muito bem informados.", {})),
  D("verba", "Patrocínio da cooperativa", "A cooperativa da cidade quer pagar o almoço dos dias de campo em troca de ter o nome nos cartazes.",
    ("verba", "Aceitar o patrocínio", 1500, -2, 2, "O almoço foi ótimo. O nome da cooperativa ficou em tudo, até no café.",
     {"risco": (0.3, 2, -2500, -6, 0, "A cooperativa passou a pedir favores que você não podia fazer.")}),
    ("produtores", "Aceitar só o almoço", 600, 2, 3, "Comida boa e sem compromisso. A conta fecha, e a consciência também.", {}),
    ("qualidade", "Recusar e seguir independente", 0, 5, -1, "Ficou tudo mais simples. Só o almoço que ficou mais magro.", {})),
  D("conflito", "Dois técnicos, um produtor", "O mesmo produtor foi “adotado” por dois técnicos, e os dois querem fazer a visita do mês.",
    ("supervisor", "Você divide as propriedades", 0, 4, -4, "Dividiu no papel. Na prática os dois continuaram ligando pro produtor.", {}),
    ("verba", "Visita conjunta, mesmo gastando dobrado", -800, 6, 5, "O produtor recebeu dois técnicos e fez café pra três. Ficou comovido.", {}),
    ("moral", "Quem chegou primeiro leva", 0, -2, -8, "O que chegou depois saiu batendo a porta. A do carro.", {})),
  D("capacitacao", "Sistema novo", "O sistema de registro das visitas mudou de tela e ninguém acha o botão de sincronizar.",
    ("verba", "Treinar com o suporte", -900, 8, 3, "Três horas de treino e um técnico que descobriu o botão azul.", {}),
    ("tecnico", "Deixar o Júnior ensinar", 0, 3, 2, "O Júnior ensinou todo mundo e agora é o suporte oficial. Ele não pediu isso.", {}),
    ("moral", "Cada um se vira", 0, -6, -6, "Ninguém achou o botão. Alguém achou um botão que apagava tudo.", {})),
  D("demissao", "Folga pro casamento", "Um técnico pediu folga na mesma semana do casamento da irmã, que também é semana de fechamento.",
    ("moral", "Dar a folga", 0, -2, 10, "Ele voltou de gravata e com doce pra equipe inteira.", {}),
    ("verba", "Dar a folga e cobrir a visita com hora extra", -700, 3, 6, "Todo mundo feliz, menos o relógio de ponto.", {}),
    ("glosar", "Negar, é semana de fechamento", 0, 2, -12, "Ele foi no casamento mesmo assim, e você ganhou uma advertência da mãe dele no grupo da família.", {"sai": 0.15})),
  D("relatorio", "A pilha cresceu", "A pilha de relatórios atrasados chegou na altura do ventilador.",
    ("verba", "Contratar um estagiário", -1500, 8, 2, "O estagiário organizou tudo por cor. Ninguém entendeu o sistema, mas funcionou.", {}),
    ("moral", "Mutirão no sábado, com pizza", -700, 6, 4, "Pizza resolve muita coisa. Quase tudo, na verdade.", {}),
    ("devolver", "Empurrar pro mês que vem", 0, -8, 0, "A pilha ganhou outra pilha ao lado.",
     {"risco": (0.5, 2, -1800, -8, 0, "A pilha desabou, e o prazo junto.")})),
 ],
 "mid": [
  D("edital", "Edital disputado", "Saiu um edital com bônus, mas o prazo é apertado e a equipe já está no limite.",
    ("verba", "Entrar com hora extra", 9000, -6, -8, "Vocês levaram. Ninguém dormiu.", {}),
    ("qualidade", "Entrar contratando consultoria", 4500, 4, 0, "Levaram, com margem menor e sem susto.", {}),
    ("moral", "Deixar passar", 0, 0, 6, "A equipe soube e te mandou um coração no grupo.", {})),
  D("proposta_rival", "Sondaram a equipe", "Uma regional vizinha está ligando pros seus técnicos com proposta.",
    ("verba", "Dar um reajuste", -5000, 0, 15, "O telefone parou de tocar.", {}),
    ("trofeu", "Criar bônus por qualidade", -2500, 10, 6, "Agora eles fiscalizam uns aos outros.", {}),
    ("moral", "Apostar na lealdade", 0, 0, -8, "", {"sai": 0.4})),
  D("auditoria", "Auditoria marcada", "A Central avisou que vem auditar na semana que vem.",
    ("qualidade", "Mutirão de conferência", -3000, 14, -5, "Acharam coisas. Arrumaram antes.", {}),
    ("moral", "Seguir a vida", 0, 0, 0, "Você está em paz.", {"se_qual": (70, 6000, -9000)}),
    ("verba", "Contratar consultoria externa", -6500, 18, 2, "Passaram com elogio.", {})),
  D("benchmarking", "Dia de campo", "Dá pra organizar um dia de campo com os produtores das suas turmas.",
    ("verba", "Fazer um grande", -5500, 16, 10, "Teve leitão, palestra e um senhor que roubou a cena.", {}),
    ("produtores", "Fazer um enxuto", -2000, 7, 3, "Café, bolo e resultado.", {}),
    ("glosar", "Não fazer", 0, -5, -4, "A regional vizinha fez e postou.", {})),
  D("contratacao", "Meta da coordenação", "Faltam visitas pra bater a meta do trimestre.",
    ("verba", "Pagar hora extra", -4000, 6, -2, "Fecharam tudo, e fecharam bem.", {}),
    ("moral", "Sábado sem extra", 0, 0, -20, "O grupo do WhatsApp está em silêncio absoluto.", {}),
    ("devolver", "“Faz por telefone e marca remota”", 4000, -5, 0, "Número batido. Ninguém perguntou nada.", {"risco": (0.85, 2, -13000, -22, -5, "Auditoria: visitas remotas sem justificativa. Fez sol o mês inteiro.")})),
  D("contratacao", "Currículo do vereador", "Chegou um currículo com recomendação do vereador. Existe vaga, mas o candidato nunca viu uma vaca de perto.",
    ("tecnico", "Contratar e treinar", -3500, 2, 4, "Aprendeu rápido. A vaca ainda não confia nele.", {}),
    ("glosar", "Agradecer e seguir o processo seletivo", 0, 3, 0, "O vereador não ligou. A mãe do candidato ligou três vezes.", {}),
    ("devolver", "Aceitar sem seleção, pra agradar", 0, -5, -6, "Contratado. O clima na equipe ficou esquisito.",
     {"risco": (0.6, 2, -9000, -12, -4, "Auditoria: contratação sem processo seletivo.")})),
  D("benchmarking", "Produtor-referência", "Um produtor da sua carteira dobrou o lucro em um ano e topa contar como fez.",
    ("verba", "Levar ele nos dias de campo", -3000, 12, 6, "Falou 40 minutos sem parar. A plateia anotou até a receita de bolo.", {}),
    ("produtores", "Gravar um vídeo curto", -1200, 7, 4, "O vídeo ficou bom. A vaca roubou a cena e virou figurinha.", {}),
    ("glosar", "Guardar a história pra você", 0, -3, -2, "A regional vizinha ficou sabendo e chamou ele pra falar lá.", {})),
  D("proposta_rival", "Parceria com a vizinha", "A regional vizinha propõe dividir o aluguel de uma caminhonete extra pra época de pico.",
    ("verba", "Topar e dividir o custo", -2500, 6, 4, "Deu certo. Só a disputa de quem lava o carro continua sem solução.", {}),
    ("supervisor", "Topar, com contrato escrito", -1500, 8, 0, "Papel assinado, carro dividido, ninguém brigou. Primeira vez.", {}),
    ("moral", "Recusar, a gente se vira", 0, -3, 2, "A equipe gostou da autonomia. Os carros nem tanto.", {})),
  D("verba", "13º antecipado", "Um erro de calendário fez o 13º da equipe vencer antes do previsto, e o caixa não estava preparado.",
    ("verba", "Pagar tudo agora", -6000, 0, 10, "O grupo do WhatsApp virou festa. O caixa virou dieta.", {}),
    ("moral", "Parcelar em duas vezes", -2500, 0, -8, "Ninguém reclamou alto. Todo mundo reclamou baixo.", {}),
    ("verba", "Pedir adiantamento à Central", 0, -2, -2, "A Central adiantou, mas fez uma observação no processo. Em negrito.",
     {"risco": (0.35, 2, -4000, -5, 0, "A Central cobrou o adiantamento com juros e muita paciência.")})),
  D("auditoria", "Visita surpresa", "A Central apareceu sem avisar e pediu dez relatórios do mês passado.",
    ("qualidade", "Mostrar tudo, com os erros marcados", 0, 6, 3, "A honestidade rendeu até elogio. E um pedido de mais cópias.", {}),
    ("investigar", "Fazer uma conferência rápida antes", -800, 8, -2, "Achou dois erros pequenos e corrigiu. A Central achou outros dois, mas gostou da iniciativa.", {}),
    ("verba", "Pedir três dias pra “arrumar”", -1500, 2, -3, "Arrumaram. A Central percebeu que arrumaram.",
     {"risco": (0.5, 2, -5000, -8, 0, "A Central comparou as datas de alteração. Elas não combinavam com a história.")})),
  D("conflito", "O supervisor e o primo", "Um técnico acusa o supervisor de dar as melhores rotas pro primo dele.",
    ("investigar", "Apurar com calma", -2000, 8, -2, "Era meio verdade. A rota do primo agora é a pior de todas.", {}),
    ("supervisor", "Conversar só com o supervisor", 0, 2, -4, "Ele jurou que não era nada. Duas semanas depois as rotas mudaram sozinhas.", {}),
    ("moral", "Dizer que é fofoca", 0, -5, -10, "O técnico ouviu e pediu pra falar com o RH. A regional não tem RH.", {"sai": 0.3})),
 ],
 "late": [
  D("relatorio", "Política: visitas sem foto", "12% das visitas da regional chegam sem foto válida. Qual regra você cria?",
    ("glosar", "Bloquear pagamento sem foto", 0, 16, -20, "Resolveu. E você virou tema de áudio.", {}),
    ("moral", "Bônus pra quem entrega 100%", -7000, 10, 12, "Caro e lindo.", {}),
    ("verba", "Não mexer", 0, -10, 0, "De graça. Por enquanto.", {"risco": (0.75, 2, -16000, -12, 0, "Auditoria geral: fotos inválidas em escala.")})),
  D("conflito", "Fraude combinada", "Um supervisor percebeu que dois técnicos assinam as visitas um do outro.",
    ("glosar", "Demitir os dois", -5000, 18, -10, "Doeu, e o recado foi dado.", {"sai": 1.0}),
    ("capacitacao", "Advertir e retreinar", -3000, 8, 0, "Juraram que foi a última vez.", {"risco": (0.45, 3, -18000, -20, -5, "Não foi a última vez.")}),
    ("devolver", "Fingir que não soube", 0, -12, 8, "Clima ótimo.", {"risco": (0.9, 2, -25000, -30, -10, "A Central descobriu, e descobriu que você sabia.")})),
  D("auditoria", "Supervisor acobertando", "Os números de uma supervisão são bons demais há oito meses seguidos.",
    ("investigar", "Auditoria interna completa", -9000, 20, -6, "Eram bons em parte. A outra parte você resolveu.", {}),
    ("supervisor", "Trocar o supervisor de região", -3500, 9, -8, "Os números ficaram normais da noite pro dia.", {}),
    ("verba", "Time que está ganhando...", 8000, -8, 3, "Seguiu o baile.", {"risco": (0.65, 3, -30000, -25, 0, "O castelo caiu inteiro.")})),
  D("benchmarking", "Encontro estadual", "Sua regional foi convidada a apresentar resultados pro estado todo.",
    ("trofeu", "Apresentar com os números reais", -4000, 10, 12, "Aplaudiram de pé.", {}),
    ("verba", "Caprichar nos números", 12000, -10, 0, "Impressionante.", {"risco": (0.6, 2, -28000, -25, -8, "Alguém na plateia sabia fazer conta.")}),
    ("moral", "Mandar um técnico apresentar", -2000, 5, 18, "Ele chorou no palco. A equipe nunca esteve tão unida.", {})),
  D("relatorio", "Meta de formados", "A Central pediu mais formados neste ano, e o número que o sistema mostra está abaixo da meta.",
    ("glosar", "Reportar o número real", 0, 10, -4, "A Central não gostou do número. Gostou da honestidade, por escrito.", {}),
    ("capacitacao", "Reforçar as turmas atrasadas", -5000, 12, 5, "Trabalho de formiga. O número subiu de verdade, devagar.", {}),
    ("verba", "Contar turmas que ainda não terminaram", 9000, -10, 2, "O gráfico ficou lindo. A aula de matemática dos auditores será outra.",
     {"risco": (0.7, 2, -22000, -22, -6, "A Central conferiu as turmas contadas antes da hora.")})),
  D("conflito", "O técnico estrela", "Seu técnico de melhor resultado quer carro novo, bônus e uma sala só dele.",
    ("verba", "Dar o bônus e o carro", -8000, 4, 10, "Ele ficou. Os outros também querem agora.", {}),
    ("trofeu", "Criar um prêmio de desempenho pra todos", -4500, 8, 8, "Virou competição saudável. Até o Valdir está se esforçando.", {}),
    ("moral", "Negar tudo", 0, -4, -12, "Ele pediu conta, ou pelo menos pensou em pedir.", {"sai": 0.5})),
  D("capacitacao", "Universidade interna", "Dá pra montar uma trilha de formação pros técnicos novos, com aulas aos sábados.",
    ("verba", "Montar a trilha completa", -7500, 16, 6, "Os novos chegam sabendo. Os antigos pediram pra assistir.", {}),
    ("tecnico", "Só pra quem pedir", -2500, 7, 2, "Foram poucos, mas os que foram nunca mais erraram a sincronização.", {}),
    ("glosar", "Não vale o custo", 0, -6, -3, "Os novos continuam aprendendo na marra. A marra tem custo.", {})),
  D("benchmarking", "Visita de outra regional", "Uma regional do estado vizinho quer conhecer o seu jeito de trabalhar.",
    ("verba", "Receber com tudo organizado", -3000, 10, 8, "Apresentou, serviu café, ganhou um elogio e um pedido de cópia do método.", {}),
    ("produtores", "Levar eles pra visitar um produtor", -1500, 8, 6, "O produtor encheu a visita de histórias. Os visitantes encheram de perguntas.", {}),
    ("moral", "Dizer que está sem agenda", 0, -2, -2, "Eles foram na regional ao lado, que agradeceu com um churrasco.", {})),
  D("auditoria", "Denúncia anônima", "Chegou um bilhete anônimo dizendo que um supervisor está inflando números.",
    ("investigar", "Abrir apuração formal", -6000, 16, -4, "Havia um caso, sim, pequeno. Foi tratado e registrado.", {}),
    ("supervisor", "Pedir explicações ao supervisor", -1000, 4, -6, "Ele explicou tudo com tabela. Não convenceu, não desmentiu.",
     {"risco": (0.5, 3, -14000, -18, -5, "A denúncia era verdadeira, e agora o jornal da cidade sabe.")}),
    ("verba", "Rasgar o bilhete", 0, -8, 0, "Foi o primeiro erro do mês. O segundo foi não contar pra ninguém.",
     {"risco": (0.65, 3, -24000, -22, -8, "O bilhete reapareceu na Central. Com cópia.")})),
 ],
}


# saída gratuita oferecida quando a regional está em crise (texto do botão, mensagem)
CONVERSAS = [
    ("Conversa franca com a equipe", "Você abriu os números sem enfeite. Ninguém gostou, mas todo mundo entendeu."),
    ("Pedir paciência e prometer prazo", "Você marcou uma data pra resolver. A equipe anotou. Em caneta."),
    ("Reunião de café, só pra ouvir", "Não resolveu nada, mas ouvir ajudou. O café ajudou mais."),
]


def dilema(j, modelo):
    arte, titulo, texto, ops_ = modelo
    ops_final = []
    for icone, t, verba, qual, moral, msg, extra in ops_:
        v = din(j, verba) if verba else 0
        ef = {k: x for k, x in (("verba", v), ("qual", qual), ("moral", moral)) if x}
        o = op(icone, t, ("custa %d" % -v) if v < 0 else ("+%d de verba" % v if v > 0 else "sem custo"), msg, ef)
        if "risco" in extra:
            p, em, rv, rq, rm, rmsg = extra["risco"]
            if random.random() < p:
                o["bomba"] = {"em": em, "relatorio": False,
                              "ef": {"verba": din(j, rv), "qual": rq, "moral": rm}, "msg": "💥 " + rmsg}
        if "sai" in extra:
            if random.random() < extra["sai"]:
                o["sai"] = True
                o["msg"] = (msg + " Um técnico deixou a regional, e a turma dele ficou sem atendimento.").strip()
            elif not msg:
                o["msg"] = "Ninguém saiu. Desta vez."
        if "se_qual" in extra:
            lim, bom, mau = extra["se_qual"]
            ok = j["qual"] >= lim
            o["ef"]["verba"] = din(j, bom if ok else mau)
            o["msg"] = "Vieram, olharam e estava em ordem. Teve repasse de bônus." if ok else "Vieram. Olharam. Acharam."
        ops_final.append(o)
    # regional em crise (moral baixa ou caixa curto): sempre tem uma saída sem custo que não piora a moral
    if (j["moral"] < 50 or j["verba"] < 3000) and not any(
            "verba" not in o["ef"] and o["ef"].get("moral", 0) > 0 and not o.get("bomba") and not o.get("sai")
            for o in ops_final):
        t, msg = random.choice(CONVERSAS)
        ops_final.append(op("moral", t, "sem custo", msg, {"moral": 4}))
    return carta(titulo, "<p>%s</p>" % texto, ops_final, arte=arte)


def montar_mes(j):
    fila = list(j.pop("extras", []))
    j["extras"] = []
    novo = next((c for c in CONCEITOS if c[1] <= j["mes"] and c[0] not in j["caderno"]), None)
    if novo:
        fila.append(aula(novo))
        fila.append(relatorio(j, novo[0], treino=True))
    f = fase(j)
    total = 9 if f != "early" else (4 if j["mes"] <= 3 else 6)
    pool = DILEMAS["early"] if f == "early" else (DILEMAS["mid"] if f == "mid" else DILEMAS["mid"] + DILEMAS["late"] * 2)
    n_dil = 1 if total <= 4 else (2 if total <= 6 else 3)
    usados = []
    resto = [relatorio(j, novo[0] if novo else None, usados=usados) if (j["caderno"] or novo) else None
             for _ in range(total - n_dil)]
    resto = [x for x in resto if x]
    escolhidos = []                      # sem repetir o mesmo dilema no mesmo mês
    for m in random.sample(pool, len(pool)):
        if m not in escolhidos:
            escolhidos.append(m)
        if len(escolhidos) == n_dil:
            break
    resto += [dilema(j, m) for m in escolhidos]
    random.shuffle(resto)
    j["fila"] = fila + resto


def decidir(j, carta_id, indice):
    if not j["fila"] or j["fila"][0]["id"] != carta_id:
        raise ValueError("Essa carta já foi respondida. Atualize a página.")
    c = j["fila"][0]
    if not 0 <= indice < len(c["ops"]):
        raise ValueError("Opção inválida.")
    o = c["ops"][indice]
    investiga = c.get("relatorio") and o["icone"] == "investigar"
    if investiga and j.get("invest", 0) >= LIMITE_INVEST:
        raise ValueError("Você já mandou investigar %d vezes neste mês. Decida este com o que você sabe." % LIMITE_INVEST)
    j["fila"].pop(0)
    if investiga:
        j["invest"] = j.get("invest", 0) + 1
    ef = dict(o["ef"])
    aplicar(j, ef)
    if o.get("aprende"):
        if o["aprende"] not in j["caderno"]:
            j["caderno"].append(o["aprende"])
        return None
    if o.get("bomba"):
        b = dict(o["bomba"])
        b["mes"] = j["mes"] + b.pop("em")
        j["bombas"].append(b)
    if o.get("sai"):
        perder_tecnico(j)
    if o.get("contraproposta"):
        perder_tecnico(j, o["contraproposta"].get("tid"))
    if o.get("cachorro"):
        trofeu(j, "aprovou_o_cachorro")
    if c.get("relatorio") and "acerto" in o:
        j["sequencia"] = j["sequencia"] + 1 if o["acerto"] else 0
        if j["sequencia"] >= 25:
            trofeu(j, "sem_glosa")
    return {"msg": o["msg"], "ef": ef}


def fechar_mes(j):
    if j["fila"]:
        raise ValueError("Ainda tem decisão na mesa.")
    linhas = []
    bonus = 1 + 0.25 * j["vida"] + VEICULOS[j["veiculo"]]["bonus"] / 100.0
    receita = int(len(j["turmas"]) * RECEITA_TURMA * bonus)
    folha = n_tec(j) * SALARIO_TEC + j["sups"] * SALARIO_SUP
    lend = sum(1 for t in j["techs"] if t in LENDARIOS)
    j["verba"] += receita - folha
    linhas.append("Atendimento de %d produtores: <b>+%s</b>" % (produtores(j), "{:,}".format(receita).replace(",", ".")))
    linhas.append("Salários: <b>-%s</b>" % "{:,}".format(folha).replace(",", "."))
    if lend:
        aplicar(j, {"qual": 4 * lend})
        linhas.append("⭐ Seus técnicos lendários puxaram a qualidade pra cima.")

    formadas = 0
    bench = 0
    for t in j["turmas"]:
        t["mes"] += 1
        if t["mes"] == 13:
            bench += 1
        if t["mes"] > 24:
            formadas += 1
            t["mes"] = 1
    if bench:
        ef = {"verba": int(bench * 2500 * (j["qual"] - 55) / 45)}
        aplicar(j, ef)
        linhas.append("📊 <b>Benchmarking</b> de %d turma(s) no mês 12. Com %d%% de qualidade, o repasse foi de <b>%+d</b>." % (bench, j["qual"], ef["verba"]))
    if formadas:
        bons = int(formadas * PROD_POR_TECNICO * j["qual"] / 100)
        premio = int(formadas * 6000 * j["qual"] / 100)
        j["verba"] += premio
        j["formados"] += bons
        j["historico"].append([time.time(), bons])
        trofeu(j, "primeira_turma")
        linhas.append("🎓 <b>%d turma(s) se formaram!</b> %d produtores terminaram com margem melhor. Prêmio: <b>+%d</b>" % (formadas, bons, premio))

    if j["moral"] < 30 and n_tec(j) > 1:
        perder_tecnico(j)
        aplicar(j, {"qual": -8})
        linhas.append("😞 <b>A equipe está no limite.</b> Um técnico pediu demissão e a turma dele se perdeu.")
    if j["moral"] < 65 and j["verba"] >= 0:
        aplicar(j, {"moral": 6})
    if j["verba"] < 0:
        folha = n_tec(j) * SALARIO_TEC + j["sups"] * SALARIO_SUP
        if -j["verba"] < folha:      # rombo pequeno (menos de uma folha): pesa menos, dá pra reagir
            aplicar(j, {"moral": -8, "qual": -3})
            linhas.append("🔻 <b>Caixa no vermelho.</b> O salário atrasou uns dias. Moral -8, qualidade -3. Ainda dá pra reagir.")
        else:
            aplicar(j, {"moral": -15, "qual": -5})
            linhas.append("🔻 <b>Caixa no vermelho.</b> O salário atrasou. Moral -15, qualidade -5.")

    j["mes"] += 1
    j["invest"] = 0
    agora = [b for b in j["bombas"] if b["mes"] <= j["mes"]]
    if any(b.get("relatorio") for b in agora):
        # a auditoria de relatórios é uma só: quando ela vem, pega TUDO o que está pendente e zera a conta,
        # pra não voltar meses depois cobrando os mesmos erros de novo
        ja = {id(b) for b in agora}
        agora += [b for b in j["bombas"] if b.get("relatorio") and id(b) not in ja]
        n_rel = sum(1 for b in agora if b.get("relatorio"))
        if n_rel > 1:
            linhas.append("💥 <b>A Central fechou a conta:</b> a auditoria achou %d relatórios irregulares que você aprovou. "
                          "Daqui pra frente a conta está zerada." % n_rel)
    pegos = {id(b) for b in agora}
    j["bombas"] = [b for b in j["bombas"] if id(b) not in pegos]
    for b in agora:
        aplicar(j, b["ef"])
        linhas.append(b["msg"] + " <b>(%+d de verba)</b>" % b["ef"].get("verba", 0))

    # recuperação: sempre tem caminho de volta
    if j["verba"] < -20000 * escala(j):
        j["verba"] = 0
        aplicar(j, {"moral": 25})
        linhas.append("🛟 A Central fez uma intervenção na regional e zerou a dívida. Respira e recomeça.")
    if j["qual"] < 25:
        aplicar(j, {"qual": 15})
        linhas.append("🛟 A Marta passou o fim de semana arrumando processo com a equipe. Qualidade +15.")
    if j["moral"] < 15:
        aplicar(j, {"moral": 20})

    if j["qual"] >= 95 and j["mes"] > 12:
        trofeu(j, "regional_modelo")
    montar_mes(j)
    return linhas


# ------------------------------------------------------------------ gestão
def contratar_tecnico(j, qtd):
    qtd = max(1, min(int(qtd), 50))
    vagas = teto_tecnicos(j) - n_tec(j)
    if vagas <= 0:
        if n_tec(j) >= VIDAS[j["vida"]]["teto"]:
            raise ValueError("Você chegou no teto dessa regional. Hora de pensar na promoção.")
        raise ValueError("Falta supervisor: cada um gere até %d técnicos." % TEC_POR_SUPERVISOR if j["sups"]
                         else "Sozinho você gere até %d técnicos. Contrate um supervisor." % TEC_SEM_SUPERVISOR)
    qtd = min(qtd, vagas)
    if j["verba"] < qtd * CUSTO_TEC:
        raise ValueError("Verba insuficiente: precisa de %d." % (qtd * CUSTO_TEC))
    j["verba"] -= qtd * CUSTO_TEC
    for _ in range(qtd):
        livres = [t for t in TECNICOS if t not in LENDARIOS and t not in j["techs"]]
        ganhar_tecnico(j, random.choice(livres) if livres else None)
        j["turmas"].append({"cadeia": random.choice(CADEIAS), "mes": 1})
    return "Contratado: %d técnico(s), cada um com uma turma nova de 30 produtores." % qtd


def contratar_supervisor(j):
    maximo = -(-VIDAS[j["vida"]]["teto"] // TEC_POR_SUPERVISOR)
    if j["sups"] >= maximo:
        raise ValueError("Você já tem todos os supervisores dessa regional.")
    custo = CUSTO_SUP * (j["sups"] + 1)
    if j["qual"] < QUAL_SUP:
        raise ValueError("Pra contratar supervisor a qualidade precisa estar em %d%%." % QUAL_SUP)
    if j["moral"] < 40:
        raise ValueError("Pra contratar supervisor a moral precisa estar em 40%.")
    if j["verba"] < custo:
        raise ValueError("Verba insuficiente: precisa de %d." % custo)
    j["verba"] -= custo
    j["sups"] += 1
    return "Supervisor contratado. Agora você pode ter até %d técnicos." % teto_tecnicos(j)


def comprar_veiculo(j):
    if j["veiculo"] + 1 >= len(VEICULOS):
        raise ValueError("Você já tem a melhor frota.")
    v = VEICULOS[j["veiculo"] + 1]
    if j["verba"] < v["preco"]:
        raise ValueError("Verba insuficiente: precisa de %d." % v["preco"])
    j["verba"] -= v["preco"]
    j["veiculo"] += 1
    return "Frota nova: %s. Receita +%d%%." % (v["nome"], v["bonus"])


def comprar_deco(j, item):
    if item not in DECORACAO:
        raise ValueError("Item inválido.")
    if item in j["deco"]:
        raise ValueError("Você já tem esse item.")
    nome, preco = DECORACAO[item]
    if j["verba"] < preco:
        raise ValueError("Verba insuficiente: precisa de %d." % preco)
    j["verba"] -= preco
    j["deco"].append(item)
    return "%s entregue no escritório." % nome


def promover(j, levar):
    if j["vida"] + 1 >= len(VIDAS):
        raise ValueError("Não existe cargo acima de Lenda.")
    if n_tec(j) < VIDAS[j["vida"]]["teto"]:
        raise ValueError("A promoção libera quando você chegar a %d técnicos." % VIDAS[j["vida"]]["teto"])
    if levar not in j["techs"]:
        levar = j["techs"][0] if j["techs"] else None
    time_novo = [levar] if levar else []
    for t in TECNICOS:
        if t not in time_novo and t not in LENDARIOS:
            time_novo.append(t)
    j["vida"] += 1
    comecar_vida(j, time_novo)
    trofeu(j, "promocao")
    if j["vida"] == len(VIDAS) - 1:
        trofeu(j, "lenda_ateg")
    return "Parabéns, %s. Regional nova, problemas novos." % VIDAS[j["vida"]]["titulo"]
