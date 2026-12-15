"""Motor da conversa no direct depois da abertura (pedido do Diego, 17/11).

Fluxo: abertura > 2ª mensagem padrão > um horário livre da agenda (sempre o próximo dia útil) > e-mail > convite.
Negativa = agradecer e encerrar. Pedido fora de seg-sex 9h-18h = alerta ao Diego. Textos em fluxo-conversa.json.

Entrada (rodada.txt), um bloco por conversa, separado por linha em branco:
    @perfil|Nome
    nos|AAAA-MM-DD HH:MM|texto
    ela|AAAA-MM-DD HH:MM|texto
Saída, uma linha por conversa:
    @perfil|ACAO|passo|texto ou motivo
    ACAO: ENVIAR (mandar o texto), CONVITE (criar o convite na agenda; o e-mail fica só na conversa),
          ALERTA (Diego decide), HUMANO (Diego ou Monize), ESPERAR, ENCERRADA,
          REENVIAR (convite não chegou: pedir à nuvem REENVIAR|@perfil|Nome|horário, trocar {link} pelo link devolvido e mandar).
    Quem faltou à call não recebe mensagem automática: fica no 1x1 (Diego 17/11).

  python conversa.py rodada rodada.txt [--agora "2026-11-17 10:00"]   decide a próxima mensagem de cada conversa
  python conversa.py livres [--agora ...]                               próximos horários livres (agenda + reservas)
  python conversa.py teste "texto dela" [passo]                          como o motor lê uma resposta

Agenda: agenda-ocupada.json (só início e fim dos eventos do calendário contato@cauly.co, sem nomes nem e-mails),
atualizado a cada rodada pela sessão da nuvem pelo conector do Google Calendar. Horário oferecido fica reservado
por algumas horas em reservas.json (reserva_horas). Oferta sem aceite pode ir para até ofertas_por_horario pessoas;
horário aceito (firme) bloqueia de vez. Assim as ofertas não lotam os próximos 3 dias úteis (Diego 17/11).
"""
import hashlib, json, os, re, sys
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
try:
    from zoneinfo import ZoneInfo
    BRT = ZoneInfo("America/Sao_Paulo")
except Exception:
    BRT = timezone(timedelta(hours=-3))

FLUXO = json.load(open(os.path.join(AQUI, "fluxo-conversa.json"), encoding="utf-8"))
OCUP_ARQ = os.path.join(AQUI, "agenda-ocupada.json")
RESERVAS_ARQ = os.path.join(AQUI, "reservas.json")
AG = FLUXO["agenda"]
T = FLUXO["textos"]
DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]

# ----------------------------------------------------------------------------- leitura da mensagem dela
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")
AUTO = re.compile(r"resposta autom[aá]tica|mensagem autom[aá]tica|retornarei|em breve (te )?retorn|obrigad[ao] pelo contato|no momento n[aã]o estou", re.I)
NEG = re.compile(r"n[aã]o tenho interesse|sem interesse|n[aã]o quero|n[aã]o,? obrigad|n[aã]o me interessa|n[aã]o preciso|dispenso|n[aã]o tenho tempo pra isso|n[aã]o faz sentido", re.I)
OUTRO = re.compile(r"dietitian|diet ?studio|gaia|amplinutri|nutrimax|nutri ?system|dieta ?web|dietpro|nutrimetrics|pronutri|easydiet|dietsmart|dietbox|dietpro|diet ?pro|nutrium|dietsystem|avanutri|nutrisoft|nutricloud|numax|nutrabem|calculadora|planilha|excel|\bword\b|no papel|nenhum software|n[aã]o uso nenhum|n[aã]o uso (o )?web ?diet|(uso|utilizo|usando|trabalho com|mudei para|migrei para) (um |uma )?outr[oa]|outro (software|sistema|programa|app)|n[aã]o uso nenhum|n[aã]o uso software|fa[cç]o (a m[aã]o|no papel|no word|no excel)", re.I)
SAINDO = re.compile(r"migra[cç][aã]o|migrando|estou saindo do|vou sair do|trocando de (software|sistema|plataforma)|vou trocar de|mudando de (software|sistema|plataforma)", re.I)
ADIAR = re.compile(r"f[eé]rias|viajando|em viagem|volto (a |na )?semana|licen[cç]a|na volta|quando eu voltar|volto (em|no|na|dia|s[oó])|m[eê]s que vem|pr[oó]ximo m[eê]s|em (dezembro|janeiro|fevereiro|mar[cç]o)|depois do (feriado|carnaval|natal|ano novo)", re.I)
NAO_CHEGOU = re.compile(r"n[aã]o (me )?(chegou|recebi|veio|apareceu|achei|encontrei)|cad[eê] o (convite|link|e-?mail)|n[aã]o t[aá] (chegando|aparecendo)", re.I)
POR_DIRECT = re.compile(r"(me )?cham[ae] (por|aqui)|por aqui mesmo|pelo (direct|insta|instagram)|aqui no (direct|insta)|n[aã]o (tenho|uso|passo|vou passar) (o )?e-?mail|sem e-?mail|por v[ií]deo aqui", re.I)
WEBDIET = re.compile(r"web ?diet", re.I)
NAO_NUTRI = re.compile(r"estudante|ainda (estou|t[oô]) na faculdade|n[aã]o sou nutri|n[aã]o atendo mais", re.I)
RECUSA = re.compile(r"n[aã]o (posso|consigo|d[aá]|vou conseguir)|esse hor[aá]rio n[aã]o|outro hor[aá]rio|tenho (paciente|consulta|atendimento)|estarei atendendo|amanh[aã] n[aã]o|ocupad", re.I)
ACEITA = re.compile(r"^\W*(sim|s|pode( ser)?|pode sim|claro|ok|okay|combinado|fechado|perfeito|[oó]timo|beleza|bora|topo|quero|quero sim|vamos|consigo|d[aá] sim|pode marcar|marcado|show|tranquilo|certo|isso)\b", re.I)
PERGUNTAS = [
    ("sem_tempo", r"mais pra frente|mais para frente|sem tempo|corrid|tumultuad|agenda (est[aá] )?(cheia|apertada)|essa semana n[aã]o|n[aã]o consigo agora|depois eu vejo|ano que vem"),
    ("preco", r"quanto (custa|é|e|fica)|valor|pre[cç]o|mensalidade|assinatura|pago|gr[aá]tis|gratuito"),
    ("whatsapp", r"whats|zap|wpp|meu n[uú]mero|telefone"),
    ("dentro", r"dentro do web ?diet|parceria|[eé] do web ?diet|integra|substitu|trocar de sistema|precis[ao] (sair|trocar)"),
    ("quem", r"s[aã]o novos|quem s[aã]o|com quem (eu )?falo|quem (é|e) voc|[eé] rob[oô]|de onde"),
    ("duracao", r"q(uan)?to tempo|leva quanto|dura[cç][aã]o|quantos minutos|demora muito|[eé] r[aá]pid"),
    # pedido de explicação do produto = o_que_e, que explica de fato (Vinícius, 19/11); como_e fica com a logística da call
    ("o_que_e", r"o que (seria|[eé])\b|como funciona|como seria|qual (seria )?o app|explica|do que se trata|seria o que|entender melhor|faz sentido"),
    ("como_e", r"[eé] online|por v[ií]deo|como [eé] a (call|chamada|reuni)"),
]
DIA_RE = r"(hoje|amanh[aã]|segunda|ter[cç]a|quarta|quinta|sexta|s[aá]bado|domingo)"
HORA_RE = r"(?<![\d/])(\d{1,2})\s*(?:h|:|hrs?|horas)\s*(\d{2})?"


