"""Teste ponta a ponta do kit de edição (11/11/2026): voz bruta → Whisper → cortes FFmpeg → brief reels-broll com
callouts do HyperFrames → storyboard → render. Roteiro de teste (take de narração antigo, 1ª pessoa do plural, só para
validar o fluxo, não é peça para publicar). Rodar via engine/tools/edicao/teste_ponta_a_ponta.sh.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from briefs_b import B

def kit():
    b = B("kit-teste")
    tp = lambda *bl: {"pos": "topo", "blocos": list(bl)}
    ct = lambda *bl: {"pos": "centro", "blocos": list(bl)}
    t_lanche = b.t(0)
    b1 = b.bloco("titulo:**Lanche.**", at=0); b1["linhas"][0]["p"][0][1] = -1   # gancho já no quadro 0
    b2 = b.bloco("setup:você anotou isso | titulo:na consulta.")
    b.cena(de=0, fundo="claro", obj={"tipo": "nota", "at": 0, "linhas": [{"txt": "lanche", "at": t_lanche + .05, "d": .5}]},
           texto=tp(b1, b2))
    de2 = b.t() - .12
    b.cena(de=de2, entra="mergulho", fundo="escuro", texto=ct(b.bloco("titulo:lanche | destaque:**o quê?**")))
    de3 = b.t() - .12; k3 = b.k
    b3 = b.bloco("setup:enquanto você escreve, | titulo:a paciente -continua falando,")
    cai = b.t(b.k + 6) + .1
    falas = [{"txt": t, "x": x, "y": y, "rot": r, "at": de3 + .25 + i * .32, "cai": cai + i * .04, "dx": 70 if i % 2 else -70, "gira": 10 if i % 2 else -10}
             for i, (t, x, y, r) in enumerate([("trabalho até as sete", 96, 860, -3), ("como na rua", 640, 950, 4), ("pulo o lanche", 220, 1060, 2),
                                               ("à tarde dá fome", 560, 1170, -4), ("tomo café", 140, 1280, 3)])]
    b4 = b.bloco("setup:e o que ela disse | titulo:fica pelo **__caminho.__**")
    b.cena(de=de3, entra="flash", fundo="claro", falas=falas, texto=tp(b3, b4))
    de4 = b.t() - .12
    b5 = b.bloco("setup:na hora de prescrever, | titulo:sobra um papel | titulo:sem **contexto.**")
    b.cena(de=de4, entra="flash", fundo="escuro", obj={"tipo": "nota", "at": de4, "linhas": [{"txt": "lanche", "at": de4 - 1, "d": .1}],
           "vazia": {"at": de4 + 1.2, "linha": 1}}, texto=tp(b5))
    b.cena(de=b.dur_voz + .15, entra="mergulho", fundo="escuro")   # fecho limpo para a logo no centro
    callouts = [  # HyperFrames (engine/tools/edicao/hf.py): renderizados com alfa e sobrepostos depois do render
        {"tipo": "anel", "at": round(t_lanche + .55, 2), "dur": 1.9, "x": 292, "y": 828, "w": 196, "h": 88, "texto": "só isso"},
        {"tipo": "pilula", "at": round(de4 + 1.6, 2), "dur": 2.4, "x": 400, "y": 1080, "texto": "o resto se perdeu"},
    ]
    legenda = {"densidade": "curta", "instagram": "Teste interno do kit de edição. Não publicar.", "hashtags": []}
    b.salvar("2026-11-11-kit-teste-broll", legenda, logo_at=b.dur_voz + .3, extra={"callouts": callouts, "teste": True}, voz="Diego (take antigo)")

if __name__ == "__main__":
    kit()
