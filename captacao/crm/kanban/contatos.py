"""CRM kanban dos contatos do Instagram (@caulyapp).

Fonte da verdade: contatos.json, nesta pasta. Cada contato é um card com uma etapa.

  python contatos.py montar [--db PASTA]   junta as filas de envio (../../*-fila*.csv) e, se dado, o dump do banco antigo
  python contatos.py caixa RELATORIO.txt    aplica a leitura da caixa de entrada (linhas @|nome|n_nossas|n_dela|ultima_de|data|sinais|resumo)
  python contatos.py resumo                 imprime o funil

Regra de mesclagem: a etapa automática só substitui a atual se o card não foi movido à mão,
ou se a nova etapa está mais à frente no funil. Movimento manual sempre vale.
"""
import csv, glob, json, os, re, sys
from datetime import date, datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
CAPT = os.path.dirname(os.path.dirname(AQUI))
ARQ = os.path.join(AQUI, "contatos.json")          # gerado pela automação (vai para o git)
AJUSTES = os.path.join(AQUI, "ajustes.json")       # o que você muda no navegador (fica só na sua máquina)

# id, nome na coluna, ordem no funil (None = fora do funil)
ETAPAS = [
    ("enviada", "1ª mensagem enviada", 0),
    ("respondeu", "Respondeu a 1ª", 1),
    ("followup", "Sem resposta à 2ª", 2),
    ("conversando", "Conversando", 3),
    ("horario_aceito", "Horário aceito, falta e-mail", 3.5),   # só vira reunião quando ela confirma o e-mail do convite
    ("reuniao", "Reunião marcada", 4),
    ("reuniao_feita", "Reunião feita", 5),
    ("sem_interesse", "Sem interesse", None),
    ("outra_plataforma", "Não usa WebDiet", None),
    ("nao_entregue", "Não entregue", None),
]
RANK = {e: r for e, _, r in ETAPAS}
TERMINAIS = {"sem_interesse", "outra_plataforma", "nao_entregue"}
DATA_INICIO = "2026-10-26"   # o quadro mostra só contatos iniciados a partir desta data
AGORA = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def carregar():
    if os.path.exists(ARQ):
        cs = {c["h"]: c for c in json.load(open(ARQ, encoding="utf-8"))}
        for c in cs.values():
            if c.get("etapa") == "testando":
                c["etapa"] = "reuniao_feita"
        return cs
    return {}


def salvar(cs):
    lista = sorted(cs.values(), key=lambda c: (c.get("enviado_em") or "", c["h"]))
    tmp = ARQ + ".tmp"
    json.dump(lista, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, ARQ)


