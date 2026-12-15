"""Briefs p01-p10 (01/11/2026): dor nova + tela real da Cauly, motion em código, texto na área segura."""
import json, sys
sys.path.insert(0, "/tmp/gen"); from frases_p import P as TXT
DEMO = "assets/broll/cauly/demo-plataforma.webm"
FR = {r: json.load(open(f"assets/audio/{r}/voz.frases.json"))["vo"] for r in TXT}
def W(r, i, frag, off=0.0):
    f = FR[r][i]; t = TXT[r][2][i]; k = t.find(frag); assert k >= 0, (r, i, frag)
    return round(f["at"] + (f["end"] - f["at"]) * k / len(t) + off, 2)
def A(r, i): return round(FR[r][i]["at"], 2)
def E(r, i): return round(FR[r][i]["end"], 2)
def L(t, at, size="big", y=250, **k): d = {"t": t, "at": round(at, 2), "size": size, "y": y}; d.update(k); return d
def cena(scene, at, **k):
    d = {"at": round(at, 2), "kind": "cena", "scene": scene, "caps": False, "in": k.pop("tin", "whip")}; d.update(k); return d
def tipo(at, lines, **k): d = {"at": round(at, 2), "kind": "type", "theme": "dark", "in": "cut", "lines": lines}; d.update(k); return d
def zap(at, contato, msgs, **k):
    d = {"at": round(at, 2), "kind": "cena", "scene": "zap2", "in": k.pop("tin", "whip"), "caps": False, "wa": {"tela": "chat", "contato": contato, "msgs": msgs}}
    for kk in ("digitando", "data"):
        if kk in k: d["wa"][kk] = k.pop(kk)
    d.update(k)
    if "zoom" not in d:
        ats = [m["at"] for m in msgs if "at" in m and m.get("k") != "data"]
        if ats: d["zoom"] = [round(ats[-1] + .25, 2), round(ats[-1] + .85, 2), 1.1, 900]
    return d
def tela(at, frm, quadros, lines, **k):
    d = {"at": round(at, 2), "kind": "cena", "scene": "tela", "theme": "light", "in": "whip", "caps": False, "src": DEMO, "from": frm, "quadros": quadros, "lines": lines, "cy": 480, "ch": 760}
    d.update(k); return d
def comenta(r, i, titulo="Comenta CAULY<br>que a gente te mostra."):
    a = A(r, i) - .1
    return {"at": round(a, 2), "kind": "cena", "scene": "comenta", "in": "whip", "caps": False, "titulo": titulo, "palavra": "CAULY", "ttoque": round(a + .55, 2), "tdig": [round(a + 1.1, 2), round(a + 1.6, 2)], "tpub": round(a + 2.0, 2)}
def tfim(r): return round(max(E(r, len(FR[r]) - 1) + .15, A(r, len(FR[r]) - 1) - .1 + 2.0 + 1.1), 2)  # a palavra publicada fica 1 s na tela
def end(r): a = tfim(r); return {"at": round(a, 2), "kind": "end", "in": "zoom", "t": "", "tlogo": round(a + .15, 2), "fade": 0.6}
def dur(r): return round(tfim(r) + 1.6, 2)

def sfx_auto(segs):
    s = [{"at": 0.03, "type": "thump", "g": 0.9}]
    add = lambda at, ty, g: s.append({"at": round(max(0, at), 2), "type": ty, "g": g})
    for g in segs:
        a = g["at"]; sc = g.get("scene")
        if a > 0 and g["kind"] != "end": add(a - .05, "whoosh" if g.get("in", "cut") != "cut" else "thump", .45 if g.get("in") != "cut" else .7)
        wa = g.get("wa") or {}
        for m in wa.get("msgs", []):
            if "at" in m and m.get("k") != "data": add(m["at"], "notif" if not m.get("me") else "pop", .55)
        if sc == "form":
            for c in g.get("campos", []):
                n = min(len(c["v"]), 14); cps = c.get("cps", 26)
                if cps < 100:
                    for k in range(0, n, 2): add(c["at"] + k / cps, "tick", .28)
            for q in g.get("teclas", []):
                for j, _ in enumerate(q["k"]): add(q["at"] + j * .12, "clack", .5)
            for e in g.get("erros", []) + ([g["erro"]] if g.get("erro") else []): add(e["at"], "buzz", .7)
        if sc == "teclas":
            for q in g.get("seq", []):
                for j, _ in enumerate(q["k"]): add(q["at"] + j * .1, "clack", .6)
        if sc == "planilha":
            for c in g.get("celulas", []): add(c["at"], "tick", .4)
            if g.get("quebra"): add(g["quebra"]["at"], "buzz", .8); add(g["quebra"]["at"], "thump", .6)
        if sc == "confirma":
            for l in g.get("linhas", []):
                if l.get("at") is not None: add(l["at"], "pop", .4)
                if l.get("ok") is not None: add(l["ok"], "tick", .55)
            if g.get("foco"): add(g["foco"]["at"], "thump", .6)
        if sc == "cadeira": add(g.get("tluz", a + .3), "click", .8)
        if sc == "apps":
            for c in g.get("cards", []): add(c.get("at", a), "whoosh", .35)
            if g.get("leque") is not None: add(g["leque"], "whoosh", .5)
            if g.get("aviso"): add(g["aviso"]["at"], "notif", .75)
        if sc == "pdfcel":
            if g.get("zoom"): add(g["zoom"][0], "whoosh", .3)
            if g.get("print") is not None: add(g["print"], "click", .8)
            if g.get("galeria") is not None: add(g["galeria"], "whoosh", .4)
        if sc == "pdfvoa":
            add(a + .05, "notif", .5); add(g.get("tbaixa", a + .6) + .7, "pop", .5)
            for k in range(8): add(g["trenomeia"] + k * .11, "tick", .3)
            add(g["tpasta"] + .4, "thump", .7)
        if sc == "dados":
            for p in g.get("pontos", []): add(p["at"], "pop", .55)
            if g.get("tgraf") is not None: add(g["tgraf"], "whoosh", .4); add(g["tgraf"] + 1.0, "thump", .6)
        if sc in ("zap2",):
            for c in wa.get("conversas", []):
                if "at" in c: add(c["at"], "notif", .45)
            for c in wa.get("notifs", []): add(c["at"], "notif", .55)
            if wa.get("toque"): add(wa["toque"][0], "click", .6)
        if sc == "extrato":
            add(g["tq"], "thump", .6); add(g["tex"], "whoosh", .4); add(g["tscan"], "tick", .35); add(g["tscan"] + 1.1, "tick", .35)
        if sc == "notas":
            add(g["tcafe"], "tick", .5); add(g.get("tq", g["tcafe"] + .5), "pop", .6)
        if sc == "repete":
            for v in g.get("vezes", []): add(v - .15, "whoosh", .35)
        if sc == "comenta":
            add(g["ttoque"], "click", .55); t0, t1 = g["tdig"]; k = 0
            while t0 + k * .17 < t1: add(t0 + k * .17, "tick", .35); k += 1
            add(g["tpub"], "pop", .8)
        if g["kind"] == "end": add(g["tlogo"], "plim", .6)
    out = []
    for x in sorted(s, key=lambda x: x["at"]):
        if out and abs(out[-1]["at"] - x["at"]) < .06 and out[-1]["type"] == x["type"]: continue
        out.append(x)
    return out


B = {}
HT = "#nutricionista"
def leg(txt, tags, alt, pc): return dict(densidade="media", instagram=txt, hashtags=tags, alt=alt, primeiro_comentario=pc)
NOTA = " Tipo COMENTAR. Dados e nomes fictícios (demo com paciente fictícia)."