def proposta(txt, agora):
    """'quinta às 14h', 'amanhã 10:30', 'pode ser 16h?' -> (datetime | None, citou_dia_ou_turno)."""
    t = re.sub(r"\b(bo[am]\s+(dia|tarde|terde|noite)|boa\s+semana)\b", " ", txt.lower())   # saudação não é pedido de turno
    dias_citados = [m for m in re.finditer(DIA_RE, t) if not re.match(r"\s*(eu )?n[aã]o", t[m.end():])]
    md, mh = (dias_citados[-1] if dias_citados else None), re.search(HORA_RE, t)   # "hoje não, pode ser amanhã" = amanhã
    turno = re.search(r"de manh[aã]|pela manh[aã]|[aà] tarde|pela tarde|[aà] noite|fim de semana|s[aá]bado|domingo", t)
    if not md and not mh:
        return None, bool(turno)
    d = agora.date()
    if md:
        w = md.group(1).replace("ç", "c").replace("ã", "a").replace("á", "a")
        if w.startswith("amanh"):
            d += timedelta(days=1)
        elif w != "hoje":
            alvo = ["segunda", "terca", "quarta", "quinta", "sexta", "sabado", "domingo"].index(w)
            d += timedelta(days=(alvo - d.weekday()) % 7 or 7)
    if not mh:
        return datetime(d.year, d.month, d.day, tzinfo=BRT), True
    h, m = int(mh.group(1)), int(mh.group(2) or 0)
    if h < 7:
        h += 12
    if h > 23 or m > 59:
        return None, True
    if not md and datetime(d.year, d.month, d.day, h, m, tzinfo=BRT) <= agora:
        d += timedelta(days=1)
    return datetime(d.year, d.month, d.day, h, m, tzinfo=BRT), True