def carregar_ajustes():
    try:
        return json.load(open(AJUSTES, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def salvar_ajustes(aj):
    tmp = AJUSTES + ".tmp"
    json.dump(aj, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, AJUSTES)


try:
    from zoneinfo import ZoneInfo
    BRT = ZoneInfo("America/Sao_Paulo")
except Exception:  # Windows sem tzdata: usa UTC-3 fixo
    from datetime import timedelta
    BRT = timezone(timedelta(hours=-3))


def hoje_iso():
    """Agora no horário de Brasília (reuniões e conversas são registradas nesse horário)."""
    return datetime.now(BRT).strftime("%Y-%m-%d %H:%M")


# ---------------------------------------------------------------- follow-up
# Cadência por etapa: depois de quantos dias sem resposta sai cada follow-up, e quantos no máximo.
# Esgotados os follow-ups e passado mais um intervalo, o card vai para "Sem interesse" com o motivo "sumiu".
CADENCIA = {
    "followup":    {"intervalo": 5, "max": 2, "tipo": "modelo"},    # mandamos a 2ª e ela não respondeu
    "conversando": {"intervalo": 2, "max": 2, "tipo": "contexto"},  # conversa parada do lado dela
    "enviada":     None,                                            # 1ª mensagem: sem follow-up por enquanto
}


# Textos de follow-up (sem emoji, sem exclamação, "estamos desenvolvendo", "funciona junto com o WebDiet").
# {nome} = primeiro nome. Os de contexto são escritos para cada conversa e ficam no campo rascunho_fu do card.
MODELOS = {
    "fu1": "Oi, {nome}, tudo bem? Passando para saber se ainda faz sentido te mostrar o que estamos desenvolvendo. Funciona junto com o WebDiet e deixa o contexto clínico da paciente ao lado do perfil dela. Te mostro em 15 minutos, qual dia fica bom para você?",
    "fu2": "Oi, {nome}. Última mensagem por aqui para não te incomodar. Se em algum momento quiser ver o contexto clínico da paciente ao lado do perfil dela, junto com o WebDiet, é só responder esta mensagem.",
    "lembrete": "Oi, {nome}, tudo certo para a nossa conversa {quando}? Te mando o link 10 minutos antes.",
    "pedir_email": "Oi, {nome}, para eu te mandar o convite da nossa conversa {quando}, qual é o seu e-mail?",
    "confirmar_email": "Oi, {nome}, te mandei o convite para {quando} no seu e-mail. Consegue aceitar por lá para ficar confirmado?",
    "email_passou": "Oi, {nome}, acabamos não fechando o convite da nossa conversa. Podemos marcar 20 minutos {opcoes}? Se puder, me passa seu e-mail para eu mandar o convite.",
    "remarcar": "Oi, {nome}, não conseguimos nos falar no horário combinado. Quer remarcar? Qual dia e horário ficam melhores para você esta semana?",
}


FOLLOWUPS_ARQ = os.path.join(AQUI, "followups.json")


def carregar_followups():
    try:
        return json.load(open(FOLLOWUPS_ARQ, encoding="utf-8"))
    except (OSError, ValueError):
        return {"fluxos": {}, "limite_dia": 40, "prioridade": []}


FU = carregar_followups()
# passos antigos que contam como passos do fluxo "parou" (FU1/FU2 enviados antes de 10/11)
EQUIV = {"fu1": "p1", "fu2": "p2", "remarcar": "n1"}


def _passo_fluxo(c, fluxo, base, ja):
    """Próximo passo de um fluxo. base = data do evento (última mensagem nossa ou a reunião);
    ja = quantos passos já saíram. Devolve dict de proxima_acao ou None."""
    fl = FU["fluxos"].get(fluxo)
    if not fl:
        return None
    passos = fl["passos"]
    ult = [f for f in c.get("fus") or [] if EQUIV.get(f.get("n"), f.get("n", ""))[:1] == passos[0]["id"][:1]]
    ref = ult[-1]["em"] if ult and ja else base
    dias = _dias(ref)
    if dias is None:
        return None
    if ja >= len(passos):
        falta = 5 - dias if fluxo != "sem_resposta" else 7 - dias
        return {"acao": "encerrar" if falta <= 0 else "aguardar", "fluxo": fluxo,
                "rotulo": (fl["nome"] + ": fim dos follow-ups") if falta <= 0 else f"Aguardando após {passos[-1]['id'].upper()}",
                "vence_em": max(0, falta), "fu_enviados": ja}
    p = passos[ja]
    falta = p["dias"] - dias
    return {"acao": p["id"], "fluxo": fluxo, "rotulo": f"{fl['nome']}: follow-up {ja + 1} de {len(passos)}",
            "vence_em": max(0, falta), "fu_enviados": ja}


def _dias(desde):
    if not desde:
        return None
    try:
        d = datetime.strptime(desde[:10], "%Y-%m-%d").date()
    except ValueError:
        return None
    return (datetime.now(BRT).date() - d).days


FECHO = re.compile(r"^\W*(ok|okay|perfeito|obrigad|show|combinado|beleza|top|certo|fechado|ótimo|otimo|vou analisar|até|ate )", re.I)


def ela_encerrou(c):
    """A última fala dela fecha o assunto (\"perfeito\", \"obrigada, vou analisar\") ou a reunião já está marcada: nada a responder."""
    if c.get("etapa") == "reuniao" and c.get("reuniao_em") and (_dias(c["reuniao_em"]) or 0) <= 0 and c.get("reuniao_status") not in ("nao_compareceu", "desmarcou"):
        return True
    dela = [m for m in c.get("trecho") or [] if m.get("de") == "ela"]
    return bool(dela) and bool(FECHO.match(dela[-1].get("t", "")))


def proxima_acao(c):
    """Calcula o que fazer com o card hoje. Devolve dict com acao, rotulo, dias, fu_enviados, vence_em_dias."""
    e = c.get("etapa")
    dias = _dias(c.get("ultima_em") or c.get("enviado_em"))
    out = {"acao": "", "rotulo": "", "dias": dias, "fu_enviados": 0, "vence_em": None}
    if e in TERMINAIS or e is None:
        return out
    if c.get("ultima_de") == "ela" and e in ("respondeu", "conversando", "reuniao", "followup", "horario_aceito") and not ela_encerrou(c):
        out.update(acao="responder", rotulo="Responder", vence_em=0)
        return out
    if e == "horario_aceito":
        r = c.get("reuniao_em") or ""
        ja = [f for f in c.get("fus") or [] if f.get("n") in ("pedir_email", "confirmar_email", "email_passou")]
        if c.get("email_confirmado") and not c.get("agendado_em"):
            out.update(acao="responder", rotulo="Ela mandou o e-mail: confirmar o agendamento", vence_em=0)
            return out
        if r and r[:16] <= hoje_iso():
            a = "email_passou"
        else:
            a = "confirmar_email" if c.get("email") or c.get("convite_enviado") else "pedir_email"
        if ja and ja[-1]["n"] == a and (_dias(ja[-1]["em"]) or 0) < 2:
            out.update(rotulo="Aguardando o e-mail dela")
        elif len(ja) >= 3:
            out.update(rotulo="Sem confirmação do e-mail após 3 pedidos")
        else:
            out.update(acao=a, rotulo={"pedir_email": "Pedir o e-mail do convite", "confirmar_email": "Pedir para aceitar o convite",
                                       "email_passou": "Horário passou sem e-mail: marcar de novo"}[a], vence_em=0)
        return out
    if e == "reuniao":
        r = c.get("reuniao_em", "")
        st = c.get("reuniao_status")
        if st in ("nao_compareceu", "desmarcou"):
            pre = "n" if st == "nao_compareceu" else "d"
            ja = len([f for f in c.get("fus") or [] if EQUIV.get(f.get("n"), f.get("n", ""))[:1] == pre])
            base = c.get("desmarcou_em") or r or c.get("ultima_em")
            p = _passo_fluxo(c, st, base, ja)
            if p:
                out.update(p)
        elif r and c.get("lembrete_em"):
            pass
        elif r:
            dd = -(_dias(r) or 0)
            out.update(acao="lembrete", rotulo="Lembrete da reunião", vence_em=max(0, dd - 1) if dd >= 1 else 0)
        return out
    if e == "reuniao_feita":
        if c.get("reuniao_status") != "feita":
            out.update(acao="confirmar", rotulo="Confirmar se a reunião aconteceu", vence_em=0)
        return out
    if e == "enviada":
        if (c.get("n_dela") or 0) or c.get("auto_resposta"):
            return out
        ja = len([f for f in c.get("fus") or [] if f.get("n", "").startswith("a")])
        if ja >= 2 and (_dias((c.get("fus") or [{}])[-1].get("em")) or 0) >= 7:
            rec = (datetime.strptime(c["fus"][-1]["em"][:10], "%Y-%m-%d").date() + timedelta(days=FU.get("recontato_dias", 180))).isoformat()
            out.update(rotulo="Recontato em " + rec[8:10] + "/" + rec[5:7] + "/" + rec[:4], recontato_em=rec, fu_enviados=ja)
            return out
        p = _passo_fluxo(c, "sem_resposta", c.get("ultima_em") or c.get("enviado_em"), ja)
        if p:
            if p["acao"] == "encerrar":
                p.update(acao="", rotulo="Aguardando recontato")
            out.update(p)
        return out
    if e in ("followup", "conversando", "respondeu") and "parou" in FU["fluxos"]:
        if (c.get("ultima_de") != "nos" and not ela_encerrou(c)) or dias is None:
            return out
        seguidas = c.get("nossas_seguidas")
        if seguidas is None:
            seguidas = 1 if e in ("conversando", "respondeu") else max(1, (c.get("n_nossas") or 2) - 1)
        p = _passo_fluxo(c, "parou", c.get("ultima_em"), max(0, seguidas - 1))
        if p:
            out.update(p)
        return out
    cad = CADENCIA.get(e)
    if not cad or (c.get("ultima_de") != "nos" and not ela_encerrou(c)) or dias is None:
        return out
    # nossas mensagens seguidas desde a última dela: a 1ª delas é a resposta/2ª mensagem, o resto são follow-ups
    seguidas = c.get("nossas_seguidas")
    if seguidas is None:
        seguidas = 1 if e == "conversando" else max(1, (c.get("n_nossas") or 2) - 1)
    fu = max(0, seguidas - 1)
    out["fu_enviados"] = fu
    falta = cad["intervalo"] - dias
    if fu >= cad["max"]:
        out.update(acao="encerrar" if falta <= 0 else "aguardar", rotulo="Sumiu após os follow-ups" if falta <= 0 else f"Aguardando após FU{fu}", vence_em=max(0, falta))
    else:
        n = fu + 1
        tipo = "de contexto" if cad["tipo"] == "contexto" else ""
        out.update(acao=f"fu{n}", rotulo=(f"Follow-up {n} {tipo}").strip(), vence_em=max(0, falta))
    return out


def primeiro(c):
    return (c.get("primeiro_em") or c.get("enviado_em") or "")[:10]


def agendada(c):
    """Call agendada de verdade (regra do Diego, 11/11): horário proposto, ela mandou o e-mail E nós confirmamos ("agendado").
    O dia do agendamento é agendado_em. Call registrada como feita também conta."""
    return bool(c.get("reuniao_em")) and ((bool(c.get("email_confirmado")) and bool(c.get("agendado_em"))) or c.get("reuniao_status") == "feita")


def regras_de_leitura(c):
    """Regras aplicadas sempre que o quadro é lido (não precisam de ninguém):
    1. Tem data de reunião e ainda não chegou -> Reunião marcada.
    2. A data da reunião já passou -> Reunião feita (exceto se marcada como não compareceu).
    """
    r = c.get("reuniao_em")
    if not r or c.get("etapa") in ("sem_interesse", "outra_plataforma", "nao_entregue"):
        return c
    passou = r[:16] <= hoje_iso()
    if not agendada(c):
        # Regra do Diego (11/11): só é agendada com horário marcado E e-mail do convite confirmado.
        if c.get("etapa") in ("reuniao", "reuniao_feita", "conversando", "respondeu", "followup", "enviada", "horario_aceito", None):
            c["etapa"] = "horario_aceito"
        return c
    if c.get("reuniao_status") in ("nao_compareceu", "desmarcou"):
        alvo = "reuniao"
    elif passou or c.get("reuniao_status") == "feita":
        alvo = "reuniao_feita"
    else:
        alvo = "reuniao"
    if (RANK.get(c.get("etapa")) or 0) < RANK[alvo] or (c.get("etapa") == "reuniao_feita" and alvo == "reuniao" and c.get("reuniao_status") in ("nao_compareceu", "desmarcou")):
        c["etapa"] = alvo
    return c


def visiveis(cs):
    global AGS
    AGS = carregar_agentes()
    import respostas as RESP
    pb = RESP.carregar_playbook()
    livres = RESP.horarios_livres(cs, pb=pb)
    out = {}
    for h, c in cs.items():
        if primeiro(c) < DATA_INICIO:
            continue
        c = regras_de_leitura(c)
        a = proxima_acao(c)
        if a["acao"] == "encerrar" and not c.get("manual"):
            c["etapa"], c["motivo_perda"] = "sem_interesse", {"nao_compareceu": "não compareceu e não remarcou",
                                                              "desmarcou": "desmarcou e não remarcou"}.get(a.get("fluxo"), "sumiu após os follow-ups")
            a = proxima_acao(c)
        c["proxima"] = a
        c["agente"] = agente_de(c, AGS)
        c["texto_fu"] = texto_fu(c, AGS, livres)
        c["rascunho_resp"] = RESP.rascunho(c, cs, pb=pb, livres=livres) if a["acao"] == "responder" else None
        c["flags"] = flags(c)
        out[h] = c
    return out


NOME_ABORDAGEM = {"webdiet-curto": "Curto WebDiet", "engajadas": "Engajadas", "sair": "Quer sair", "cobranca": "Cobrança", "suporte": "Suporte",
                  "recursos": "Recursos", "frias-a": "Frias A", "frias-b": "Frias B", "satisfeitas": "Satisfeitas", "anterior": "Antes das filas"}
ORDEM_FLAG = {
    "Bola com": ["Com a gente", "Com ela", "Reunião marcada", "Sem resposta à 1ª", "Encerrado"],
    "Interesse": ["Quente", "Morno", "Frio", "Não"],
    "O que ela pediu": ["Ver em call", "Testar sozinha", "Entender o que é", "Preço", "Se funciona com o WebDiet", "Dúvida de produto", "Deu horário ou data"],
    "Objeção": ["Preço", "Sem tempo", "Acabou de trocar", "Usa outra ferramenta", "Estudante", "Tem software próprio"],
    "Reunião": ["Horário em negociação", "Falta confirmar e-mail", "Marcada", "Remarcar", "Confirmar se aconteceu", "Feita"],
    "Follow-up": ["Vence hoje", "Nenhum enviado", "FU1 enviado", "FU2 enviado"],
    "Tempo parado": ["0-1 d", "2-4 d", "5-9 d", "10+ d"],
}
# Definição de cada filtro: o que o grupo mede e a regra de cada valor (aparece no painel de filtros e no README)
DEF_FLAG = {
    "Bola com": {"desc": "Quem deve a próxima mensagem.", "valores": {
        "Com a gente": "Ela escreveu por último e pediu algo, ou há reunião para confirmar ou remarcar. Ação nossa hoje.",
        "Com ela": "Nós escrevemos por último, ou a última fala dela só fecha o assunto (\"perfeito\", \"vou analisar\"). Esperamos ou fazemos follow-up.",
        "Reunião marcada": "Há reunião marcada ou que já passou. A conversa segue pela reunião.",
        "Sem resposta à 1ª": "Recebeu só a 1ª mensagem e não respondeu.",
        "Encerrado": "Está em Sem interesse, Não usa WebDiet ou Não entregue."}},
    "Interesse": {"desc": "Temperatura do contato, pelo que ela fez ou disse.", "valores": {
        "Quente": "Tem reunião, pediu para testar, perguntou o preço ou deu dia e horário.",
        "Morno": "Respondeu com interesse (\"sim\", \"quero ver\", \"pode\"), sem pedido concreto.",
        "Frio": "A bola está com ela há 10 dias ou mais.",
        "Não": "Está numa etapa encerrada."}},
    "O que ela pediu": {"desc": "O que aparece nas falas dela. Um contato pode ter vários.", "valores": {
        "Ver em call": "\"quero ver\", \"pode mostrar\", \"topou\", \"aceitou\", \"seria uma call?\".",
        "Testar sozinha": "Pediu link, teste, cadastro ou \"por aqui mesmo\".",
        "Entender o que é": "\"o que seria?\", \"como funciona?\", \"com quem falo?\".",
        "Preço": "Perguntou valor, custo, se é gratuito ou quanto custa.",
        "Se funciona com o WebDiet": "Perguntou se é dentro do WebDiet, se há parceria ou a diferença para ele.",
        "Dúvida de produto": "Cálculo, app do paciente, alimentos, receitas, anotações ou se é uma IA.",
        "Deu horário ou data": "Citou dia da semana, amanhã, um horário ou \"semana que vem\"."}},
    "Objeção": {"desc": "Motivo que trava o sim.", "valores": {
        "Preço": "Comparou com o que já paga ou disse que é caro.",
        "Sem tempo": "Agenda cheia, correria, bebê, trabalha o dia todo.",
        "Acabou de trocar": "Acabou de assinar ou migrar para outra ferramenta.",
        "Usa outra ferramenta": "Está em Não usa WebDiet.",
        "Estudante": "Citou faculdade, formação ou plano de estudante.",
        "Tem software próprio": "Disse que tem o próprio sistema."}},
    "Reunião": {"desc": "Situação da reunião.", "valores": {
        "Horário em negociação": "Em Conversando, com horário proposto ou disponibilidade em aberto.",
        "Falta confirmar e-mail": "Dia e hora aceitos, mas ela ainda não confirmou o e-mail do convite. Ainda não conta como agendada.",
        "Marcada": "Reunião com dia e hora aceitos e e-mail do convite confirmado por ela.",
        "Remarcar": "Ela não compareceu.",
        "Confirmar se aconteceu": "O horário passou e ninguém registrou o resultado.",
        "Feita": "Registrada como feita."}},
    "Follow-up": {"desc": "Cadência: em Sem resposta à 2ª a cada 5 dias, em Conversando após 2 dias parada, no máximo 2.", "valores": {
        "Vence hoje": "O próximo follow-up sai hoje às 18h37, automático.",
        "Nenhum enviado": "Ainda não recebeu follow-up.",
        "FU1 enviado": "Recebeu o 1º follow-up.",
        "FU2 enviado": "Recebeu o 2º; sem resposta em mais 5 dias, vai para Sem interesse."}},
    "Tempo parado": {"desc": "Dias desde a última mensagem, só para quem já respondeu.", "valores": {
        "0-1 d": "Até 1 dia.", "2-4 d": "De 2 a 4 dias.", "5-9 d": "De 5 a 9 dias.", "10+ d": "10 dias ou mais."}},
    "Agente de FU": {"desc": "Qual agente escreve os follow-ups dessa pessoa. A divisão é por sorteio fixo pelo @.", "valores": {}},
    "Ferramenta": {"desc": "Ferramenta que ela usa. WebDiet quando veio das listas de quem usa WebDiet e não disse outra.", "valores": {}},
    "Abordagem": {"desc": "Texto da 1ª mensagem que ela recebeu.", "valores": {}},
}

GRUPOS_FLAG = ["Bola com", "Interesse", "O que ela pediu", "Objeção", "Reunião", "Follow-up", "Agente de FU", "Tempo parado", "Ferramenta", "Abordagem"]
AGS = None
_PEDIU = [
    ("Entender o que é", r"o que seria|como funciona|o que [eé]\b|qual seria o app|seria tipo|com quem fal|o que seria a cauly"),
    ("Preço", r"valor|pre[cç]o|custo|gr[aá]tis|gratuito|quanto"),
    ("Testar sozinha", r"testar|teste|link|cadastr|por aqui mesmo"),
    ("Ver em call", r"quero ver|quero conhecer|pode mostrar|pode apresentar|pediu para mostrar|topou|aceitou|quer agendar|quer ver|seria uma call|boras"),
    ("Se funciona com o WebDiet", r"dentro d[ao] (plataforma do )?webdiet|parceria|diferen[cç]a dele para"),
    ("Dúvida de produto", r"c[aá]lculo|app do paciente|alimentos|receitas|anota|escrever sempre|tipo uma ia"),
    ("Deu horário ou data", r"segunda|ter[cç]a|quarta|quinta|sexta|amanh[aã]|\d{1,2}[h:]\d{0,2}|depois das|semana que vem|de manh[aã]"),
]
_OBJ = [
    ("Preço", r"mesmo valor|j[aá] pago|caro|valor da assinatura"),
    ("Sem tempo", r"agenda (est[aá] )?cheia|correria|beb[eê]|trabalho o dia todo|sem tempo|sem prazo"),
    ("Acabou de trocar", r"acabei de assinar|migrei|migrando|fase de adapta"),
    ("Estudante", r"estudante|forma[cç][aã]o|faculdade"),
    ("Tem software próprio", r"pr[oó]prio software"),
]


def _faixa(d):
    if d is None:
        return None
    return "0-1 d" if d <= 1 else "2-4 d" if d <= 4 else "5-9 d" if d <= 9 else "10+ d"


def flags(c):
    """Etiquetas fixas para filtrar: derivadas da etapa, das datas e das falas dela."""
    e, a = c.get("etapa"), c.get("proxima") or {}
    dela = " ".join(m.get("t", "") for m in (c.get("trecho") or []) if m.get("de") == "ela")
    txt = (dela + " " + (c.get("resumo") or "")).lower()
    sinais = c.get("sinais") or []
    f = {}
    if e in TERMINAIS:
        f["Bola com"] = ["Encerrado"]
    elif e == "enviada" and not (c.get("n_dela") or 0):
        f["Bola com"] = ["Sem resposta à 1ª"]
    elif a.get("acao") in ("responder", "confirmar", "remarcar") or a.get("fluxo") in ("nao_compareceu", "desmarcou"):
        f["Bola com"] = ["Com a gente"]
    elif e in ("reuniao", "reuniao_feita"):
        f["Bola com"] = ["Reunião marcada"]
    else:
        f["Bola com"] = ["Com ela"]
    fx = _faixa(_dias(c.get("ultima_em") or c.get("enviado_em")))
    if fx and e not in TERMINAIS and e != "enviada":
        f["Tempo parado"] = [fx]
    pediu = [n for n, rx in _PEDIU if re.search(rx, txt)]
    if "quer_testar" in sinais and "Testar sozinha" not in pediu:
        pediu.append("Testar sozinha")
    if "pediu_info" in sinais and "Entender o que é" not in pediu:
        pediu.append("Entender o que é")
    if pediu:
        f["O que ela pediu"] = pediu
    obj = [n for n, rx in _OBJ if re.search(rx, txt + " " + (c.get("motivo_perda") or "").lower())]
    if e == "outra_plataforma":
        obj.append("Usa outra ferramenta")
    if obj:
        f["Objeção"] = obj
    if e in ("sem_interesse", "outra_plataforma", "nao_entregue"):
        f["Interesse"] = ["Não"]
    elif e in ("reuniao", "reuniao_feita") or set(pediu) & {"Testar sozinha", "Preço", "Deu horário ou data"}:
        f["Interesse"] = ["Quente"]
    elif (c.get("n_dela") or 0) or e != "enviada":
        f["Interesse"] = ["Frio"] if f["Bola com"] == ["Com ela"] and (_dias(c.get("ultima_em")) or 0) >= 10 else ["Morno"]
    st = c.get("reuniao_status")
    if e == "horario_aceito":
        f["Reunião"] = ["Falta confirmar e-mail"]
    elif e == "reuniao":
        f["Reunião"] = ["Remarcar"] if st in ("nao_compareceu", "desmarcou") else ["Marcada"]
    elif e == "reuniao_feita":
        f["Reunião"] = ["Feita"] if st == "feita" else ["Confirmar se aconteceu"]
    elif e == "conversando" and re.search(r"hor[aá]rio|propusemos|disponibilidade|marcar", (c.get("resumo") or "") + (c.get("o_que_falta") or ""), re.I):
        f["Reunião"] = ["Horário em negociação"]
    if e in ("followup", "conversando"):
        fu = a.get("fu_enviados") or 0
        v = ["Nenhum enviado"] if not fu else [f"FU{fu} enviado"]
        if (a.get("acao", "").startswith("fu") or a.get("fluxo")) and a.get("acao") not in ("", "encerrar", "aguardar") and a.get("vence_em") == 0:
            v.append("Vence hoje")
        f["Follow-up"] = v
    if e in ("followup", "conversando") or c.get("fus"):
        nomes = {a["id"]: a["nome"] for a in (AGS or {"agentes": []})["agentes"]}
        f["Agente de FU"] = [nomes.get(c.get("agente"), c.get("agente") or "")]
    plat = c.get("plataforma")
    f["Ferramenta"] = [plat if plat and plat != "não disse qual" else ("Não disse" if e == "outra_plataforma" else "WebDiet")]
    if c.get("texto"):
        f["Abordagem"] = [NOME_ABORDAGEM.get(c["texto"], c["texto"])]
    return f


AGENTES_ARQ = os.path.join(AQUI, "agentes.json")


def carregar_agentes():
    try:
        return json.load(open(AGENTES_ARQ, encoding="utf-8"))
    except (OSError, ValueError):
        return {"agentes": []}


def agente_de(c, ags=None):
    """Agente que escreve os follow-ups. Fica fixo depois do 1º follow-up enviado; antes disso, sorteio fixo pelo @
    entre os agentes aprovados (assim cada agente recebe uma amostra parecida)."""
    fus = c.get("fus") or []
    if fus:
        return fus[0]["agente"]
    # Em Conversando a conversa já tem contexto: o FU retoma o ponto exato (rascunho), então fica com o Padrão.
    if c.get("etapa") == "conversando":
        return "padrao"
    ativos = [a["id"] for a in (ags or carregar_agentes())["agentes"] if a.get("aprovado")] or ["padrao"]
    import hashlib
    return ativos[int(hashlib.md5(c["h"].encode()).hexdigest(), 16) % len(ativos)]


def _nome(c):
    nome = ((c.get("nome") or "").split(" ") or [""])[0]
    return "" if nome.rstrip(".").lower() in ("dra", "dr", "-") else nome


def _preenche(t, nome, opcoes=""):
    if not nome:
        t = t.replace("Oi, {nome}, tudo bem?", "Oi, tudo bem?").replace("Oi, {nome}.", "Oi.").replace(", {nome}", "").replace("{nome}, ", "")
    return t.replace("{nome}", nome).replace("{opcoes}", opcoes)


def texto_fu(c, ags=None, livres=None):
    """Texto do próximo follow-up: passo do fluxo (followups.json) na variante do agente do contato."""
    ags = ags or carregar_agentes()
    prox = c.get("proxima") or {}
    a = prox.get("acao", "")
    if prox.get("fluxo") and a and a not in ("encerrar", "aguardar"):
        passo = next(p for p in FU["fluxos"][prox["fluxo"]]["passos"] if p["id"] == a)
        if passo.get("usa_rascunho") and c.get("rascunho_fu"):
            return c["rascunho_fu"]
        v = passo["textos"][1 if c.get("agente") == "dor" and len(passo["textos"]) > 1 else 0]
        op = ""
        if "{opcoes}" in v:
            import respostas as RESP
            if livres is None:
                livres = RESP.horarios_livres()
            op = RESP.texto_opcoes(RESP.duas_opcoes(c["h"], livres)) or "nesta semana"
        return _preenche(v, _nome(c), op)
    if a in ("pedir_email", "confirmar_email", "email_passou"):
        import respostas as RESP
        op = ""
        if a == "email_passou":
            if livres is None:
                livres = RESP.horarios_livres()
            op = RESP.texto_opcoes(RESP.duas_opcoes(c["h"], livres)) or "nesta semana"
        quando = ""
        if c.get("reuniao_em"):
            try:
                quando = RESP.falar(datetime.strptime(c["reuniao_em"][:16], "%Y-%m-%d %H:%M"))
            except ValueError:
                pass
        return _preenche(MODELOS[a], _nome(c), op).replace("{quando}", quando).replace("  ", " ").replace(" .", ".")
    if not a.startswith("fu"):
        return ""
    ag = next((x for x in ags["agentes"] if x["id"] == c.get("agente")), None) or ags["agentes"][0]
    if ag["id"] == "padrao" and c.get("rascunho_fu"):
        return c["rascunho_fu"]
    nome = ((c.get("nome") or "").split(" ") or [""])[0]
    nome = "" if nome.rstrip(".").lower() in ("dra", "dr", "-") else nome
    t = ag.get(a, ag.get("fu1", ""))
    return t.replace("Oi, {nome}, tudo bem?", "Oi, tudo bem?") .replace("Oi, {nome}.", "Oi.") if not nome else t.replace("{nome}", nome)


def resultados_agentes(cs):
    """Por agente: pessoas que receberam follow-up, quantas responderam depois do 1º follow-up e quantas marcaram reunião."""
    ags = carregar_agentes()
    out = {a["id"]: {"id": a["id"], "nome": a["nome"], "aprovado": a.get("aprovado", False), "pessoas": 0, "mensagens": 0,
                     "responderam": 0, "reunioes": 0} for a in ags["agentes"]}
    for c in cs.values():
        fus = c.get("fus") or []
        if not fus:
            continue
        r = out.setdefault(fus[0]["agente"], {"id": fus[0]["agente"], "nome": fus[0]["agente"], "aprovado": False,
                                              "pessoas": 0, "mensagens": 0, "responderam": 0, "reunioes": 0})
        r["pessoas"] += 1
        r["mensagens"] += len(fus)
        if (c.get("ultima_de") == "ela" and (c.get("ultima_em") or "") >= fus[0]["em"]) or c.get("respondeu_fu"):
            r["responderam"] += 1
        if c.get("etapa") in ("reuniao", "reuniao_feita"):
            r["reunioes"] += 1
    return list(out.values())


def registrar_fus(rel):
    """Linhas @|agente|fu1 ou fu2|AAAA-MM-DD: follow-ups enviados pela rotina."""
    cs = carregar()
    n = 0
    for l in open(rel, encoding="utf-8"):
        p = [x.strip() for x in l.split("|")]
        if len(p) < 4 or l.startswith("#"):
            continue
        h = achar(cs, p[0])
        if not h:
            continue
        c = cs[h]
        if c.get("ultima_de") == "ela" and c.get("fus"):
            c["respondeu_fu"] = True
        c.setdefault("fus", []).append({"agente": p[1], "n": p[2], "em": p[3]})
        c.update({"ultima_de": "nos", "ultima_em": p[3], "nossas_seguidas": (c.get("nossas_seguidas") or 1) + 1})
        n += 1
    salvar(cs)
    print(n, "follow-ups registrados")
    return cs


def com_ajustes():
    """Contatos com os ajustes manuais por cima. A etapa manual vale, a não ser que a automação
    tenha levado o card mais à frente no funil depois do ajuste."""
    cs, aj = carregar(), carregar_ajustes()
    for h, a in aj.items():
        c = cs.get(h)
        if not c:
            continue
        c = cs[h] = dict(c)
        for k in ("notas", "proximo_passo", "proximo_em", "reuniao_em", "reuniao_status", "lembrete_em", "email_confirmado", "email_confirmado_em", "agendado_em"):
            if a.get(k) is not None:
                c[k] = a[k]
        f = a.get("feito")
        if f and f.get("em", "") >= (c.get("ultima_em") or "")[:10]:
            # mensagem que a gente mandou pelo botão "Feito"; a leitura da caixa com data mais nova vence
            c.update({"ultima_de": "nos", "ultima_em": f["em"], "nossas_seguidas": f["nossas_seguidas"]})
            c.pop("rascunho_fu", None) if f.get("usou_rascunho") else None
        if a.get("etapa"):
            ult_auto = max((x["em"] for x in c.get("historico", []) if x.get("por") == "auto"), default="")
            ra, rm = RANK.get(c.get("etapa")), RANK.get(a["etapa"])
            auto_venceu = ult_auto > a.get("em", "") and ra is not None and (rm is None or ra > rm)
            if not auto_venceu:
                c["etapa"] = a["etapa"]
                c["historico"] = c.get("historico", []) + [{"etapa": a["etapa"], "em": a.get("em", ""), "por": "manual"}]
    return visiveis(cs)


def mover(c, etapa, origem="auto", motivo=""):
    """Muda a etapa respeitando a regra de mesclagem. Devolve True se mudou."""
    atual = c.get("etapa")
    if etapa == atual:
        return False
    if origem == "auto" and c.get("manual") and atual:
        ra, rn = RANK.get(atual), RANK.get(etapa)
        if not (ra is not None and rn is not None and rn > ra):
            return False
    c["etapa"] = etapa
    if etapa in ("reuniao", "reuniao_feita") and not c.get("reuniao_marcada_em"):
        # dia em que a call foi agendada (horário de Brasília); o painel de metas conta por esta data
        c["reuniao_marcada_em"] = hoje_iso()[:10]
    if origem == "manual":
        c["manual"] = True
    c.setdefault("historico", []).append({"etapa": etapa, "em": AGORA(), "por": origem, **({"motivo": motivo} if motivo else {})})
    return True


def montar(db_dir=None):
    cs = carregar()
    nomes = {}
    lj = os.path.join(CAPT, "crm", "leads.json")
    if os.path.exists(lj):
        for l in json.load(open(lj, encoding="utf-8")):
            if l.get("n"):
                nomes[l["h"].lower()] = l["n"]
    # filas de envio: quem recebeu (ou tentou receber) a 1ª mensagem
    for f in sorted(glob.glob(os.path.join(CAPT, "2026-*-fila*.csv"))):
        dia = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f)).group(1)
        rodada = os.path.basename(f).replace(".csv", "").split("fila-")[-1]
        for r in csv.DictReader(open(f, encoding="utf-8")):
            s = r["status"].split(" ")[0]
            if s not in ("enviado", "nao_entregue", "outra_plataforma"):
                continue
            h = r["instagram"].lstrip("@").strip()
            c = cs.setdefault(h, {"h": h})
            c.setdefault("nome", nomes.get(h.lower(), ""))
            c.setdefault("rodada", rodada)
            c.setdefault("ordem", int(r["ordem"]) if r["ordem"].isdigit() else None)
            c.setdefault("texto", r.get("segmento") or "webdiet-curto")
            c.setdefault("enviado_em", dia + "T12:00:00Z")
            if r.get("enviado_em"):  # data real do envio quando difere do dia da fila
                c["enviado_em"] = r["enviado_em"]
            if not c.get("etapa"):
                mover(c, {"enviado": "enviada"}.get(s, s), motivo="fila de envio")
            elif s == "nao_entregue" and c.get("etapa") == "enviada":
                mover(c, "nao_entregue", motivo="fila de envio")
    # banco antigo do CRM (dump do ArtifactData): datas, variante e respostas já registradas
    if db_dir:
        mapa = {"enviado": "enviada", "respondeu": "respondeu", "interessada": "conversando", "reuniao": "reuniao",
                "testando": "reuniao_feita", "outra_plataforma": "outra_plataforma", "nao_entregue": "nao_entregue",
                "sem_interesse": "sem_interesse"}
        for f in glob.glob(os.path.join(db_dir, "*.json")):
            h = os.path.basename(f)[:-5]
            d = json.load(open(f, encoding="utf-8"))
            if d.get("st") == "ja_conversou":
                continue  # já tinha conversa antes da captação: não entra no funil
            c = cs.setdefault(h, {"h": h, "nome": nomes.get(h.lower(), "")})
            if d.get("v"):
                c["texto"] = d["v"]
            if d.get("sent"):
                c["enviado_em"] = d["sent"]
            elif d.get("at") and not c.get("enviado_em"):
                c["primeiro_em"] = d["at"][:10]
            if d.get("resp"):
                if "automática" in d["resp"]:
                    c["auto_resposta"] = True
                else:
                    c["resumo"] = c.get("resumo") or d["resp"]
                    c["n_dela"] = max(c.get("n_dela", 0), 1)
            e = mapa.get(d.get("st"))
            if e and e != "enviada":
                mover(c, e, motivo="CRM anterior")
            elif e and not c.get("etapa"):
                mover(c, e)
    salvar(cs)
    return cs