# ---------------- p01 WhatsApp pessoal (Carla)
r = "p01"
segs = [
 {"at": 0, "kind": "cena", "scene": "zap2", "in": "cut", "caps": False, "cont": True,
  "wa": {"tela": "bloqueio", "relogio": False, "hora": False, "notifs": [
   {"nome": "Paula Lima", "txt": "Nutri, posso comer pão no jantar?", "at": 0.15},
   {"nome": "Família", "txt": "Mãe: quem vem no domingo?", "at": 0.85},
   {"nome": "Bruna Costa", "txt": "Nutri, e o lanche da tarde?", "at": 1.45},
   {"nome": "Lu", "txt": "Foto", "at": 2.0}]}},
 {"at": round(A(r,1) - .1, 2), "kind": "cena", "scene": "zap2", "in": "whip", "caps": False, "w": 540,
  "wa": {"tela": "lista", "hora": False, "conversas": [
   {"nome": "Lu", "prev": "Olha o Theo de bermuda nova", "ic": "foto", "hora": "agora", "n": 3, "at": W(r,1,"foto do sobrinho")},
   {"nome": "Paula Lima", "prev": "Nutri, posso comer pão no jantar?", "hora": "agora", "n": 1, "at": W(r,1,"WhatsApp pessoal")},
   {"nome": "Família", "prev": "Mãe: quem vem no domingo?", "hora": "agora", "n": 12, "at": W(r,1,"grupo da família")},
   {"nome": "Condomínio", "prev": "Síndico: aviso da água", "hora": "ontem"},
   {"nome": "Carol", "prev": "Bora no sábado?", "hora": "ontem"}]}},
 zap(A(r,2) - .1, {"nome": "Paula Lima", "status": "online"},
     [{"txt": "Nutri, posso comer pão no jantar?", "h": "agora"}, {"me": True, "txt": "Pode sim, uma fatia de pão integral com ovo.", "at": W(r,2,"ali mesmo"), "h": "agora", "lido": True}],
     data="Hoje", zoom=[W(r,2,"ali mesmo") + .2, W(r,2,"ali mesmo") + .8, 1.1, 900]),
 {"at": round(W(r,2,"se deixar") - .1, 2), "kind": "cena", "scene": "zap2", "in": "cut", "caps": False, "w": 540,
  "wa": {"tela": "lista", "hora": False, "conversas": [
   {"nome": "Paula Lima", "prev": "Nutri, posso comer pão no jantar?", "hora": "agora", "n": 1},
   {"nome": "Família", "prev": "Tia Rô: e aí, vem ou não?", "hora": "agora", "n": 5, "at": W(r,2,"ela some")},
   {"nome": "Bruna Costa", "prev": "Nutri, e o lanche da tarde?", "hora": "agora", "n": 2, "at": W(r,2,"some no meio")},
   {"nome": "Lu", "prev": "Áudio", "ic": "audio", "hora": "agora", "n": 1, "at": W(r,2,"no meio das")},
   {"nome": "Renata Dias", "prev": "Te mandei meus exames", "hora": "agora", "n": 1, "at": W(r,2,"das outras")},
   {"nome": "Trabalho", "prev": "Reunião remarcada", "hora": "agora", "n": 3, "at": W(r,2,"conversas")}]}},
 tipo(A(r,3) - .15, [L("E o celular que era **seu**", A(r,3), "med", 660), L("virou um", W(r,3,"virou"), "med", 760), L("**consultório**", W(r,3,"consultório"), "big", 850), L("que não fecha.", W(r,3,"que não fecha"), "big", 970)]),
 tela(A(r,4) - .1, 9.0, [{"at": A(r,4) - .1, "x": 160, "y": 200, "w": 1100}, {"at": W(r,4,"com a conversa") - .1, "x": 600, "y": 200, "w": 1180, "dur": .01}],
      [L("O WhatsApp do **atendimento**", A(r,4) + .05, "big", 250, out=W(r,4,"com a conversa") - .15), L("a conversa do lado **da ficha.**", W(r,4,"com a conversa"), "big", 250)],
      cuts=[{"at": W(r,4,"com a conversa") - .1, "from": 40.0}], speed=.5),
 comenta(r, 5), end(r)]
B[r] = dict(slug="whatsapp-pessoal", voz="Carla", segs=segs,
 nota="Reels p01 (01/11/2026): a paciente escreve no WhatsApp pessoal da nutri, entre família e fotos; responder na hora vira regra e o celular vira consultório. Na Cauly, o WhatsApp do atendimento fica dentro da plataforma, com a conversa ao lado da ficha (demo ~8 s e ~40 s). Motion: tela de bloqueio com notificações, lista de conversas fiel, conversa afundando." + NOTA,
 legenda=leg("Nutri, posso comer pão no jantar?\n\nA mensagem chega no seu WhatsApp pessoal, entre o grupo da família e a foto do sobrinho. Aí você responde ali mesmo, porque se deixar pra depois ela some no meio das outras conversas. E o celular que era seu virou um consultório que não fecha.\n\nNa Cauly, o WhatsApp do atendimento fica dentro da plataforma, com a conversa de cada paciente do lado da ficha dela. Comenta CAULY que a gente te mostra.",
  ["#nutricionista", "#rotinadenutricionista", "#consultorionutricional", "#gestaodeconsultorio", "#nutricao"],
  "Reels em motion. Na tela de bloqueio de um celular chegam notificações misturadas: a paciente pergunta se pode comer pão no jantar, a mãe pergunta quem vem no domingo, outra paciente pergunta do lanche. Na lista do WhatsApp, a conversa da paciente aparece entre o grupo da família e a foto do sobrinho. A nutricionista responde na hora. Depois chegam outras conversas e a da paciente afunda na lista. Frase: e o celular que era seu virou um consultório que não fecha. Na tela da Cauly, a caixa de conversas do atendimento e a conversa ao lado da ficha da paciente, com a etiqueta Demonstração com paciente fictícia. No fim, a palavra CAULY é comentada.",
  "Você usa o seu número pessoal com as pacientes?"))

