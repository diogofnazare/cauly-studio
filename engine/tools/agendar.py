"""Agenda uma peça aprovada no Instagram (e, se pedido, no Threads) pelo Postiz.

A peça é a pasta de entrega: slides `slide-NN.png` (carrossel) ou um `.mp4` (Reels),
mais `legenda.md` com as seções `## Instagram` e, opcional, `## Threads`.

Uso:
  python engine/tools/agendar.py checar  <pasta>
  python engine/tools/agendar.py agendar <pasta> --quando "2026-11-04 19:00" [--canais instagram,threads] [--enviar]

Sem `--enviar` só mostra o plano (nada sai do servidor). Com `--enviar` sobe a mídia no
Postiz e cria o post agendado. Horário em America/Sao_Paulo. Precisa de POSTIZ_API_KEY
no ambiente e do CLI `postiz` (npm install -g postiz). Cada envio fica registrado em
`agenda/agendados.jsonl`.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

FUSO = ZoneInfo("America/Sao_Paulo")
RAIZ = Path(__file__).resolve().parents[2]
REGISTRO = RAIZ / "agenda" / "agendados.jsonl"
LIMITE_LEGENDA = {"instagram": 2200, "threads": 500}
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")


def secoes(md):
    partes, atual = {}, None
    for linha in md.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", linha)
        if m:
            atual = m.group(1).strip().lower()
            partes[atual] = []
        elif atual:
            partes[atual].append(linha)
    return {k: "\n".join(v).strip() for k, v in partes.items()}


def ler_peca(pasta):
    pasta = Path(pasta)
    leg = pasta / "legenda.md"
    if not leg.exists():
        sys.exit(f"falta {leg}")
    textos = secoes(leg.read_text(encoding="utf-8"))
    slides = sorted(pasta.glob("slide-*.png"))
    videos = sorted(v for v in pasta.glob("*.mp4") if "720p" not in v.name)
    if slides and videos:
        sys.exit("a pasta tem slides e vídeo: separe antes de agendar")
    if slides:
        tipo, midia = "carrossel", slides
    elif len(videos) == 1:
        tipo, midia = "reels", videos
    else:
        sys.exit("nenhum slide-NN.png nem um único .mp4 completo na pasta")
    return {
        "pasta": str(pasta),
        "tipo": tipo,
        "midia": [str(m) for m in midia],
        "legenda": textos.get("instagram", ""),
        "threads": re.sub(r"\n*Tópico:.*$", "", textos.get("threads", ""), flags=re.S).strip(),
        "alt": textos.get("texto alternativo", ""),
    }


def problemas(peca, canais):
    erros = []
    if peca["tipo"] == "carrossel" and not 2 <= len(peca["midia"]) <= 10:
        erros.append(f"carrossel com {len(peca['midia'])} slides (Instagram aceita 2 a 10)")
    for canal in canais:
        texto = peca["legenda"] if canal == "instagram" else peca["threads"]
        if not texto:
            erros.append(f"legenda.md sem seção de {canal}")
            continue
        if len(texto) > LIMITE_LEGENDA[canal]:
            erros.append(f"legenda de {canal} com {len(texto)} caracteres (máx. {LIMITE_LEGENDA[canal]})")
        if "!" in texto:
            erros.append(f"legenda de {canal} tem exclamação")
        if EMOJI.search(texto):
            erros.append(f"legenda de {canal} tem emoji")
    tags = re.findall(r"#\w+", peca["legenda"])
    if len(tags) > 5:
        erros.append(f"{len(tags)} hashtags no Instagram (máx. 5)")
    return erros


def quando_utc(texto):
    local = datetime.strptime(texto, "%Y-%m-%d %H:%M").replace(tzinfo=FUSO)
    if local <= datetime.now(FUSO):
        sys.exit(f"{texto} já passou")
    return local, local.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def postiz(*args):
    r = subprocess.run(["postiz", *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"postiz {args[0]} falhou:\n{r.stderr or r.stdout}")
    saida = r.stdout.strip()
    inicio = min((i for i in (saida.find("["), saida.find("{")) if i >= 0), default=0)
    return json.loads(saida[inicio:])


def integracoes(canais):
    achadas = {}
    for item in postiz("integrations:list"):
        ident = item.get("identifier", "")
        for canal in canais:
            if ident.startswith(canal) and not item.get("disabled"):
                achadas.setdefault(canal, item["id"])
    faltam = [c for c in canais if c not in achadas]
    if faltam:
        sys.exit(f"canal não conectado no Postiz: {', '.join(faltam)}")
    return achadas


def checar(a):
    peca = ler_peca(a.pasta)
    canais = a.canais.split(",")
    print(f"{peca['tipo']} · {len(peca['midia'])} arquivo(s)")
    for m in peca["midia"]:
        print("  ", Path(m).name)
    print("\nLegenda do Instagram:\n" + peca["legenda"])
    if "threads" in canais:
        print("\nThreads:\n" + peca["threads"])
    erros = problemas(peca, canais)
    print("\n" + ("\n".join("PROBLEMA: " + e for e in erros) if erros else "ok para agendar"))
    return peca, canais, erros


def agendar(a):
    peca, canais, erros = checar(a)
    if erros:
        sys.exit(1)
    local, utc = quando_utc(a.quando)
    print(f"\nhorário: {local:%d/%m/%Y %H:%M} (Brasília) = {utc}")
    if not a.enviar:
        print("plano apenas: nada foi enviado. Repita com --enviar para agendar.")
        return
    if not shutil.which("postiz"):
        sys.exit("CLI postiz não instalado: npm install -g postiz")
    ids = integracoes(canais)
    urls = [postiz("upload", m)["path"] for m in peca["midia"]]
    criados = {}
    for canal, ident in ids.items():
        texto = peca["legenda"] if canal == "instagram" else peca["threads"]
        args = ["posts:create", "-c", texto, "-m", ",".join(urls), "-s", utc, "-i", ident]
        if canal == "instagram":
            args += ["--settings", json.dumps({"post_type": "post"})]
        criados[canal] = postiz(*args)
        print(f"agendado no {canal}")
    REGISTRO.parent.mkdir(exist_ok=True)
    with REGISTRO.open("a", encoding="utf-8") as f:
        f.write(json.dumps({
            "pasta": Path(peca["pasta"]).name, "tipo": peca["tipo"], "quando": a.quando,
            "canais": canais, "postiz": criados,
            "registrado_em": datetime.now(FUSO).isoformat(timespec="minutes"),
        }, ensure_ascii=False) + "\n")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("checar")
    c.add_argument("pasta")
    c.add_argument("--canais", default="instagram")
    g = sub.add_parser("agendar")
    g.add_argument("pasta")
    g.add_argument("--quando", required=True, help='"AAAA-MM-DD HH:MM", horário de Brasília')
    g.add_argument("--canais", default="instagram")
    g.add_argument("--enviar", action="store_true")
    a = p.parse_args()
    {"checar": checar, "agendar": agendar}[a.cmd](a)


if __name__ == "__main__":
    main()