def classificar(n_nossas, n_dela, ultima, sinais):
    s = set(sinais)
    if "nao_pode_receber" in s and n_nossas <= 1:
        return "nao_entregue"         # o aviso do Instagram conta como mensagem dela, mas é a abertura que voltou
    if "reuniao_feita" in s:
        return "reuniao_feita"
    if "reuniao_marcada" in s:
        return "horario_aceito"   # vira reunião só com o e-mail do convite confirmado (regra de 11/11)
    if any(x.startswith("outra_plataforma") for x in s):
        return "outra_plataforma"
    if "sem_interesse" in s or "nao_nutri" in s:
        return "sem_interesse"
    if n_dela == 0 or s == {"automatica"}:
        return "enviada"
    if n_nossas <= 1:
        return "respondeu"            # ela respondeu e a gente ainda não mandou a 2ª
    if ultima == "nos":
        return "conversando" if n_dela >= 2 else "followup"
    return "conversando"              # ela respondeu à nossa 2ª


def caixa(rel):
    cs = carregar()
    novos, mudou = [], []
    for linha in open(rel, encoding="utf-8"):
        p = [x.strip() for x in linha.rstrip("\n").split("|")]
        if len(p) < 7 or not p[0].lstrip("@"):
            continue
        h = p[0].lstrip("@")
        if h.startswith("(") or " " in h:
            # conversa sem @ visível (conta apagada ou "Usuário do Instagram"): id estável pelo nome e data
            base = p[1] if p[1] not in ("", "-") else "usuario"
            h = "sem-arroba-" + re.sub(r"[^a-z0-9]+", "-", (base + "-" + p[5]).lower()).strip("-")
        try:
            nn, nd = int(re.sub(r"\D", "", p[2]) or 0), int(re.sub(r"\D", "", p[3]) or 0)
        except ValueError:
            continue
        ultima = "nos" if p[4].lower().startswith("n") else "ela"
        sinais = [x.strip() for x in p[6].split(",") if x.strip()]
        c = cs.get(h)
        if not c:
            # conversa fora das filas (ex.: já existia): entra marcada como origem caixa
            c = cs[h] = {"h": h, "nome": p[1] if p[1] != "-" else "", "rodada": "caixa", "texto": "anterior", "enviado_em": ""}
            novos.append(h)
        if p[1] and not c.get("nome"):
            c["nome"] = p[1]
        c.update({"n_nossas": nn, "n_dela": nd, "ultima_de": ultima, "ultima_em": p[5] if re.match(r"\d{4}-\d{2}-\d{2}$", p[5]) else c.get("ultima_em", ""), "sinais": sinais,
                  "resumo": p[7] if len(p) > 7 and p[7] else c.get("resumo", ""), "lido_em": AGORA()})
        if "email_confirmado" in sinais and not c.get("email_confirmado"):
            marcar_email(c, p[5] if re.match(r"\d{4}-\d{2}-\d{2}$", p[5]) else "sim")
        if "automatica" in sinais:
            c["auto_resposta"] = True
        plat = [x.split(":", 1)[1] for x in sinais if x.startswith("outra_plataforma:")]
        if plat:
            c["plataforma"] = plat[0].capitalize() if plat[0].isupper() else (plat[0] if plat[0] not in ("?", "") else "não disse qual")
        if mover(c, classificar(nn, nd, ultima, sinais), motivo="leitura da caixa"):
            mudou.append(h)
    salvar(cs)
    print(f"{len(mudou)} cards mudaram de etapa, {len(novos)} contatos novos vindos da caixa")
    return cs