# ---------------- p02 Achar horário (Fernanda)
r = "p02"
CT = {"nome": "Juliana Melo", "status": "online"}
segs = [
 zap(0, CT, [{"me": True, "txt": "Pode ser terça?", "at": 0.12, "h": "agora", "lido": True},
             {"txt": "Terça não dá, nutri.", "at": A(r,1), "h": "agora"},
             {"me": True, "txt": "E quinta de manhã?", "at": W(r,1,"E quinta"), "h": "agora", "lido": True},
             {"txt": "De manhã eu trabalho.", "at": W(r,1,"De manhã eu"), "h": "agora"}],
     data="Hoje", tin="cut", cont=True, digitando=[0.6, A(r,1)], zoom=[.3, .9, 1.12, 900]),
 zap(A(r,2) - .1, CT, [{"txt": "De manhã eu trabalho.", "h": "agora"},
             {"me": True, "txt": "Sexta à tarde?", "at": A(r,2) + .2, "h": "agora", "lido": True},
             {"txt": "Sexta tenho médico", "at": W(r,2,"conversa inteira"), "h": "agora"},
             {"me": True, "txt": "Segunda, no fim do dia?", "at": W(r,2,"só pra"), "h": "agora", "lido": True},
             {"txt": "Segunda talvez, te confirmo", "at": W(r,2,"um horário"), "h": "agora"}],
     data="Hoje", tin="cut", cont=True, zoom=[0, .01, 1.12, 900]),
 cena("apps", A(r,3) - .1, y=520, cards=[{"tipo": "agenda", "rotulo": "Agenda", "at": W(r,3,"agenda aberta")}, {"tipo": "whatsapp", "rotulo": "WhatsApp", "at": W(r,3,"o WhatsApp")}],
      lines=[L("A agenda numa **aba,**", W(r,3,"agenda aberta"), "big", 250, out=W(r,3,"o WhatsApp") - .1), L("o WhatsApp **na outra.**", W(r,3,"o WhatsApp"), "big", 250)]),
 cena("form", W(r,3,"torcendo") - .1, tin="cut", titulo="Agenda · segunda", y=520,
      campos=[{"l": "Segunda, fim do dia", "v": "Juliana Melo", "at": W(r,3,"torcendo"), "cps": 30}, {"l": "Segunda, fim do dia", "v": "Paula Lima", "at": W(r,3,"duas pacientes"), "cps": 400}],
      erros=[{"campo": 0, "at": W(r,3,"no mesmo")}, {"campo": 1, "at": W(r,3,"no mesmo")}],
      lines=[L("Duas pacientes,", W(r,3,"duas pacientes"), "med", 250), L("**o mesmo horário.**", W(r,3,"no mesmo"), "big", 330)]),
 tela(A(r,4) - .1, 29.6, [{"at": A(r,4) - .1, "x": 540, "y": 210, "w": 860}, {"at": W(r,4,"e a confirmação") - .1, "x": 700, "y": 400, "w": 900, "dur": .01}],
      [L("Agenda **direto da conversa,**", A(r,4) + .05, "big", 250, out=W(r,4,"e a confirmação") - .15), L("e a **confirmação** já sai.", W(r,4,"e a confirmação"), "big", 250)],
      cuts=[{"at": W(r,4,"e a confirmação") - .1, "from": 36.6}], speed=.5),
 comenta(r, 5), end(r)]
B[r] = dict(slug="achar-horario", voz="Fernanda", segs=segs,
 nota="Reels p02 (01/11/2026): o vai e vem no WhatsApp para achar um horário, com a agenda numa aba e o medo de marcar duas pacientes juntas. Na Cauly, a consulta é agendada direto da conversa, olhando o calendário, e a confirmação sai para a paciente (demo ~29,6 s e ~36,6 s). Motion: conversa fiel com propostas recusadas, telas de agenda e WhatsApp, agenda com dois nomes no mesmo horário." + NOTA,
 legenda=leg("Pode ser terça? Terça não dá, nutri. E quinta de manhã? De manhã eu trabalho.\n\nE assim vai uma conversa inteira só pra achar um horário, com a agenda aberta numa aba e o WhatsApp na outra, torcendo pra não marcar duas pacientes no mesmo lugar.\n\nNa Cauly, você agenda a consulta direto da conversa, olhando o calendário, e a confirmação já sai pra ela. Comenta CAULY que a gente te mostra.",
  ["#nutricionista", "#agendadenutricionista", "#consultorionutricional", "#gestaodeconsultorio", "#nutricao"],
  "Reels em motion. No WhatsApp, a nutricionista pergunta pode ser terça? e a paciente recusa; vêm quinta de manhã, sexta à tarde e segunda, sempre com um não ou um talvez. Telas de agenda e de WhatsApp aparecem uma ao lado da outra. Numa agenda, dois nomes caem no mesmo horário e ficam vermelhos. Na tela da Cauly, a consulta é marcada no calendário a partir da conversa e a confirmação aparece no WhatsApp da paciente, com a etiqueta Demonstração com paciente fictícia. No fim, a palavra CAULY é comentada.",
  "Quantas mensagens você troca até fechar um horário?"))

# ---------------- p03 Alergia (Carla)
r = "p03"
segs = [
 cena("form", 0, tin="cut", titulo="Primeira consulta · Larissa", y=520,
      campos=[{"l": "Objetivo", "v": "Ganhar massa", "at": 0.1, "cps": 400}, {"l": "Rotina", "v": "Treina de manhã", "at": 0.1, "cps": 400}, {"l": "Alergias", "v": "Amendoim", "at": W(r,0,"alergia"), "cps": 18}],
      lines=[L("Ela tinha falado", 0.1, "med", 250), L("da **alergia.**", W(r,0,"alergia"), "big", 330)]),
 cena("form", A(r,1) - .1, tin="cut", titulo="Plano alimentar · Larissa", y=520,
      campos=[{"l": "Café da manhã", "v": "Pão integral e ovo", "at": A(r,1) - .1, "cps": 400}, {"l": "Almoço", "v": "Arroz, feijão e frango", "at": A(r,1) - .1, "cps": 400},
              {"l": "Lanche da tarde", "v": "Pão com pasta de amendoim", "at": W(r,1,"quase colocou"), "cps": 30}],
      erros=[{"campo": 2, "at": W(r,1,"no lanche") + .2}],
      lines=[L("E você **quase**", W(r,1,"quase"), "big", 250), L("colocou no lanche.", W(r,1,"no lanche"), "med", 350)]),
 cena("notas", A(r,2) - .1, label="Anotações · 1ª consulta", tcafe=W(r,2,"uma hora"), tq=W(r,2,"e a anotação"),
      notes=["treina de manhã", "não gosta de peixe", '<span class="mark">amendoim</span> → alergia', "água: pouca"],
      lines=[L("No meio de **uma hora**", W(r,2,"uma hora"), "big", 250), L("de conversa.", W(r,2,"de conversa"), "med", 350)]),
 cena("apps", W(r,2,"numa folha") - .1, y=520, cards=[{"tipo": "caderno", "rotulo": "Anotações · Larissa", "at": W(r,2,"numa folha")}, {"tipo": "whatsapp", "rotulo": "WhatsApp", "at": W(r,2,"que você")}, {"tipo": "pdf", "rotulo": "Exames.pdf", "at": W(r,2,"nem abriu")}, {"tipo": "agenda", "rotulo": "Agenda", "at": W(r,2,"de novo")}],
      lines=[L("E a folha **ficou pra trás.**", W(r,2,"que você"), "big", 250)]),
 tipo(A(r,3) - .15, [L("Ninguém esquece", A(r,3), "med", 640, dimAt=W(r,3,"Esquece porque") - .1), L("por **descuido.**", W(r,3,"descuido"), "big", 730, dimAt=W(r,3,"Esquece porque") - .1),
                     L("Esquece porque a informação", W(r,3,"Esquece porque"), "med", 870), L("ficou **longe do plano.**", W(r,3,"ficou longe"), "big", 960)]),
 tela(A(r,4) - .1, 92.0, [{"at": A(r,4) - .1, "x": 80, "y": 380, "w": 620}, {"at": W(r,4,"e a recomendação") - .1, "x": 740, "y": 360, "w": 460, "dur": .01}],
      [L("As **alergias** no resumo dela,", A(r,4) + .05, "big", 250, out=W(r,4,"e a recomendação") - .15), L("e o suplemento sai **sem amendoim.**", W(r,4,"e a recomendação"), "big", 250)],
      cuts=[{"at": W(r,4,"e a recomendação") - .1, "from": 129.6}], speed=.3),
 comenta(r, 5), end(r)]
