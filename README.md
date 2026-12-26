# A Coroa Partida

JRPG medieval com captura de criaturas. Site estático, instalável (PWA), publicado pelo GitHub Pages a partir da raiz do ramo principal.

## Atualizar

1. Altere `index.html` (todo o jogo) ou os modelos em `modelos/`.
2. Rode `python3 publicar.py VERSAO` (ex.: `2026.12.26-2`), que recalcula `arquivos.json`.
3. Envie as mudanças. O jogo instalado pega a versão nova ao ser reaberto e baixa só os modelos que mudaram.

O save fica no navegador (`localStorage`, chave `coroa`): não mude o endereço do site nem o formato sem migração.

## Tamanho e armazém

- Modelos passam por `ferramentas/compacta.mjs` antes do envio (malha em meshopt, texturas em WebP e gzip por fora).
- Se o site passar de 1 GB: ponha a pasta `modelos/` em outra hospedagem que permita acesso externo (CORS) e crie `armazem.json` com `url` e `pasta`. O endereço do jogo e o save não mudam.

## Pastas

- `modelos/criaturas/NNN.glb`: qualidade Alta; `_m`, `_l` e `_b`: versões mais leves. `modelos/arenas/0..3.glb`: vale, pântano, serra, ermos.
- `ferramentas/`: programas que geram arenas e o Solvexa. `esculpe.py` precisa de `000_esqueleto.glb` copiado como `orig.glb`.

## Créditos

Pinturas e textura de grama: The Battle for Wesnoth (wesnoth.org), GPL v2+ / CC BY-SA 4.0. Three.js r128: licença MIT (`lib/three-LICENSE.txt`).