def datas(rel):
    """@|AAAA-MM-DD : data da primeira mensagem da conversa."""
    cs = carregar()
    n = 0
    for l in open(rel, encoding="utf-8"):
        p = [x.strip() for x in l.split("|")]
        if len(p) >= 2 and re.match(r"\d{4}-\d{2}-\d{2}", p[1]):
            h = achar(cs, p[0])
            if h:
                cs[h]["primeiro_em"] = p[1][:10]
                n += 1
    salvar(cs)
    print(n, "datas aplicadas")
    return cs


def achar(cs, chave):
    k = chave.strip().lstrip("@")
    if k in cs:
        return k
    kl = k.lower()
    for h, c in cs.items():
        if (c.get("nome") or "").lower() == kl or kl in h.lower() and len(kl) > 4:
            return h
    return None


def marcar_email(c, v):
    """Registra se ela confirmou o e-mail do convite (sim, nao ou AAAA-MM-DD)."""
    v = v.strip().lower()
    if v in ("nao", "não", "n"):
        c["email_confirmado"] = False
        c.pop("email_confirmado_em", None)
    elif re.match(r"\d{4}-\d{2}-\d{2}$", v) or v in ("sim", "s"):
        c["email_confirmado"] = True
        c["email_confirmado_em"] = v if v[:1].isdigit() else (c.get("email_confirmado_em") or hoje_iso()[:10])