def ler(txt, agora=None):
    """Classifica a mensagem dela. Devolve (tipo, extra)."""
    agora = agora or datetime.now(BRT)
    t = (txt or "").strip()
    if not t:
        return "vazia", None
    if AUTO.search(t):
        return "auto", None
    if EMAIL.search(t):
        return "email", None          # o endereço nunca sai daqui: só o tipo
    if NAO_CHEGOU.search(t):
        return "nao_chegou", None
    if POR_DIRECT.search(t):
        return "por_direct", None     # call é sempre pelo Meet com convite: pedir o e-mail
    if SAINDO.search(t):
        return "saindo", None         # grupo D: decisão do Diego
    if ADIAR.search(t) and not NEG.search(t):
        return "adiar", None
    if NEG.search(t):
        return "negativa", None
    if NAO_NUTRI.search(t):
        return "nao_nutri", None
    if re.search(r"dentro do web ?diet", t, re.I):
        return "pergunta", "dentro"   # "seria dentro do webdiet? já uso outras 2 plataformas" (Thiago, 19/11)
    if OUTRO.search(t):
        return "outro_software", None
    dt, citou = proposta(t, agora)
    if dt and dt.hour + dt.minute:
        return "propoe", dt
    rec = RECUSA.search(t)
    if rec and not re.search(DIA_RE, t[rec.end():].lower()):   # "amanhã esse horário não consigo" = recusa, não pedido de dia
        return "recusa", dt
    if (dt or citou) and not re.search(r"(amanh[aã]|segunda|ter[cç]a|quarta|quinta|sexta) n[aã]o", t, re.I):
        return "propoe_dia", dt
    if RECUSA.search(t):
        return "recusa", dt
    if re.search(r"\b(qual|que|quais)\s+(o\s+)?hor[aá]rios?\b|\bquando\s+(seria|pode ser|podemos|vai ser)\b", t, re.I):
        return "aceita", None     # Diego: "Qual horário?" = aceite, a resposta é a oferta (18/11)
    for k, rx in PERGUNTAS:
        if re.search(rx, t, re.I):
            return "pergunta", k
    if WEBDIET.search(t):
        return "webdiet", None
    if ACEITA.search(t) or re.search(r"\b(sim|claro|pode ser|quero|tenho interesse|me mostra|gostaria|interessante|interessei|me interessa|legal|bacana|adoraria)\b", t, re.I):
        return "aceita", None
    return "outro", None