B[r] = dict(slug="alergia", voz="Carla", segs=segs,
 nota="Reels p03 (01/11/2026): a alergia a amendoim contada na primeira consulta quase entra no lanche do plano, porque a anotação ficou numa folha. Na Cauly, as alergias aparecem no resumo da paciente e a recomendação de suplemento sai com 'escolher produto sem amendoim ou traços' (demo ~92 s e ~129,6 s). Motion: ficha digitada, plano com campo vermelho, anotações com grifo, apps empilhando sobre a folha." + NOTA,
 legenda=leg("Ela tinha falado da alergia a amendoim. E você quase colocou pasta de amendoim no lanche dela.\n\nFoi na primeira consulta, no meio de uma hora de conversa, e a anotação ficou numa folha que você nem abriu de novo. Ninguém esquece por descuido. Esquece porque a informação ficou longe da hora do plano.\n\nNa Cauly, as alergias aparecem no resumo da paciente, e a recomendação de suplemento já sai com o cuidado: sem amendoim ou traços. Comenta CAULY que a gente te mostra.",
  ["#nutricionista", "#alergiaalimentar", "#nutricaoclinica", "#consultorionutricional", "#nutricao"],
  "Reels em motion. A ficha da primeira consulta é preenchida e o campo Alergias recebe Amendoim. No plano alimentar da mesma paciente, o lanche da tarde é digitado como pão com pasta de amendoim e o campo fica vermelho e treme. Uma folha de anotações mostra amendoim grifado, e depois telas de WhatsApp, exames e agenda cobrem a folha. Frase: ninguém esquece por descuido, esquece porque a informação ficou longe do plano. Na tela da Cauly, o resumo da paciente com a alergia a amendoim em destaque e, no portal, a recomendação de creatina com a orientação escolher produto sem amendoim ou traços, com a etiqueta Demonstração com paciente fictícia. No fim, a palavra CAULY é comentada.",
  "Onde fica a alergia da paciente na hora de montar o plano?"))

# ---------------- p04 Ficha de memória (Fernanda)
r = "p04"
segs = [
 cena("cadeira", 0, tin="cut", tluz=0.25,
      lines=[L("O dia **acabou.**", 0.1, "big", 250), L("A sua noite, ainda não.", W(r,0,"mas a sua"), "med", 350)]),
 cena("repete", A(r,1) - .1, y=620, rotulos=["Ficha · Mariana", "Ficha · Bruna", "Ficha · Paula"],
      frases=["Pula o café da manhã, fome à noite. Acho que era isso.", "Treina de manhã, ou era à tarde?", "Falou alguma coisa do leite."],
      vezes=[W(r,1,"lembrar"), W(r,1,"escrever tudo"), W(r,1,"de memória")], rotuloContador="{n}ª ficha da noite", cps=34,
      lines=[L("Lembrar o que **cada uma** contou,", A(r,1) + .05, "big", 250, out=W(r,1,"de memória") - .1), L("tudo **de memória,**", W(r,1,"de memória"), "big", 250, out=W(r,1,"porque no meio") - .1), L("porque **não deu tempo.**", W(r,1,"porque no meio"), "big", 250)]),
 cena("notas", A(r,2) - .1, label="Anotações · Paula", tcafe=W(r,2,"mais detalhe"), tq=W(r,2,"se perde"),
      notes=["fome no fim da tarde", '<span class="mark">leite?</span> →', "treino: manhã ou tarde?", "água: ?"],
      lines=[L("E o **detalhe**", W(r,2,"mais detalhe"), "big", 250), L("se perde.", W(r,2,"se perde"), "med", 350)]),
 tela(A(r,3) - .1, 78.5, [{"at": A(r,3) - .1, "x": 1360, "y": 100, "w": 560}, {"at": W(r,3,"e no fim") - .1, "x": 140, "y": 40, "w": 640, "dur": .01}, {"at": W(r,3,"alergias"), "x": 140, "y": 440, "w": 640, "dur": .8}],
      [L("**Transcrita** enquanto você atende,", A(r,3) + .05, "big", 250, out=W(r,3,"e no fim") - .15), L("e o **contexto** já pronto.", W(r,3,"e no fim"), "big", 250)],
      cuts=[{"at": W(r,3,"e no fim") - .1, "from": 89.4}], speed=.6),
 comenta(r, 4), end(r)]
B[r] = dict(slug="ficha-de-memoria", voz="Fernanda", segs=segs,
 nota="Reels p04 (01/11/2026): à noite, a nutri escreve as fichas do dia de memória, porque na consulta não deu tempo, e o detalhe se perde. Na Cauly, a consulta é transcrita enquanto ela atende e o contexto sai pronto (hábitos, preferências, alergias, logística) (demo ~78,5 s e ~89,4 s). Motion: consultório com a luz, fichas empilhando com contador, anotações com dúvida." + NOTA,
 legenda=leg("O dia de consultas acabou, mas a sua noite ainda não.\n\nAgora é hora de lembrar o que cada paciente contou e escrever tudo na ficha, de memória, porque no meio da consulta não deu tempo. E quanto mais tarde fica, mais detalhe se perde.\n\nNa Cauly, a consulta é transcrita enquanto você atende, e no fim o contexto já está pronto: hábitos, preferências, alergias e a rotina dela. Comenta CAULY que a gente te mostra.",
  ["#nutricionista", "#prontuarionutricional", "#rotinadenutricionista", "#consultorionutricional", "#nutricao"],
  "Reels em motion. Um consultório desenhado com a luz acesa sobre a cadeira vazia, com a frase o dia acabou. Três fichas de pacientes se empilham enquanto frases incompletas são digitadas, como acho que era isso e ou era à tarde?, com o contador de fichas da noite. Uma folha de anotações tem leite? grifado e um ponto de interrogação. Na tela da Cauly, a transcrição da consulta em andamento e depois o contexto após a consulta com hábitos, preferências, alergias e logística, com a etiqueta Demonstração com paciente fictícia. No fim, a palavra CAULY é comentada.",
  "Você escreve a ficha durante ou depois da consulta?"))

# ---------------- p05 Fora da referência (Carla)
r = "p05"
ROT = ["Glicemia", "Colesterol", "HDL", "Vitamina D", "Ferritina", "Hemoglobina"]
segs = [
 cena("form", 0, tin="cut", titulo="Exames · Camila", y=520,
      campos=[{"l": "Glicemia em jejum", "v": "89 mg/dL", "at": 0.1, "cps": 400}, {"l": "Hemoglobina", "v": "13,2 g/dL", "at": 0.3, "cps": 400}, {"l": "Vitamina D", "v": "18 ng/mL", "at": 0.5, "cps": 400}, {"l": "Ferritina", "v": "54 ng/mL", "at": 0.7, "cps": 400}],
      erros=[{"campo": 2, "at": W(r,0,"fora")}],
      lines=[L("Só **um** valor", 0.1, "big", 250), L("fora da referência.", W(r,0,"fora"), "med", 350)]),
 cena("planilha", A(r,1) - .1, tin="cut", y=470, rotulos=ROT,
      celulas=[{"at": W(r,1,"lista enorme"), "c": "B1", "v": "89"}, {"at": W(r,1,"num PDF"), "c": "C1", "v": "70-99"},
               {"at": W(r,1,"confere"), "c": "B2", "v": "176"}, {"at": W(r,1,"linha por"), "c": "C2", "v": "<190"},
               {"at": W(r,1,"por linha"), "c": "B3", "v": "52"}, {"at": W(r,1,"no zoom"), "c": "C3", "v": ">40"},
               {"at": W(r,1,"comparando"), "c": "B4", "v": "18"}, {"at": W(r,1,"cada número"), "c": "C4", "v": "20-60"},
               {"at": W(r,1,"com a faixa"), "c": "B5", "v": "54"}, {"at": W(r,1,"do laboratório"), "c": "C5", "v": "15-150"}],
      lines=[L("No meio de uma **lista enorme,**", A(r,1) + .05, "big", 250, out=W(r,1,"linha por") - .1), L("linha por **linha,**", W(r,1,"linha por"), "big", 250, out=W(r,1,"comparando") - .1), L("número por **número.**", W(r,1,"comparando"), "big", 250)]),
 cena("apps", A(r,2) - .1, y=520, cards=[{"tipo": "pdf", "rotulo": "Exames_Camila.pdf", "at": A(r,2)}, {"tipo": "agenda", "rotulo": "Agenda", "at": W(r,2,"você para")}],
      lines=[L("Aí chega a **próxima paciente.**", A(r,2) + .05, "big", 250, out=W(r,2,"na volta") - .1), L("E na volta,", W(r,2,"na volta"), "med", 250), L("**onde parou?**", W(r,2,"não sabe"), "big", 330)]),
 tela(A(r,3) - .1, 57.6, [{"at": A(r,3) - .1, "x": 340, "y": 260, "w": 1260}, {"at": W(r,3,"o status"), "x": 900, "y": 380, "w": 700, "dur": .8}],
      [L("Resultado, referência", A(r,3) + .05, "med", 250, out=W(r,3,"e você só") - .15), L("e **status.**", W(r,3,"o status"), "big", 330, out=W(r,3,"e você só") - .15),
       L("Você só **confirma.**", W(r,3,"e você só"), "big", 250)], speed=.3),
 comenta(r, 4), end(r)]