def reunioes(rel):
    """@ ou nome|AAAA-MM-DD HH:MM da call|marcada/feita/nao_compareceu/desmarcou/remarcar|fonte|obs|proposta_em|email|agendado_em
    proposta_em: primeira menção a horário, de qualquer lado (só informação). email: dia em que ela mandou o e-mail, "sim", "nao"/"falta"
    ou "enviado". agendado_em: dia da nossa resposta depois do e-mail ("marcado", "feito", "agendado", "convite enviado").
    REGRA (Diego, 11/11): só é AGENDADA com os três passos; o dia do agendamento é agendado_em (ver painel/coleta-calls.md).
    Remarcação mantém as datas do agendamento e só troca reuniao_em."""
    cs = carregar()
    sem = []
    data = lambda x: x if re.match(r"\d{4}-\d{2}-\d{2}$", x or "") else ""
    for l in open(rel, encoding="utf-8"):
        if l.startswith("#"):
            continue
        p = [x.strip() for x in l.rstrip("\n").split("|")]
        if len(p) < 3 or not re.match(r"\d{4}-\d{2}-\d{2}", p[1]):
            continue
        h = achar(cs, p[0])
        if not h:
            sem.append(p[0])
            continue
        c = cs[h]
        c["reuniao_em"] = p[1][:16]
        if p[2] == "desmarcou" and c.get("reuniao_status") != "desmarcou":
            c["desmarcou_em"] = hoje_iso()[:10]
        c["reuniao_status"] = p[2]
        if len(p) > 4 and p[4]:
            c["reuniao_obs"] = p[4]
        if len(p) > 5 and data(p[5]):
            c["proposta_em"] = p[5]
        if len(p) > 6 and p[6]:
            if p[6].lower() == "enviado":
                c["convite_enviado"] = True
            else:
                marcar_email(c, {"confirmado": "sim", "falta": "nao", "pediu": "nao"}.get(p[6].lower(), p[6]))
        if len(p) > 7 and data(p[7]):
            c["agendado_em"] = p[7]
        if agendada(c):
            mover(c, "reuniao_feita" if p[2] == "feita" else "reuniao", motivo="reunião encontrada (" + (p[3] if len(p) > 3 else "") + ")")
            c["reuniao_marcada_em"] = c.get("agendado_em") or c.get("email_confirmado_em") or c.get("reuniao_marcada_em") or hoje_iso()[:10]
        else:
            mover(c, "horario_aceito", motivo="horário proposto, falta e-mail ou nossa confirmação (" + (p[3] if len(p) > 3 else "") + ")")
            c.pop("reuniao_marcada_em", None)
    salvar(cs)
    print("reuniões sem contato no quadro:", sem)
    return cs