# ----------------------------------------------------------------------------- agenda
def _carregar(arq, padrao):
    try:
        return json.load(open(arq, encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def ocupados():
    """Intervalos ocupados: eventos da agenda (com a folga) + reservas ativas."""
    occ = []
    folga = timedelta(minutes=AG["folga_min"])
    for a, b in _carregar(OCUP_ARQ, {"eventos": []}).get("eventos", []):
        ini, fim = datetime.fromisoformat(a), datetime.fromisoformat(b)
        ini = ini if ini.tzinfo else ini.replace(tzinfo=BRT)
        fim = fim if fim.tzinfo else fim.replace(tzinfo=BRT)
        occ.append((ini - folga, fim + folga))
    return occ


def reservas(agora):
    rs = _carregar(RESERVAS_ARQ, {})
    return {k: v for k, v in rs.items() if v.get("firme") or datetime.fromisoformat(v["ate"]) > agora}


def reservar(slot, h, agora, firme=False):
    rs = reservas(agora)
    for k in [k for k, v in rs.items() if v["h"] == h and not v.get("firme")]:
        del rs[k]
    rs[slot.strftime("%Y-%m-%d %H:%M") + "|" + h] = {  # chave por horário E pessoa: duas ofertas no mesmo horário não se sobrescrevem
       "h": h, "ate": (agora + timedelta(hours=AG["reserva_horas"])).isoformat(timespec="minutes"), "firme": firme}
    json.dump(rs, open(RESERVAS_ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)


def livre(dt, agora, h=None, so_firmes=False):
    """O horário cabe na regra (seg-sex 9h-18h), na agenda e nas reservas de outras pessoas?"""
    dur = timedelta(minutes=AG["duracao_min"])
    if dt.weekday() not in AG["dias"] or dt.date().isoformat() in _carregar(OCUP_ARQ, {}).get("feriados", []):
        return False
    m = dt.hour * 60 + dt.minute
    h0, h1 = [int(x[:2]) * 60 + int(x[3:]) for x in (AG["inicio"], AG["fim"])]
    if m < h0 or m + AG["duracao_min"] > h1 or dt < agora + timedelta(hours=2):
        return False
    if any(dt < b and a < dt + dur for a, b in ocupados()):
        return False
    folga = timedelta(minutes=AG["folga_min"])
    ofertas = 0   # horários só oferecidos (sem aceite): até AG["ofertas_por_horario"] pessoas no mesmo horário (Diego 17/11: maximizar marcações)
    for k, v in reservas(agora).items():
        if v["h"] == h or (so_firmes and not v.get("firme")):
            continue
        r = datetime.strptime(k.split("|")[0], "%Y-%m-%d %H:%M").replace(tzinfo=BRT)
        if dt < r + dur + folga and r - folga < dt + dur:
            if v.get("firme"):
                return False
            ofertas += 1
    return ofertas < AG.get("ofertas_por_horario", 1)


def dentro_da_regra(dt):
    m = dt.hour * 60 + dt.minute
    return dt.weekday() in AG["dias"] and 9 * 60 <= m and m + AG["duracao_min"] <= 18 * 60


def livres(agora, h=None, dias=5, a_partir=None):
    out, d = [], (a_partir or (agora + timedelta(days=1))).date()
    passo = timedelta(minutes=AG["grade_min"])
    while len({x.date() for x in out}) < dias and d < agora.date() + timedelta(days=21):
        if d.weekday() in AG["dias"]:
            dt = datetime(d.year, d.month, d.day, 9, tzinfo=BRT)
            while dt.hour < 18:
                if livre(dt, agora, h):
                    out.append(dt)
                dt += passo
        d += timedelta(days=1)
    return out


def escolher(agora, h, evitar=None, a_partir=None, turno=None, perto=None, depois=None):
    """Um horário: o próximo dia útil com vaga (amanhã primeiro), variando a hora pelo @ para espalhar as calls.
    turno = "manha"/"tarde" quando ela pediu; perto = horário que ela pediu e está ocupado (pega o livre mais próximo)."""
    cand = [x for x in livres(agora, h, dias=3, a_partir=a_partir) if not evitar or x.date() != evitar.date() or abs((x - evitar).total_seconds()) > 3600]
    if depois:   # "só posso depois das 10h" = primeiro livre a partir de 10h15 naquele dia (Tatiana, 19/11)
        cand = [x for x in cand if x >= depois]
    if turno:
        cand = [x for x in cand if (x.hour < 12 if turno == "manha" else x.hour >= 13)] or cand   # tarde = a partir das 13h (18/11)
    if perto:   # Diego 18/11 12h32: o horário que ela pediu está ocupado = o livre mais próximo dele
        perto_cand = [x for x in livres(agora, h, dias=3, a_partir=perto.replace(hour=0, minute=0)) if x >= agora] or cand
        if perto_cand:
            return min(perto_cand, key=lambda x: abs((x - perto).total_seconds()))
    if not cand:
        return None
    return min(cand)   # Diego 18/11 12h32: sempre o horário livre mais cedo (sem sortear hora pelo @)


def falar(dt, agora):
    dia = "hoje" if dt.date() == agora.date() else "amanhã" if dt.date() == agora.date() + timedelta(days=1) else DIAS[dt.weekday()]
    return f"{dia} às {dt.hour}h" + (f"{dt.minute:02d}" if dt.minute else "")


# ----------------------------------------------------------------------------- estado da conversa
MARCAS = [  # como reconhecer o nosso último passo pelo texto (vale também para conversas tocadas à mão)
    ("lista_de_espera", r"separei um guia|avisada quando abrirmos|deixar seu nome aqui|desenvolvemos um guia|formul[aá]rio no final do guia|no final do guia tem (o|um) formul|separei este material"),
    ("convite", r"enviei o convite|enviei para|enviado|convite enviado|te mandei o convite|marcad[oa] aqui|agendad[oa]|link da chamada"),
    ("gostando", r"tem gostado de usar"),
    ("fechamento", r"vou parar por aqui|deixo por aqui|paro por aqui|fica o convite em aberto"),
    ("agradecer", r"obrigad[oa] pela resposta|aguardo o seu retorno|obrigad[oa] pela aten[cç][aã]o|obrigad[oa] por responder|bom trabalho por a[ií]|se mudar de ideia"),
    ("pedir_email", r"e-?mail"),
    ("abertura", r"vi que voc[eê] usa|qual software|qual plataforma|separamos|vi seu coment[aá]rio"),
    ("oferta", r"voc[eê] poderia|poderia ser|teria disponibilidade|que horas|qual hor[aá]rio|disponibilidade|consegue (hoje|amanh)|teria (agenda|15|uns)|(hoje|amanh[aã]|segunda|ter[cç]a|quarta|quinta|sexta)\??\s*$|consigo (hoje|amanh[aã]|segunda|ter[cç]a|quarta|quinta|sexta)|pode ser (hoje|amanh[aã]|segunda|ter[cç]a|quarta|quinta|sexta)|(hoje|amanh[aã]|segunda|ter[cç]a|quarta|quinta|sexta) [aà]s \d|[aà]s \d{1,2}h"),
    ("segunda", r"estamos escolhendo|te proporia|explicando melhor|monizearabadgi|toparia falar|estamos desenvolvendo|funciona junto com o web ?diet|contexto cl[ií]nico|ao lado do perfil|ladinho"),
]


# ----------------------------------------------------------------------------- quem escreveu: motor ou pessoa
INICIO_MOTOR = datetime(2026, 11, 17, tzinfo=BRT)   # antes disso as mensagens eram de modelos antigos


def _norm(t):
    return re.sub(r"\s+", " ", (t or "").replace("\\n", " ").replace("❤", "")).strip().lower()


def _padroes():
    """Todos os textos que o motor ou a fila do dia mandam, com as variáveis viradas em curinga."""
    F = FLUXO["followups"]
    txts = list(T.values()) + [F["fechamento"], FLUXO.get("abertura_software", "")]
    txts += [p["texto"] for k, v in F.items() if isinstance(v, dict) for p in v.get("passos", []) if p["texto"] != "fechamento"]
    txts += ["Oi, tudo bem? Vi que você usa o WebDiet. Estamos desenvolvendo algo que funciona junto com ele e mostra o contexto clínico da paciente ao lado do perfil dela. Quer ver?",
             "Para eu te mandar o convite com o link da chamada de {quando}, pode me passar o seu e-mail?",
             "{dia} não tenho mais horário livre. Pode ser {quando}?", "{dia} é feriado para a gente. Pode ser {quando}?"]
    out = []
    for t in txts:
        # cada balão (||) e também cada linha de um balão: o PC às vezes manda um texto de 2 linhas em 2 balões (18/11)
        partes = [b for x in t.split("||") for b in [x] + (x.split("\n") if "\n" in x else [])]
        for b in partes:
            b = _norm(b)
            if not b:
                continue
            rx = re.escape(b)
            rx = re.sub(r"\\\{[a-z_]+\\\}", ".{0,200}?", rx)
            rx = rx.replace("oi,\\ .{0,200}?!", "oi(,\\ .{0,200}?)?!")
            out.append(re.compile("^" + rx + "$"))
    return out


PADROES = _padroes()


def eh_modelo(txt):
    t = _norm(txt)
    t2 = re.sub(r"^(oi|olá)[,!]?\s*[^!,.?]{0,30}[!,.]\s*", "", t)   # tolera nome a mais ou a menos no "Oi, Nome!"
    return any(p.match(t) or p.match(t2) for p in PADROES)


def _quando(m, agora):
    """Referência para "amanhã"/"quinta" numa mensagem: a hora em que ela foi escrita."""
    try:
        return datetime.strptime(m["em"][:16], "%Y-%m-%d %H:%M").replace(tzinfo=BRT)
    except (ValueError, KeyError, TypeError):
        return agora


def passo_nosso(txt):
    for k, rx in MARCAS:
        if re.search(rx, txt or "", re.I):
            return k
    return "outro"


def horario_citado(txt, agora):
    dt, _ = proposta(txt or "", agora)
    return dt if dt and dt.hour else None


def ler_rodada(arq):
    convs, cur = [], None
    for linha in open(arq, encoding="utf-8"):
        linha = linha.rstrip("\n")
        if not linha.strip():
            continue
        if linha.startswith("@"):
            h, _, nome = linha[1:].partition("|")
            cur = {"h": h.strip().lower(), "nome": nome.strip(), "msgs": []}
            convs.append(cur)
        elif cur is not None:
            de, em, t = (linha.split("|", 2) + ["", ""])[:3]
            cur["msgs"].append({"de": "nos" if de.strip() in ("nos", "nós", "nossa") else "ela", "em": em.strip(), "t": t.strip()})
    return convs


def nome_curto(nome):
    n = (nome or "").replace("|", " ").split()
    n = [x for x in n if x.rstrip(".").lower() not in ("dra", "dr", "nutri", "nutricionista")]
    return n[0].capitalize() if n and n[0].isalpha() else ""


def segunda_msg(nome, agora):
    prox = "segunda" if agora.weekday() >= 4 else "amanhã"     # sexta e sábado: "segunda"
    return T["segunda"].replace("{apelido}", nome or "Então").replace("{proximo_dia}", prox)


def preenche(t, nome, quando=""):
    if not nome:
        t = t.replace("Oi, {nome}! ", "Oi! ").replace("Oi, {nome}, tudo bem?", "Oi, tudo bem?").replace("Oi, {nome}.", "Oi.").replace("Oi, {nome}, ", "Oi, ").replace(", {nome}.", ".").replace(", {nome}!", "!").replace(", {nome}", "")
    return t.replace("{nome}", nome).replace("{quando}", quando)


def _dias_uteis(de, ate):
    n, d = 0, de.date()
    while d < ate.date():
        d += timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return n


def decidir(conv, agora):
    """Próxima ação para uma conversa. Devolve (acao, passo, texto_ou_motivo)."""
    h, nome = conv["h"], nome_curto(conv.get("nome"))
    msgs = [m for m in conv["msgs"] if m["t"]]
    if not msgs:
        return "ESPERAR", "-", "conversa vazia"
    nossas = [m for m in msgs if m["de"] == "nos"]
    ult_nossa = nossas[-1] if nossas else None
    passo, slot = "nenhum", None
    for m in reversed(nossas):                    # o passo mais recente que reconhecemos (pula "tudo bem também" etc.)
        p = passo_nosso(m["t"])
        if p != "outro":
            passo = p
            break
    for m in reversed(nossas):                    # o último horário que citamos
        slot = horario_citado(m["t"], _quando(m, agora))
        if slot:
            break
    if ult_nossa and _quando(ult_nossa, agora) >= INICIO_MOTOR and not eh_modelo(ult_nossa["t"]):
        # Diego 17/11 14h27 e 18/11: a última mensagem nossa foi escrita à mão (Diego ou Monize). A conversa é deles:
        # o motor não responde nem faz follow-up, para não duplicar nem contradizer o que a pessoa combinou.
        return "HUMANO", passo, "a última mensagem nossa foi escrita à mão: a conversa fica com quem escreveu"
    if msgs[-1]["de"] == "ela":
        dela = [m["t"] for m in msgs[msgs.index(ult_nossa) + 1:]] if ult_nossa else [m["t"] for m in msgs]
        tipo, extra = ler(" ".join(dela), _quando(msgs[-1], agora))
        if tipo == "propoe" and slot and not re.search(DIA_RE, " ".join(dela).lower()):
            extra = extra.replace(year=slot.year, month=slot.month, day=slot.day)   # "pode ser às 17h?" = no dia que oferecemos
        if tipo == "auto":
            return "ESPERAR", passo, "resposta automática"
        return responder(h, nome, passo, slot, tipo, extra, agora, msgs)
    return seguir(h, nome, passo, slot, msgs, agora)


def turno_de(txt):
    t = re.sub(r"\bbo[am]\s+(dia|tarde|terde|noite)\b", " ", (txt or "").lower())
    return "manha" if re.search(r"(?<!a)manh[aã]", t) else "tarde" if re.search(r"tarde|ap[oó]s o almo[cç]o|depois do almo[cç]o", t) else None


def oferta(h, nome, agora, chave, evitar=None, a_partir=None, turno=None, perto=None, depois=None):
    s = escolher(agora, h, evitar=evitar, a_partir=a_partir, turno=turno, perto=perto, depois=depois)
    if not s:
        return "ALERTA", chave, "agenda sem horário livre nos próximos 3 dias úteis"
    reservar(s, h, agora)
    if chave == "oferta_dia" and a_partir and s.date() != a_partir.date():   # o dia que ela pediu não deu: não dizer "Poderia sim!"
        dia = DIAS[a_partir.weekday()].capitalize()
        if a_partir.date().isoformat() in _carregar(OCUP_ARQ, {}).get("feriados", []):
            return "ENVIAR", chave, f"{dia} é feriado para a gente. Pode ser {falar(s, agora)}?"
        return "ENVIAR", chave, f"{dia} não tenho mais horário livre. Pode ser {falar(s, agora)}?"
    return "ENVIAR", chave, preenche(T[chave] if chave in T else chave, nome, falar(s, agora))


def responder(h, nome, passo, slot, tipo, extra, agora, msgs):
    if tipo == "nao_chegou" and passo in ("convite", "pedir_email"):
        # Diego 17/11: a nuvem reenvia o convite e devolve o link do Meet; o PC troca {link} e manda
        return "REENVIAR", (slot.strftime("%Y-%m-%d %H:%M") if slot else "-"), T["reenvio"]
    if passo in ("convite",):
        return "HUMANO", passo, "call já marcada; ela escreveu de novo"
    if passo == "gostando":
        return "HUMANO", passo, "respondeu sobre o software que usa: segue com o Diego"
    if tipo == "por_direct":
        quando = falar(slot, agora) if slot and slot > agora else "a nossa conversa"
        return "ENVIAR", "pedir_email", f"Para eu te mandar o convite com o link da chamada de {quando}, pode me passar o seu e-mail?"
    if tipo == "saindo":   # Diego 17/11: texto aprovado; a resposta dela fica com o Diego
        return "ENVIAR", "gostando", T["gostando"]
    if tipo == "adiar":
        return "HUMANO", passo, "pediu para falar mais adiante (férias, volta em tal data): responder combinando o retorno"
    if tipo == "negativa":
        return "ENVIAR", "agradecer", preenche(T["agradecer"], nome)
    if tipo == "nao_nutri":
        return "ENVIAR", "agradecer", preenche(T["agradecer"], nome)
    if tipo == "outro_software":
        L = FLUXO.get("links", {})
        if not (L.get("guia_pdf") and L.get("lista_de_espera")):
            return "ENVIAR", "gostando", T["gostando"]   # texto aprovado enquanto o guia e o formulário não estão no ar
        return "ENVIAR", "lista_de_espera", T["lista_de_espera"].replace("{guia}", L["guia_pdf"]).replace("{lista}", L["lista_de_espera"])
    ult = max((i for i, m in enumerate(msgs) if m["de"] == "nos"), default=-1)
    dela = " ".join(m["t"] for m in msgs[ult + 1:])
    if passo == "lista_de_espera":   # já recebeu o guia e o formulário
        if WEBDIET.search(dela):
            return "ENVIAR", "segunda", segunda_msg(nome, agora)
        if tipo == "pergunta" or "?" in dela:
            return "HUMANO", passo, "recebeu o guia e fez uma pergunta"
        return "ENCERRADA", passo, "recebeu o guia e respondeu; nada a mandar"
    primeira = next((m["t"] for m in msgs if m["de"] == "nos"), "")
    if passo in ("abertura", "nenhum") and re.search(r"qual software|qual plataforma", primeira, re.I) and tipo not in ("propoe", "propoe_dia", "email"):
        # lista fria (Diego 18/11): só quem diz que usa o WebDiet recebe a 2ª mensagem; quem cita outro software (ou nenhum)
        # recebe o guia e a lista de espera; pergunta ou resposta que não diz o software fica com o Diego
        if WEBDIET.search(dela):
            return "ENVIAR", "segunda", segunda_msg(nome, agora)
        if tipo in ("pergunta", "aceita") or "?" in dela:
            return "HUMANO", passo, "respondeu à pergunta do software sem dizer qual usa"
        L = FLUXO.get("links", {})
        if not (L.get("guia_pdf") and L.get("lista_de_espera")):
            return "ENVIAR", "gostando", T["gostando"]
        return "ENVIAR", "lista_de_espera", T["lista_de_espera"].replace("{guia}", L["guia_pdf"]).replace("{lista}", L["lista_de_espera"])
    if tipo == "pergunta" and extra == "sem_tempo":
        return "ENVIAR", "sem_tempo", preenche(T["sem_tempo"], nome)
    if tipo == "pergunta" and extra in ("preco", "whatsapp"):
        return "HUMANO", passo, f"pergunta de {extra}: fica com o Diego ou a Monize"
    if tipo == "email":
        quando = slot if passo in ("pedir_email", "oferta") and slot else None
        if not quando:
            return "HUMANO", passo, "mandou o e-mail, mas não achei o horário combinado"
        if not livre(quando, agora, h, so_firmes=True):   # quem confirma primeiro fica com o horário
            return "ALERTA", "convite", f"mandou o e-mail para {falar(quando, agora)}, mas o horário não está mais livre"
        reservar(quando, h, agora, firme=True)
        return "CONVITE", quando.strftime("%Y-%m-%d %H:%M"), preenche(T["confirmacao"], nome, falar(quando, agora))
    if tipo == "propoe" and extra and passo not in ("abertura", "nenhum", "fechamento", "agradecer", "outro") \
            and re.search(r"(depois|ap[oó]s|a partir) d?[ao]s? \d{1,2}|\d{1,2}\s*h?\w* em diante", msgs[-1]["t"], re.I):
        # "amanhã só posso depois das 10h": não marca 10h firme; oferece o primeiro livre a partir de 10h15 (Tatiana, 19/11)
        # "qualquer horário de 14h em diante" / "a partir das 14h": primeiro livre a partir das 14h (Flora, 19/11)
        mais = 0 if re.search(r"em diante|a partir", msgs[-1]["t"], re.I) else 15
        m_h = re.search(r"(?:depois|ap[oó]s|a partir) d?[ao]s? (\d{1,2})|(\d{1,2})\s*h?\w* em diante", msgs[-1]["t"], re.I)
        if m_h and 7 <= int(m_h.group(1) or m_h.group(2)) <= 20:   # a hora da frase "em diante", não a recusada antes (Flora, 19/11)
            extra = extra.replace(hour=int(m_h.group(1) or m_h.group(2)), minute=0)
        return oferta(h, nome, agora, "oferta_dia", a_partir=extra.replace(hour=0, minute=0), depois=extra + timedelta(minutes=mais))
    if tipo == "propoe" and extra and dentro_da_regra(extra) and livre(extra, agora, h, so_firmes=True):
        # Diego 17/11: ela pediu um horário que está livre na grade do calendário = a gente marca, em qualquer passo
        reservar(extra, h, agora, firme=True)
        return "ENVIAR", "aceita_proposta", preenche(T["aceita_proposta"], nome, falar(extra, agora))
    if passo in ("abertura", "nenhum", "fechamento", "agradecer", "outro"):
        if tipo in ("aceita", "webdiet", "outro") or (tipo == "pergunta" and extra in ("como_e", "duracao", "o_que_e")):
            return "ENVIAR", "segunda", segunda_msg(nome, agora)
        if tipo == "pergunta" and extra == "dentro":
            return oferta(h, nome, agora, "dentro")
        if tipo in ("propoe", "propoe_dia"):
            return "ENVIAR", "segunda", segunda_msg(nome, agora)
        return "HUMANO", passo, "resposta que o motor não entendeu"
    if passo in ("segunda", "oferta", "pedir_email") and re.search(r"amanh[aã] (e|é) feriado|feriado amanh[aã]", msgs[-1]["t"], re.I):
        # "sim, amanhã é feriado" (Thiago, 19/11): não marca no feriado dela; oferece o próximo dia útil depois de amanhã
        return oferta(h, nome, agora, "oferta_outra", a_partir=(agora + timedelta(days=2)).replace(hour=0, minute=0))
    if passo in ("segunda", "oferta", "pedir_email") and tipo in ("aceita", "recusa", "webdiet", "propoe_dia") \
            and re.search(r"semana que vem|pr[oó]xima semana", msgs[-1]["t"], re.I) \
            and not re.search(r"segunda|ter[cç]a|quarta|quinta|sexta|dia \d", msgs[-1]["t"], re.I):
        # "pode ser semana que vem?" (congresso, evento, viagem curta): oferece a partir de segunda (Flora, 19/11)
        return oferta(h, nome, agora, "oferta_outra", a_partir=agora + timedelta(days=7 - agora.weekday()))
    if passo == "segunda":
        if tipo in ("aceita", "webdiet"):
            return oferta(h, nome, agora, "oferta")
        if tipo == "pergunta":
            return oferta(h, nome, agora, extra if extra in T else "como_e")
        if tipo == "propoe_dia":
            return oferta(h, nome, agora, "oferta_dia", a_partir=extra if extra and extra.date() > agora.date() else None, turno=turno_de(msgs[-1]["t"]))
    if passo in ("segunda", "oferta", "pedir_email"):
        if tipo == "pergunta" and extra in T:
            if slot and slot > agora and livre(slot, agora, h):   # mantém o horário que já oferecemos
                return "ENVIAR", extra, preenche(T[extra], nome, falar(slot, agora))
            return oferta(h, nome, agora, extra)
        if tipo == "propoe":
            if not dentro_da_regra(extra):
                return "ALERTA", "excecao", f"pediu {falar(extra, agora)}, fora de seg-sex 9h-18h"
            if livre(extra, agora, h, so_firmes=True):
                reservar(extra, h, agora)
                return "ENVIAR", "aceita_proposta", preenche(T["aceita_proposta"], nome, falar(extra, agora))
            return oferta(h, nome, agora, "oferta_contra", a_partir=extra if extra.date() > agora.date() else None, perto=extra)
        if tipo == "propoe_dia":
            # olha só a frase do pedido (a última com dia), não "volto segunda à noite" (Flora, 19/11)
            frases = [f for f in re.split(r"[.?!\n]+", msgs[-1]["t"]) if f.strip()]
            pedido = next((f for f in reversed(frases) if re.search(r"segunda|ter[cç]a|quarta|quinta|sexta|s[aá]bado|domingo|amanh[aã]|semana", f, re.I)), msgs[-1]["t"])
            if extra and extra.weekday() >= 5 or re.search(r"noite|s[aá]bado|domingo|fim de semana", pedido, re.I):
                return "ALERTA", "excecao", "pediu horário fora de seg-sex 9h-18h"
            return oferta(h, nome, agora, "oferta_dia", a_partir=extra if extra and extra.date() > agora.date() else None, turno=turno_de(msgs[-1]["t"]))
        if tipo == "recusa":
            txt = " ".join(m["t"] for m in msgs[-2:]).lower()
            if re.search(r"semana que vem|pr[oó]xima semana", txt):
                seg = agora + timedelta(days=7 - agora.weekday())
                return oferta(h, nome, agora, "oferta_outra", a_partir=seg)
            if slot and re.search(r"(esse|nesse|este|neste) hor[aá]rio", txt):   # recusou só a hora: outro horário no mesmo dia
                return oferta(h, nome, agora, "oferta_outra", evitar=slot, a_partir=slot.replace(hour=0, minute=0))
            base = slot or (agora + timedelta(days=1))   # recusou o dia oferecido (ou o "amanhã" da 2ª mensagem)
            return oferta(h, nome, agora, "oferta_outra", a_partir=base + timedelta(days=1))
    if passo == "oferta" and tipo in ("aceita", "webdiet") and slot:
        if not livre(slot, agora, h, so_firmes=True):
            return oferta(h, nome, agora, "oferta_contra")
        reservar(slot, h, agora)
        return "ENVIAR", "pedir_email", preenche(T["pedir_email"], nome, falar(slot, agora))
    if passo == "oferta" and tipo in ("aceita", "webdiet") and not slot:
        return oferta(h, nome, agora, "oferta")
    if passo == "pedir_email" and tipo == "aceita":
        return "ESPERAR", passo, "confirmou, mas ainda sem e-mail"
    return "HUMANO", passo, f"resposta ({tipo}) fora do roteiro"


def seguir(h, nome, passo, slot, msgs, agora):
    """Ela não respondeu: follow-up conforme o ponto em que parou."""
    F = FLUXO["followups"]
    nossas_seg = 0
    for m in reversed(msgs):
        if m["de"] != "nos":
            break
        nossas_seg += 1
    if passo in ("convite", "agradecer", "fechamento", "gostando", "lista_de_espera"):
        return "ENCERRADA" if passo != "convite" else "ESPERAR", passo, "nada a fazer"
    try:
        desde = datetime.strptime(msgs[-1]["em"][:16], "%Y-%m-%d %H:%M").replace(tzinfo=BRT)
    except ValueError:
        return "ESPERAR", passo, "sem data da última mensagem"
    n_dela = sum(1 for m in msgs if m["de"] == "ela")
    run = msgs[len(msgs) - nossas_seg:]           # nossas mensagens desde a última dela
    if any(passo_nosso(m["t"]) == "fechamento" for m in run):
        return "ENCERRADA", "fechamento", "já mandamos o fechamento"
    if n_dela == 0:
        primeira = next((m["t"] for m in msgs if m["de"] == "nos"), "")
        fluxo = "abertura_software" if re.search(r"qual software|qual plataforma", primeira, re.I) else "abertura_webdiet"
    else:
        fluxo = {"segunda": "segunda", "oferta": "oferta", "pedir_email": "email"}.get(passo_nosso(run[0]["t"]))
        if not fluxo:
            return "HUMANO", passo, "conversa parada fora do roteiro"
    ja = nossas_seg - 1
    passos = F[fluxo]["passos"]
    if ja >= len(passos):
        return "ENCERRADA", fluxo, "fim dos follow-ups"
    p = passos[max(0, ja)]
    if "dias_uteis" in p and _dias_uteis(desde, agora) < p["dias_uteis"]:
        return "ESPERAR", f"{fluxo}:{p['id']}", f"vence em {p['dias_uteis'] - _dias_uteis(desde, agora)} dia(s) útil(eis)"
    if "horas" in p and agora - desde < timedelta(hours=p["horas"]):
        return "ESPERAR", f"{fluxo}:{p['id']}", "aguardando algumas horas"
    if p.get("depois_do_horario") and slot and slot > agora:
        return "ESPERAR", f"{fluxo}:{p['id']}", "horário ainda não passou"
    if fluxo == "email" and p["id"] == "e1" and slot and slot <= agora:
        p = passos[1]
    if p["texto"] == "fechamento":
        return "ENVIAR", f"{fluxo}:fim", preenche(F["fechamento"], nome)
    if p.get("oferece"):
        a, _, t = oferta(h, nome, agora, p["texto"])
        return a, f"{fluxo}:{p['id']}", t
    return "ENVIAR", f"{fluxo}:{p['id']}", preenche(p["texto"], nome, falar(slot, agora) if slot else "")


def _agora():
    if "--agora" in sys.argv:
        return datetime.strptime(sys.argv[sys.argv.index("--agora") + 1], "%Y-%m-%d %H:%M").replace(tzinfo=BRT)
    return datetime.now(BRT)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    agora = _agora()
    if cmd == "rodada":
        if agora.weekday() >= 5 or not 9 <= agora.hour < 18:
            print("# fora de seg-sex 9h-18h: nada sai agora", file=sys.stderr)
        for conv in ler_rodada(sys.argv[2]):
            a, p, t = decidir(conv, agora)
            print(f"@{conv['h']}|{a}|{p}|" + t.replace("\n", "\\n"))
    elif cmd == "livres":
        for x in livres(agora)[:40]:
            print(x.strftime("%a %d/%m %H:%M"), "-", falar(x, agora))
    elif cmd == "teste":
        print(ler(sys.argv[2], agora))
    else:
        print(__doc__)