B[r] = dict(slug="fora-da-referencia", voz="Carla", segs=segs,
 nota="Reels p05 (01/11/2026): um valor fora da referência no meio de uma lista enorme, conferido linha por linha no PDF, e a interrupção da próxima paciente. Na Cauly, o exame vira tabela com resultado, referência e status, e a nutri confirma antes de salvar (demo ~57,6 s). Faixas de referência ilustrativas, iguais às da demo quando existem (glicemia 70-99 mg/dL); valores fictícios." + NOTA,
 legenda=leg("Só um valor estava fora da referência.\n\nE ele estava no meio de uma lista enorme, num PDF que você confere linha por linha, no zoom, comparando cada número com a faixa do laboratório. Aí chega a próxima paciente, você para no meio, e na volta já não sabe onde parou.\n\nNa Cauly, o exame vira uma tabela com o resultado, a referência e o status de cada um, e você só confirma antes de salvar. Comenta CAULY que a gente te mostra.",
  ["#nutricionista", "#examesbioquimicos", "#nutricaoclinica", "#consultorionutricional", "#nutricao"],
  "Reels em motion. Uma ficha de exames mostra glicemia, hemoglobina, vitamina D e ferritina, e só a vitamina D fica vermelha e treme. Numa planilha, cada resultado e cada faixa de referência são digitados linha por linha. Um aviso cai no alto: Bruna chegou, sobre o PDF de exames. Frase: e na volta, onde parou?. Na tela da Cauly, a revisão do exame em tabela com biomarcador, resultado, referência e status, e o botão confirmar e salvar, com a etiqueta Demonstração com paciente fictícia. Valores fictícios. No fim, a palavra CAULY é comentada.",
  "Quanto tempo você leva conferindo um exame completo?"))

# ---------------- p06 Quem pagou (Fernanda)
r = "p06"
segs = [
 cena("extrato", 0, tin="cut", tq=0.35, tex=W(r,1,"abre o extrato"), tscan=W(r,1,"procura"),
      lines=[L("Ela **pagou**", 0.1, "big", 250, out=A(r,1) - .1), L("ou não pagou?", W(r,0,"ou não"), "med", 350, out=A(r,1) - .1),
             L("Você abre o **extrato,**", A(r,1), "big", 250, out=W(r,1,"e não acha") - .3), L("e o nome dela **não aparece.**", W(r,1,"e não acha") - .2, "big", 250)]),
 cena("form", A(r,2) - .1, tin="cut", titulo="Extrato · PIX recebido", y=520,
      campos=[{"l": "De", "v": "Rafael A.", "at": W(r,2,"o pix"), "cps": 20}, {"l": "Valor", "v": "R$ 250,00", "at": W(r,2,"do marido"), "cps": 400}],
      lines=[L("Um **pix** de outro nome.", A(r,2) + .05, "big", 250, out=W(r,2,"do marido") - .1), L("Será que foi **o marido?**", W(r,2,"do marido"), "big", 250)]),
 cena("form", W(r,2,"e fica") - .1, tin="cut", titulo="Mensagem para Mariana", y=520,
      campos=[{"l": "Escrever", "v": "Oi, Mariana, só pra confirmar o pagamento da", "at": W(r,2,"e fica"), "cps": 22}],
      erros=[{"campo": 0, "at": W(r,2,"cobrança")}],
      lines=[L("E se parecer", W(r,2,"parecer"), "med", 250), L("**cobrança?**", W(r,2,"cobrança"), "big", 330)]),
 cena("planilha", A(r,3) - .1, tin="cut", y=470, rotulos=["Previsto", "Recebido", "Diferença", "", "", ""],
      celulas=[{"at": W(r,3,"fim do mês"), "c": "B1", "v": "R$ 1.550"}, {"at": W(r,3,"a conta"), "c": "B2", "v": "R$ 1.300"}, {"at": W(r,3,"onde ficou"), "c": "B3", "v": "?"}],
      quebra={"at": W(r,3,"não fecha"), "c": "B3"},
      lines=[L("A conta **não fecha.**", W(r,3,"não fecha"), "big", 250)]),
 tela(A(r,4) - .1, 138.5, [{"at": A(r,4) - .1, "x": 240, "y": 160, "w": 1520}, {"at": W(r,4,"previsto"), "x": 230, "y": 260, "w": 1180, "dur": .8}],
      [L("Cada consulta,", A(r,4) + .05, "med", 250, out=W(r,4,"previsto") - .15), L("a **sua cobrança.**", W(r,4,"a sua"), "big", 330, out=W(r,4,"previsto") - .15),
       L("Previsto, **pago** e pendente.", W(r,4,"previsto"), "big", 250)], speed=.3),
 comenta(r, 5), end(r)]
B[r] = dict(slug="quem-pagou", voz="Fernanda", segs=segs,
 nota="Reels p06 (01/11/2026): a dúvida se a paciente pagou; o nome não está no extrato, o pix pode ter vindo do marido, vergonha de perguntar, conta do mês que não fecha. Na Cauly, cada consulta tem a sua cobrança, com previsto, pago e pendente (demo Meu Negócio > Cobranças ~138,5 s). Valores fictícios, os mesmos da demo (R$ 250 por consulta, previsto R$ 1.550)." + NOTA,
 legenda=leg("Ela pagou ou não pagou?\n\nVocê abre o extrato, procura o nome dela e não acha. Aí lembra que talvez o pix tenha vindo do marido, e fica com vergonha de perguntar e parecer cobrança. No fim do mês, a conta não fecha, e você nem sabe onde ficou a diferença.\n\nNa Cauly, cada consulta tem a sua cobrança, com o que estava previsto, o que foi pago e o que está pendente. Comenta CAULY que a gente te mostra.",
  ["#nutricionista", "#gestaodeconsultorio", "#financeiroconsultorio", "#consultorionutricional", "#nutricao"],
  "Reels em motion. Um cartão de pagamento da paciente com um ponto de interrogação grifado; ao lado, extrato e planilha são varridos por uma linha de busca que não encontra o nome. Um PIX recebido de Rafael A., valor R$ 250, com a frase será que foi o marido?. Uma mensagem começa a ser escrita, oi, Mariana, só pra confirmar o pagamento, e treme vermelha: e se parecer cobrança?. Numa planilha, previsto R$ 1.550, recebido R$ 1.300 e a diferença quebra. Na tela da Cauly, cobranças por consulta com previsto, pago e pendente, com a etiqueta Demonstração com paciente fictícia. Valores fictícios. No fim, a palavra CAULY é comentada.",
  "Você já ficou sem saber se uma paciente pagou?"))