def contexto(rel):
    """@|data_ultima|ultima_de|nossas_seguidas|ultima_nossa|ultima_dela|o_que_falta|rascunho"""
    cs = carregar()
    n, sem = 0, []
    for l in open(rel, encoding="utf-8"):
        if l.startswith("#"):
            continue
        p = [x.strip() for x in l.rstrip("\n").split("|")]
        if len(p) < 7:
            continue
        h = achar(cs, p[0])
        if not h:
            sem.append(p[0]); continue
        c = cs[h]
        de = "ela" if p[2].lower().startswith("e") else "nos"
        nossa = {"de": "nos", "t": p[4], "em": ""}
        dela = {"de": "ela", "t": p[5], "em": ""}
        trecho = [m for m in ([nossa, dela] if de == "ela" else [dela, nossa]) if m["t"] not in ("", "-")]
        trecho[-1]["em"] = p[1]
        c.update({"ultima_de": de, "trecho": trecho, "o_que_falta": p[6], "contexto_em": AGORA()})
        if re.match(r"\d{4}-\d{2}-\d{2}$", p[1]) and p[1] >= (c.get("ultima_em") or ""):
            c["ultima_em"] = p[1]
        if p[3].isdigit():
            c["nossas_seguidas"] = int(p[3]) if de == "nos" else 0
        rasc = p[7] if len(p) > 7 else ""
        if rasc:
            c["rascunho_fu"] = rasc
        else:
            c.pop("rascunho_fu", None)
        if c.get("etapa") == "enviada":
            mover(c, "respondeu", motivo="leitura do contexto")
        n += 1
    salvar(cs)
    print(n, "contextos aplicados; sem card:", sem)
    return cs


