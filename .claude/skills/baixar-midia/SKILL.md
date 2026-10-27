---
name: baixar-midia
description: Traz foto, vídeo ou música de banco livre (Pexels, Pixabay, Unsplash) para o acervo da Cauly quando a rede da nuvem bloqueia o download por script. Use sempre que uma peça precisar de mídia que `acervo.py buscar` não encontrou, ou quando o setup listar fotos faltando.
---

# Baixar mídia para o acervo

Na nuvem, scripts não alcançam Pexels, Pixabay, Unsplash nem CDNs (403 no proxy). O caminho que funciona passa
pelo navegador do Diogo e termina no acervo, sem deixar nada no computador dele.

## 0. Procure antes
`python3 engine/tools/acervo.py buscar <termos>`. Só siga se nada servir.

## 1. Baixar pelo navegador
- Use o navegador preferido (built-in browser). Abra a página do item no banco (ex.: `https://www.pexels.com/photo/<id>/`)
  com `preview_start` para confirmar licença e conteúdo.
- Baixe por JavaScript na própria página, já no recorte da peça e com nome previsível `cauly-<fonte>-<id>[-q].<ext>`:

```js
const jobs = [["7156284", false], ["5185088", true]];   // [id, quadrado?]
const out = [];
for (const [id, sq] of jobs) {
  const w = sq ? 800 : 1080, h = sq ? 800 : 1350;
  const url = `https://images.pexels.com/photos/${id}/pexels-photo-${id}.jpeg?auto=compress&cs=tinysrgb&w=${w}&h=${h}&fit=crop&dpr=1`;
  const r = await fetch(url), b = await r.blob(), a = document.createElement("a");
  a.href = URL.createObjectURL(b); a.download = `cauly-pexels-${id}${sq ? "-q" : ""}.jpg`;
  document.body.appendChild(a); a.click(); a.remove(); out.push([a.download, r.status, b.size]);
  await new Promise(z => setTimeout(z, 700));
}
out
```
- Vídeo e música: baixe o arquivo original pelo botão do site ou pelo link direto do arquivo, com o mesmo padrão de nome.
- Anote o tamanho de cada arquivo que o script devolve: é como conferir o que chegou.

## 2. Trazer para a nuvem
- `get_device_info`; se `~/Downloads` não estiver em `connectedFolders`, peça com `device_request_folder_access`
  (uma vez por sessão).
- `device_list_dir` em Downloads. Enquanto o download termina, os arquivos aparecem como `<uuid>.tmp`; espere
  alguns segundos e liste de novo até ver os nomes `cauly-*`.
- `device_stage_files` com os caminhos. Eles chegam em `/mnt/user-data/uploads/Downloads/`.

## 3. Conferir e catalogar
- Monte uma contact sheet e olhe cada item antes de catalogar (conteúdo certo, nada de marca, rosto ou texto
  sensível legível que atrapalhe a peça). Aponte ao Diogo o que tiver problema.
- Para cada arquivo:
  `python3 engine/tools/acervo.py adicionar <arquivo> --tipo foto --fonte pexels --nome <id>[-q] --url https://www.pexels.com/photo/<id>/ --tags a,b,c --desc "..."`
  Fotos citadas em briefs como `assets/fotos/pexels/<id>.jpg` precisam de `--nome <id>` exato para o atalho funcionar.
- Salve: `python3 engine/tools/acervo.py salvar "mensagem"` (ou commit e push no `../cauly-acervo`).

## 4. Limpar o computador do Diogo
- Só depois do push do acervo: `device_request_delete_permission` para a pasta Downloads e
  `device_bash` com `rm` apenas dos arquivos `cauly-*` que você baixou. Liste a pasta no fim para confirmar.

## 5. Fechar
- `./setup.sh` não deve listar mais fotos faltando. Renderize uma peça que usa a mídia nova e confira a contact sheet.