# ---------------- p07 Somar calorias (Carla)
r = "p07"
segs = [
 cena("form", 0, tin="cut", titulo="Café da manhã", y=520,
      campos=[{"l": "Alimento", "v": "Pão integral", "at": 0.1, "cps": 30}, {"l": "Quantidade", "v": "2 fatias", "at": W(r,0,"fatias") - .2, "cps": 30}, {"l": "Calorias", "v": "?", "at": W(r,0,"Quantas")}],
      erros=[{"campo": 2, "at": W(r,0,"calorias") + .1}],
      lines=[L("**Quantas** calorias?", W(r,0,"Quantas"), "big", 250)]),
 cena("planilha", A(r,1) - .1, tin="cut", y=470, rotulos=["Pão integral", "Ovo", "Mamão", "", "", "Total"],
      formula={"at": W(r,1,"regra de três"), "t": "=(50*254)/100", "cps": 30},
      celulas=[{"at": W(r,1,"acha o alimento"), "c": "B1", "v": "50 g"}, {"at": W(r,1,"e anota"), "c": "C1", "v": "127"}],
      lines=[L("Tabela numa **aba,**", W(r,1,"numa aba"), "big", 250, out=W(r,1,"regra de três") - .1), L("e a **regra de três.**", W(r,1,"regra de três"), "big", 250)]),
 cena("repete", A(r,2) - .1, y=620, rotulos=["Ovo", "Mamão", "Almoço", "Lanche", "Jantar"],
      frases=["2 unidades, 100 g: regra de três.", "Meia unidade: regra de três.", "Arroz, feijão, frango: regra de três.", "Iogurte e aveia: regra de três.", "Omelete: regra de três."],
      vezes=[W(r,2,"o ovo"), W(r,2,"o mamão"), W(r,2,"refeição por"), W(r,2,"por refeição"), W(r,2,"e no fim") - .3], rotuloContador="{n}ª conta", cps=50,
      lines=[L("Depois o **ovo,** o mamão,", A(r,2) + .05, "big", 250, out=W(r,2,"refeição por") - .1), L("refeição por **refeição.**", W(r,2,"refeição por"), "big", 250)]),
 cena("teclas", W(r,2,"soma tudo") - .15, y=760, seq=[{"at": W(r,2,"soma tudo"), "k": ["1", "2", "7"]}, {"at": W(r,2,"na calculadora"), "k": ["+"]}, {"at": W(r,2,"pra ver"), "k": ["1", "4", "6"]}, {"at": W(r,2,"com a meta") - .2, "k": ["="]}],
      vezes={"at": W(r,2,"soma tudo") - .2, "t": ""},
      lines=[L("Bateu com **a meta?**", W(r,2,"bateu"), "big", 250)]),
 tipo(A(r,3) - .15, [L("Trocou um", A(r,3), "med", 680), L("**alimento?**", W(r,3,"alimento"), "big", 770), L("A conta começa", W(r,3,"a conta"), "med", 900), L("**de novo.**", W(r,3,"de novo"), "big", 990)]),
 tela(A(r,4) - .1, 105.5, [{"at": A(r,4) - .1, "x": 260, "y": 160, "w": 1400}, {"at": W(r,4,"e o resumo") - .1, "x": 1240, "y": 200, "w": 540, "dur": .01}],
      [L("Busca na **TACO,**", A(r,4) + .05, "big", 250, out=W(r,4,"e o resumo") - .15), L("dentro do plano.", W(r,4,"dentro do plano"), "med", 345, out=W(r,4,"e o resumo") - .15),
       L("O resumo se atualiza **na hora.**", W(r,4,"e o resumo"), "big", 250)],
      cuts=[{"at": W(r,4,"e o resumo") - .1, "from": 107.0}], speed=.45),
 comenta(r, 5), end(r)]
B[r] = dict(slug="somar-calorias", voz="Carla", segs=segs,
 nota="Reels p07 (01/11/2026): somar calorias à mão, alimento por alimento, com tabela numa aba, regra de três e calculadora; trocar um alimento refaz a conta. Na Cauly, a busca na TACO fica dentro do plano e o resumo nutricional se atualiza com a meta (demo ~105,5 s e ~107 s). Valores do vídeo iguais aos da demo (pão integral 2 fatias, 50 g, 127 kcal; ovo 146 kcal), que usa a TACO (NEPA/Unicamp)." + NOTA,
 legenda=leg("Duas fatias de pão integral. Quantas calorias?\n\nVocê abre a tabela de composição numa aba, acha o alimento, faz a regra de três e anota. Depois o ovo, depois o mamão, refeição por refeição, e no fim soma tudo na calculadora pra ver se bateu com a meta. Se trocar um alimento, a conta começa de novo.\n\nNa Cauly, você busca o alimento na tabela TACO dentro do plano, e o resumo nutricional se atualiza na hora, junto com a meta. Comenta CAULY que a gente te mostra.\n\nValores do vídeo: Tabela Brasileira de Composição de Alimentos (TACO), NEPA/Unicamp.",
  ["#nutricionista", "#planoalimentar", "#prescricaonutricional", "#consultorionutricional", "#nutricao"],
  "Reels em motion. Um formulário do café da manhã recebe pão integral, 2 fatias, e o campo calorias fica com um ponto de interrogação vermelho. Numa planilha, a fórmula de regra de três é digitada e o resultado 127 aparece. Folhas de ovo, mamão, almoço, lanche e jantar se empilham, cada uma com regra de três, e o contador de contas sobe. Teclas gigantes de calculadora somam 127 mais 146, com a frase bateu com a meta?. Frase: trocou um alimento? A conta começa de novo. Na tela da Cauly, o plano alimentar com busca na tabela TACO e o resumo nutricional atualizando com a meta do plano, com a etiqueta Demonstração com paciente fictícia. No fim, a palavra CAULY é comentada.",
  "Você ainda soma as calorias do plano na calculadora?"))