def funil(cs):
    """Dois jeitos de contar:
    - por_etapa: onde cada card ESTÁ agora (o número no topo de cada coluna).
    - passos: quantos PASSARAM por cada passo do funil (acumulado). Quem respondeu a 1ª e hoje está em
      Conversando conta em "Responderam a 1ª" e também em "Responderam a 2ª". Por isso os passos são maiores que as colunas.
    Cada passo traz a composição por etapa atual, para fechar a conta."""
    lista = list(cs.values())
    nomes = {e: n for e, n, _ in ETAPAS}
    ent = [c for c in lista if c.get("etapa") != "nao_entregue"]
    reu = ("reuniao", "reuniao_feita")
    r1 = [c for c in ent if ((c.get("n_dela") or 0) >= 1 and c.get("etapa") != "enviada") or c.get("etapa") in reu]
    s2 = [c for c in r1 if (c.get("n_nossas") or 0) >= 2 or (RANK.get(c.get("etapa") or "") or -1) >= 2 or c.get("etapa") in reu]
    r2 = [c for c in s2 if (c.get("n_dela") or 0) >= 2 or c.get("etapa") in ("conversando", "reuniao", "reuniao_feita")]
    rm = [c for c in lista if c.get("etapa") in ("reuniao", "reuniao_feita") or c.get("reuniao_em")]
    rf = [c for c in lista if c.get("etapa") == "reuniao_feita"]
    conta = lambda e: sum(1 for c in lista if c.get("etapa") == e)

    def comp(grupo):
        d = {}
        for c in grupo:
            d[c.get("etapa")] = d.get(c.get("etapa"), 0) + 1
        return [{"etapa": e, "nome": nomes.get(e, e), "n": d[e]} for e, _, _ in ETAPAS if d.get(e)]
    passos = [("abordadas", "Abordadas", lista), ("entregues", "Entregues", ent), ("responderam_1a", "Responderam a 1ª", r1),
              ("receberam_2a", "Receberam a 2ª", s2), ("responderam_2a", "Responderam a 2ª", r2),
              ("reunioes", "Reunião marcada", rm), ("reunioes_feitas", "Reunião feita", rf)]
    out = {k: len(g) for k, _, g in passos}
    out["passos"] = [{"id": k, "nome": n, "n": len(g), "composicao": comp(g)} for k, n, g in passos]
    out.update({"nao_usam_webdiet": conta("outra_plataforma"), "sem_interesse": conta("sem_interesse"),
                "nao_entregues": conta("nao_entregue"), "auto_resposta": sum(1 for c in lista if c.get("auto_resposta")),
                "por_etapa": {e: conta(e) for e, _, _ in ETAPAS}})
    return out

