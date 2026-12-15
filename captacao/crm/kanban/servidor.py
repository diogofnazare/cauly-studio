"""Servidor local do CRM kanban.  Uso:  python servidor.py [porta]   (padrão 8765)  ->  http://localhost:8765

Só biblioteca padrão do Python. Lê e grava contatos.json nesta pasta.
"""
import json, os, subprocess, sys, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import contatos as C

AQUI = C.AQUI
RAIZ = os.path.dirname(C.CAPT)  # raiz do cauly-studio (para /brand/)
TRAVA = threading.Lock()
ETAPA_IDS = {e for e, _, _ in C.ETAPAS}


class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=AQUI, **k)

    def log_message(self, *a):
        pass

    def translate_path(self, path):
        if path.startswith("/brand/"):
            return os.path.join(RAIZ, path.split("?")[0].lstrip("/"))
        return super().translate_path(path)

    def _json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        if self.path.startswith("/api/contatos"):
            cs = C.com_ajustes()
            return self._json({"etapas": [{"id": e, "nome": n, "rank": r} for e, n, r in C.ETAPAS],
                               "contatos": list(cs.values()), "funil": C.funil(cs), "modelos": C.MODELOS,
                               "cadencia": C.CADENCIA, "ordem_flags": C.ORDEM_FLAG, "def_flags": C.DEF_FLAG, "grupos_flags": C.GRUPOS_FLAG, "agentes": C.carregar_agentes(), "resultados_agentes": C.resultados_agentes(cs), "resultados_jogadas": __import__("respostas").resultados_jogadas(cs), "playbook": __import__("respostas").carregar_playbook(), "inicio": C.DATA_INICIO})
        if self.path.startswith("/api/conversa"):
            from urllib.parse import urlparse, parse_qs
            h = (parse_qs(urlparse(self.path).query).get("h") or [""])[0]
            for nome in ("conversas-local.json", "conversas.json"):
                try:
                    todas = json.load(open(os.path.join(AQUI, nome), encoding="utf-8"))
                except (OSError, ValueError):
                    continue
                if h in todas:
                    return self._json({"fonte": nome, "msgs": todas[h]})
            return self._json({"fonte": "", "msgs": []})
        if self.path.startswith("/api/persona"):
            try:
                return self._json(json.load(open(os.path.join(AQUI, "persona.json"), encoding="utf-8")))
            except (OSError, ValueError):
                return self._json({})
        if self.path.startswith("/api/mercado"):
            try:
                return self._json(json.load(open(os.path.join(AQUI, "mercado.json"), encoding="utf-8")))
            except (OSError, ValueError):
                return self._json({"plataformas": [], "temas": [], "mapa": {}})
        return super().do_GET()

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        try:
            d = json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            return self._json({"erro": "json inválido"}, 400)
        if self.path == "/api/sincronizar":
            # puxa do GitHub o contatos.json que a automação atualiza (ajustes.json não vai para o git)
            try:
                r = subprocess.run(["git", "pull", "--ff-only", "-q"], cwd=RAIZ, capture_output=True, text=True, timeout=60)
                ok, msg = r.returncode == 0, (r.stderr or r.stdout).strip()[:300]
            except (OSError, subprocess.TimeoutExpired) as e:
                ok, msg = False, str(e)
            return self._json({"ok": ok, "msg": msg})
        with TRAVA:
            cs = C.com_ajustes()
            h = str(d.get("h", ""))
            if h not in cs:
                return self._json({"erro": "contato não encontrado"}, 404)
            aj = C.carregar_ajustes()
            a = aj.setdefault(h, {})
            if self.path == "/api/mover":
                if d.get("etapa") not in ETAPA_IDS:
                    return self._json({"erro": "etapa inválida"}, 400)
                a["etapa"], a["em"] = d["etapa"], C.AGORA()
            elif self.path == "/api/nota":
                a["notas"] = str(d.get("notas", ""))[:4000]
            elif self.path == "/api/reuniao":
                a["reuniao_em"] = str(d.get("reuniao_em", ""))[:16].replace("T", " ")
                a["reuniao_status"] = str(d.get("reuniao_status", ""))[:20]
                if "email_confirmado" in d:
                    a["email_confirmado"] = bool(d["email_confirmado"])
                    a["email_confirmado_em"] = C.hoje_iso()[:10] if d["email_confirmado"] else ""
                    a["agendado_em"] = C.hoje_iso()[:10] if d["email_confirmado"] else ""
            elif self.path == "/api/feito":
                # registra que a mensagem sugerida foi enviada hoje
                c = cs[h]
                acao = (c.get("proxima") or {}).get("acao", "")
                hoje = C.hoje_iso()[:10]
                if acao == "lembrete":
                    a["lembrete_em"] = hoje
                else:
                    seg = (c.get("nossas_seguidas") or (1 if c.get("ultima_de") == "nos" else 0)) if c.get("ultima_de") == "nos" else 0
                    a["feito"] = {"em": hoje, "nossas_seguidas": seg + 1, "acao": acao, "usou_rascunho": bool(c.get("rascunho_fu"))}
                    if c.get("etapa") == "respondeu":
                        a["etapa"], a["em"] = "followup", C.AGORA()
            elif self.path == "/api/proximo":
                a["proximo_passo"] = str(d.get("proximo_passo", ""))[:300]
                a["proximo_em"] = str(d.get("proximo_em", ""))[:10]
            else:
                return self._json({"erro": "rota desconhecida"}, 404)
            C.salvar_ajustes(aj)
            cs = C.com_ajustes()
            return self._json({"ok": True, "contato": cs[h], "funil": C.funil(cs)})

if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f"CRM kanban em http://localhost:{porta}  (Ctrl+C para parar)")
    ThreadingHTTPServer(("127.0.0.1", porta), H).serve_forever()