# ---------------- p08 Instagram esfriou (Fernanda)
r = "p08"
CT = {"nome": "Carolina Reis", "status": "online"}
segs = [
 zap(0, CT, [{"txt": "Oi, vim pelo Instagram e queria saber mais sobre o seu atendimento.", "at": W(r,0,"vim pelo") - .3, "h": "agora"}], data="Hoje", tin="cut", cont=True, digitando=[0.05, W(r,0,"vim pelo") - .3],
     zoom=[W(r,0,"vim pelo") - .1, W(r,0,"vim pelo") + .5, 1.12, 900]),
 {"at": round(A(r,1) - .1, 2), "kind": "cena", "scene": "zap2", "in": "whip", "caps": False, "w": 540,
  "wa": {"tela": "lista", "hora": False, "conversas": [
   {"nome": "Carolina Reis", "prev": "Oi, vim pelo Instagram e queria saber...", "hora": "agora", "n": 1},
   {"nome": "Bruna Costa", "prev": "Nutri, posso trocar o almoço?", "hora": "agora", "n": 2, "at": W(r,1,"entre uma")},
   {"nome": "Paula Lima", "prev": "Te mandei meus exames", "hora": "agora", "n": 1, "at": W(r,1,"consulta e")},
   {"nome": "Família", "prev": "Mãe: vem jantar?", "hora": "agora", "n": 6, "at": W(r,1,"e outra")},
   {"nome": "Renata Dias", "prev": "Confirma amanhã?", "hora": "agora", "n": 1, "at": W(r,1,"você deixou")},
   {"nome": "Juliana Melo", "prev": "Áudio", "ic": "audio", "hora": "agora", "n": 2, "at": W(r,1,"pra responder")},
   {"nome": "Camila Rocha", "prev": "Nutri, era hoje?", "hora": "agora", "n": 1, "at": W(r,1,"com calma")}]}},
 zap(A(r,2) - .1, CT, [{"txt": "Oi, vim pelo Instagram e queria saber mais sobre o seu atendimento.", "h": "ontem"},
     {"me": True, "txt": "Oi, Carolina, tudo bem? Desculpa a demora. Posso te explicar como funciona?", "at": W(r,2,"veio à noite"), "h": "agora", "lido": True},
     {"txt": "Oi, obrigada. Acabei fechando com outra nutri.", "at": W(r,2,"já tinha"), "h": "agora"}],
     data="Hoje", tin="cut", digitando=[W(r,2,"veio à noite") + .8, W(r,2,"já tinha")]),
 tipo(A(r,3) - .15, [L("Não foi falta", A(r,3), "med", 640, dimAt=W(r,3,"Foi a mensagem") - .1), L("de **interesse.**", W(r,3,"de interesse"), "big", 730, dimAt=W(r,3,"Foi a mensagem") - .1),
                     L("Foi a mensagem certa", W(r,3,"Foi a mensagem"), "med", 870), L("**no meio** das outras.", W(r,3,"no meio"), "big", 960)]),
 tela(A(r,4) - .1, 9.0, [{"at": A(r,4) - .1, "x": 160, "y": 200, "w": 1100}, {"at": W(r,4,"as não lidas"), "x": 180, "y": 240, "w": 560, "dur": .8},
                         {"at": W(r,4,"cadastra") - .1, "x": 1000, "y": 40, "w": 760, "dur": .01}, {"at": W(r,4,"e marca") - .1, "x": 540, "y": 210, "w": 860, "dur": .01}],
      [L("Num **lugar só,**", A(r,4) + .05, "big", 250, out=W(r,4,"as não lidas") - .15), L("com as **não lidas** separadas.", W(r,4,"as não lidas"), "big", 250, out=W(r,4,"cadastra") - .15),
       L("Você **cadastra**", W(r,4,"cadastra"), "big", 250, out=W(r,4,"e marca") - .15), L("e **marca** a consulta.", W(r,4,"e marca"), "big", 250)],
      cuts=[{"at": W(r,4,"cadastra") - .1, "from": 17.5}, {"at": W(r,4,"e marca") - .1, "from": 29.6}], speed=.5),
 comenta(r, 5), end(r)]
B[r] = dict(slug="instagram-esfriou", voz="Fernanda", segs=segs,
 nota="Reels p08 (01/11/2026): a mensagem de uma interessada que veio pelo Instagram fica para depois, afunda entre as outras e, à noite, ela já fechou com outra nutri. Na Cauly, as conversas do atendimento ficam num lugar só, com não lidas separadas, e dali a nutri cadastra a paciente e marca a consulta (demo ~8 s, ~17,5 s e ~29,6 s). Motion: WhatsApp fiel (conversa e lista afundando)." + NOTA,
 legenda=leg("Oi, vim pelo Instagram e queria saber mais sobre o seu atendimento.\n\nA mensagem chegou entre uma consulta e outra, e você deixou pra responder com calma. Só que a calma veio à noite, e a essa altura ela já tinha falado com outra nutri. Não foi falta de interesse. Foi a mensagem certa caindo no meio de todas as outras.\n\nNa Cauly, as conversas do atendimento ficam num lugar só, com as não lidas separadas, e dali você já cadastra a paciente e marca a consulta. Comenta CAULY que a gente te mostra.",
  ["#nutricionista", "#marketingparanutricionistas", "#consultorionutricional", "#gestaodeconsultorio", "#nutricao"],
  "Reels em motion. No WhatsApp chega a mensagem: oi, vim pelo Instagram e queria saber mais sobre o seu atendimento. Na lista de conversas, chegam mensagens de pacientes, da família e áudios, e a conversa dela vai afundando. À noite, a nutricionista pede desculpa pela demora e a resposta é: acabei fechando com outra nutri. Frase: não foi falta de interesse, foi a mensagem certa no meio das outras. Na tela da Cauly, a caixa de conversas do atendimento com o filtro de não lidas, o cadastro da paciente e o agendamento da consulta, com a etiqueta Demonstração com paciente fictícia. No fim, a palavra CAULY é comentada.",
  "Quanto tempo você leva pra responder quem chega pelo Instagram?"))

# ---------------- p09 Dose da creatina (Carla)
r = "p09"
CT = {"nome": "Isabela Rocha", "status": "online"}
segs = [
 zap(0, CT, [{"txt": "Nutri, era quanto de creatina mesmo?", "at": 0.15, "h": "agora"}], data="Hoje", tin="cut", cont=True, zoom=[.6, 1.2, 1.12, 900]),
 cena("form", A(r,1) - .1, tin="cut", titulo="Na consulta", y=520,
      campos=[{"l": "Suplemento", "v": "Creatina monohidratada", "at": A(r,1), "cps": 40}, {"l": "Dose", "v": "3 g ao dia", "at": W(r,1,"na consulta"), "cps": 26}, {"l": "Como tomar", "v": "Diluída em água", "at": W(r,1,"na consulta") + .6, "cps": 30}],
      lines=[L("Você **explicou.**", A(r,1) + .05, "big", 250)]),
 cena("apps", W(r,1,"ela anotou") - .1, y=520, cards=[{"tipo": "caderno", "rotulo": "Bloco de notas", "at": W(r,1,"ela anotou")}, {"tipo": "whatsapp", "rotulo": "WhatsApp", "at": W(r,1,"e o bloco")}, {"tipo": "email", "rotulo": "E-mail", "at": W(r,1,"ficou")}, {"tipo": "agenda", "rotulo": "Agenda", "at": W(r,1,"pra trás")}],
      lines=[L("Ela **anotou**", W(r,1,"ela anotou"), "big", 250, out=W(r,1,"e o bloco") - .1), L("e o bloco **ficou pra trás.**", W(r,1,"e o bloco"), "big", 250)]),
 zap(A(r,2) - .1, CT, [{"k": "data", "txt": "Segunda"}, {"txt": "Nutri, era quanto de creatina mesmo?", "h": "seg"}, {"me": True, "txt": "3 g ao dia, diluída em água.", "h": "seg", "lido": True},
     {"k": "data", "txt": "Quinta", "at": W(r,2,"pergunta de novo") - .1}, {"txt": "Nutri, desculpa, quanto era a creatina?", "at": W(r,2,"pergunta de novo"), "h": "qui"},
     {"me": True, "txt": "3 g ao dia, diluída em água.", "at": W(r,2,"responde de novo"), "h": "qui", "lido": True},
     {"k": "data", "txt": "Hoje", "at": W(r,2,"se perde") - .1}, {"txt": "Nutri, era quanto de creatina mesmo?", "at": W(r,2,"se perde"), "h": "agora"}],
     tin="whip"),
 tela(A(r,3) - .1, 128.8, [{"at": A(r,3) - .1, "x": 720, "y": 120, "w": 520}, {"at": W(r,3,"com a dose"), "x": 740, "y": 340, "w": 440, "dur": .8}],
      [L("No **portal** da paciente,", A(r,3) + .05, "big", 250, out=W(r,3,"com a dose") - .15), L("a **dose** e o jeito de tomar.", W(r,3,"com a dose"), "big", 250)], speed=.4),
 comenta(r, 4), end(r)]