def exportar(destino):
    """CSV pronto para importar no Notion: uma linha por contato visível."""
    import csv as _csv
    nomes = {e: n for e, n, _ in ETAPAS}
    with open(destino, "w", encoding="utf-8", newline="") as f:
        w = _csv.writer(f)
        w.writerow(["Instagram", "Nome", "Etapa", "Abordagem", "Primeira mensagem", "Última mensagem", "Última de",
                    "Dias sem resposta", "Follow-ups enviados", "Próxima ação", "Vence em (dias)", "Reunião",
                    "Situação da reunião", "Plataforma", "Motivo da perda", "Resumo", "Perfil"] + GRUPOS_FLAG)
        for c in sorted(com_ajustes().values(), key=lambda c: (RANK.get(c.get("etapa")) is None, primeiro(c) or "")):
            p = c.get("proxima") or {}
            w.writerow(["@" + c["h"], c.get("nome", ""), nomes.get(c.get("etapa"), c.get("etapa")), c.get("texto", ""),
                        primeiro(c) or "", c.get("ultima_em", ""), c.get("ultima_de", ""), p.get("dias", ""),
                        p.get("fu_enviados", ""), p.get("rotulo", ""), p.get("vence_em", ""), c.get("reuniao_em", ""),
                        c.get("reuniao_status", ""), c.get("plataforma", ""), c.get("motivo_perda", ""), c.get("resumo", ""),
                        "https://instagram.com/" + c["h"]] + [", ".join(c.get("flags", {}).get(g, [])) for g in GRUPOS_FLAG])


def fila_fu(cs=None, limite=None):
    """Follow-ups que vencem hoje, na ordem de prioridade do plano, até o limite do dia.
    Saída para o PC: @|acao|fluxo|texto."""
    vs = visiveis(cs or com_ajustes())
    ordem = {f: i + 1 for i, f in enumerate(FU.get("prioridade", []))}
    ordem["email"] = 0
    due = [c for c in vs.values() if ((c.get("proxima") or {}).get("fluxo") or (c.get("proxima") or {}).get("acao") in ("pedir_email", "confirmar_email", "email_passou"))
           and c["proxima"].get("acao") not in ("", "encerrar", "aguardar") and c["proxima"].get("vence_em") == 0 and c.get("texto_fu")]
    for c in due:
        c["proxima"].setdefault("fluxo", "email")
    due.sort(key=lambda c: (ordem.get(c["proxima"]["fluxo"], 9), -(int((c.get("ultima_em") or c.get("enviado_em") or "0")[:10].replace("-", "") or 0))))
    return due[: limite or FU.get("limite_dia", 100)], len(due)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "fila_fu":
        lim = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else None
        fila, total = fila_fu(limite=lim)
        for c in fila:
            print(f"@{c['h']}|{c['proxima']['acao']}|{c['proxima']['fluxo']}|{c['texto_fu']}")
        print(f"# {len(fila)} de {total} follow-ups vencidos hoje", file=sys.stderr)
        sys.exit(0)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "resumo"
    if cmd == "montar":
        db = sys.argv[sys.argv.index("--db") + 1] if "--db" in sys.argv else None
        cs = montar(db)
    elif cmd == "caixa":
        cs = caixa(sys.argv[2])
    elif cmd == "datas":
        cs = datas(sys.argv[2])
    elif cmd == "reunioes":
        cs = reunioes(sys.argv[2])
    elif cmd == "contexto":
        cs = contexto(sys.argv[2])
    elif cmd == "fus":
        cs = registrar_fus(sys.argv[2])
    elif cmd == "exportar":
        exportar(sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, "contatos-notion.csv"))
        sys.exit(0)
    else:
        cs = carregar()
    print(json.dumps(funil(visiveis(cs)), ensure_ascii=False, indent=1))