B[r] = dict(slug="dose-da-creatina", voz="Carla", segs=segs,
 nota="Reels p09 (01/11/2026): a paciente pergunta de novo a dose da creatina; a nota do celular ficou para trás e a resposta se perde no WhatsApp. Na Cauly, a recomendação vai para o portal da paciente, com dose e modo de usar (demo ~128,8 s: creatina monohidratada, 3 g ao dia, diluídos em água). A dose é a da demo, paciente fictícia." + NOTA,
 legenda=leg("Nutri, era quanto de creatina mesmo?\n\nVocê explicou na consulta, ela anotou no bloco de notas do celular, e o bloco ficou pra trás. Aí ela pergunta de novo, você responde de novo, e a dose se perde outra vez no meio do WhatsApp.\n\nNa Cauly, a recomendação vai pro portal da paciente, com a dose e o jeito de tomar, e ela abre no celular quando precisar. Comenta CAULY que a gente te mostra.",
  ["#nutricionista", "#suplementacao", "#adesaoaotratamento", "#consultorionutricional", "#nutricao"],
  "Reels em motion. No WhatsApp, a paciente pergunta nutri, era quanto de creatina mesmo?. Um formulário da consulta mostra creatina monohidratada, 3 g ao dia, diluída em água. A tela do bloco de notas é coberta por WhatsApp, e-mail e agenda. Na conversa, a mesma pergunta volta na segunda, na quinta e hoje, e a mesma resposta é repetida. Na tela da Cauly, o portal da paciente no celular com a creatina, a dose e o modo de tomar, com a etiqueta Demonstração com paciente fictícia. No fim, a palavra CAULY é comentada.",
  "Qual pergunta suas pacientes mais repetem no WhatsApp?"))

# ---------------- p10 Mandar o PDF (Fernanda)
r = "p10"
CT = {"nome": "Bruna Costa", "status": "visto por último hoje"}
segs = [
 cena("form", 0, tin="cut", titulo="Plano alimentar · Bruna", y=620,
      campos=[{"l": "Café da manhã", "v": "Iogurte natural com aveia", "at": 0.08, "cps": 400}, {"l": "Almoço", "v": "Arroz, feijão e frango", "at": 0.3, "cps": 400}, {"l": "Lanche da tarde", "v": "Fruta e castanhas", "at": 0.52, "cps": 400}, {"l": "Jantar", "v": "Omelete com legumes", "at": 0.74, "cps": 400}],
      contador={"at": W(r,0,"ficou pronto"), "t": "pronto"},
      lines=[L("O plano **ficou pronto.**", 0.1, "big", 250, out=W(r,0,"Agora vem") - .1), L("Agora vem **a outra parte.**", W(r,0,"Agora vem"), "big", 250)]),
 cena("pdfvoa", A(r,1) - .1, y=450, arquivo="Plano_alimentar.pdf", nome="plano_bruna_costa.pdf", pasta="Pacientes",
      tbaixa=W(r,1,"Exportar"), trenomeia=W(r,1,"renomear"), tpasta=W(r,1,"com o nome"),
      lines=[L("**Exportar,** renomear,", A(r,1), "big", 250)]),
 {"at": round(W(r,1,"achar a conversa") - .1, 2), "kind": "cena", "scene": "zap2", "in": "whip", "caps": False, "w": 540,
  "wa": {"tela": "lista", "hora": False, "toque": [W(r,1,"e anexar") - .2, 3], "conversas": [
   {"nome": "Paula Lima", "prev": "Obrigada, nutri", "hora": "agora"}, {"nome": "Família", "prev": "Mãe: vem jantar?", "hora": "agora"},
   {"nome": "Renata Dias", "prev": "Confirma amanhã?", "hora": "agora"}, {"nome": "Bruna Costa", "prev": "Fico no aguardo do plano", "hora": "ontem"}, {"nome": "Camila Rocha", "prev": "Te mandei meus exames", "hora": "ontem"}]}},
 zap(A(r,2) - .1, CT, [{"txt": "Fico no aguardo do plano", "h": "ontem"},
     {"k": "doc", "me": True, "nome": "plano_bruna_costa.pdf", "info": "6 páginas • PDF • 1,1 MB", "at": A(r,2) - .05, "h": "agora"},
     {"me": True, "txt": "Recebeu?", "at": W(r,2,"se ela recebeu"), "h": "agora"}],
     data="Hoje", tin="cut", zoom=[W(r,2,"lá embaixo"), W(r,2,"lá embaixo") + .7, 1.12, 900]),
 tela(A(r,3) - .1, 120.6, [{"at": A(r,3) - .1, "x": 560, "y": 300, "w": 820}, {"at": W(r,3,"e o plano") - .1, "x": 700, "y": 160, "w": 640, "dur": .01}, {"at": W(r,3,"refeição por") - .1, "x": 680, "y": 380, "w": 560, "dur": .01}],
      [L("Você **ativa** a prescrição", A(r,3) + .05, "big", 250, out=W(r,3,"e o plano") - .15), L("e o plano **aparece no portal,**", W(r,3,"e o plano"), "big", 250, out=W(r,3,"refeição por") - .15),
       L("**refeição** por refeição.", W(r,3,"refeição por"), "big", 250)],
      cuts=[{"at": W(r,3,"e o plano") - .1, "from": 124.2}, {"at": W(r,3,"refeição por") - .1, "from": 127.2}], speed=.5),
 comenta(r, 4), end(r)]
B[r] = dict(slug="mandar-o-pdf", voz="Fernanda", segs=segs,
 nota="Reels p10 (01/11/2026): o plano fica pronto e começa a outra parte: exportar o PDF, renomear, achar a conversa, anexar e perguntar se ela recebeu. Na Cauly, a nutri ativa a prescrição e o plano aparece no portal da paciente, refeição por refeição (demo ~120,6 s, ~124,2 s e ~127,2 s). Motion: plano preenchido, PDF baixado e renomeado caindo na pasta, lista do WhatsApp, documento enviado sem resposta." + NOTA,
 legenda=leg("O plano ficou pronto. Agora vem a outra parte.\n\nExportar o PDF, renomear com o nome dela, achar a conversa no WhatsApp e anexar. E depois ainda perguntar se ela recebeu, porque o arquivo pode ter ficado lá embaixo, sem ninguém abrir.\n\nNa Cauly, você ativa a prescrição e o plano já aparece no portal dela, refeição por refeição. Comenta CAULY que a gente te mostra.",
  ["#nutricionista", "#planoalimentar", "#prescricaonutricional", "#consultorionutricional", "#nutricao"],
  "Reels em motion. Um plano alimentar é preenchido de uma vez e ganha o selo pronto. O PDF é baixado, renomeado para plano_bruna_costa.pdf e cai numa pasta entre muitas. Na lista do WhatsApp, a conversa da paciente é tocada. O documento é enviado, seguido de recebeu?, sem resposta. Na tela da Cauly, a prescrição é ativada e o plano aparece no portal da paciente no celular, refeição por refeição, com a etiqueta Demonstração com paciente fictícia. No fim, a palavra CAULY é comentada.",
  "Quanto tempo leva entre terminar o plano e ele chegar na paciente?"))


def vo(r):
    return [{"at": round(f["at"], 2), "end": round(f["end"], 2), "text": t} for f, t in zip(FR[r], TXT[r][2])]
if __name__ == "__main__":
    only = sys.argv[1:]
    for r, b in B.items():
        if only and r not in only: continue
        segs = b["segs"]; f = f"2026-11-01-{r}-{b['slug']}-reels.json"
        out = {"_nota": b["nota"], "size": [1080, 1920], "fps": 30, "duration": dur(r), "vo": vo(r),
               "keywords": [], "sfx": sfx_auto(segs), "segments": segs, "legenda": b["legenda"]}
        json.dump(out, open("briefs/" + f, "w"), ensure_ascii=False, indent=1)
        print(f, dur(r))
