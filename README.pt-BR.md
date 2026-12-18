# ARA 1870 · Border Crossing Planner

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1870 Border Crossing Planner demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1870 logo" width="96" align="left">

**Documentos prontos, fila cronometrada, margem honesta — cruze a fronteira com calma.**

Verifique a prontidão para fronteira terrestre a partir de validade do passaporte, documentos reunidos, fila esperada, margem de tempo e dias de seguro-viagem; compare travessias fictícias e estime tempo total e documentos faltantes. Tudo roda na sua máquina: sem conta, sem telemetria, sem rede externa, zero dependências (só biblioteca padrão).

<br clear="left">

![A página dashboard escura premium.](assets/print.png)

## O que faz

- Pontuação 0-100 com faixa (excelente / bom / atenção / arriscado), pontos por componente, recomendações para componentes fracos e dois números-chave derivados.
- Página trilíngue — interface completa em inglês (padrão), português e espanhol, seletor EN/PT/ES visível, preferência salva em `localStorage`, layout mobile seguro nos três.
- UI: border barrier line (accent `#f87171`), dark glass dashboard, big numbers, pills — its own layout, no shared skeleton.

- **Validade do passaporte** (`passportMonths`, mo, 0-120, 25 pts) — Mantenha 6+ meses de validade no passaporte.
- **Documentos reunidos** (`documents`, docs, 0-12, 25 pts) — Reúna o conjunto completo de documentos (6 itens).
- **Fila esperada** (`queueMin`, min, 0-600, 20 pts) — Cruze fora do pico para fila abaixo de 20 min.
- **Margem de tempo** (`bufferMin`, min, 0-600, 20 pts) — Reserve 2 h de margem após a travessia.
- **Seguro-viagem** (`insuranceDays`, days, 0-365, 10 pts) — Cubra toda a estadia com seguro-viagem.

![Pontuações da demo, geradas pelo próprio agente (comando `grafico`, determinístico byte a byte).](assets/grafico.svg)

## Exemplo real (demo determinística)

```console
$ ./bin/ara1870 demo
ARA 1870 Border Crossing Planner — demo (fictional data, 2026-12-18)
Items: 6 · Average: 73.27/100 · Best: Coastal Gate (100.0) · Worst: Desert Line Post (13.75)
Bands: excellent 3 · good 0 · watch 2 · risky 1
  Rio Azul Bridge — 99.38 excellent
  Sierra Pass Post — 69.17 watch
  Coastal Gate — 100.0 excellent
  Desert Line Post — 13.75 risky
  Forest Checkpoint — 59.8 watch
  Twin Cities Gate — 97.5 excellent
Recommendations for worst: passportMonths, documents, queueMin, bufferMin, insuranceDays
```

Analise seus próprios valores a partir de um arquivo JSON (veja `exemplo/entrada.json`):

```console
./bin/ara1870 check exemplo/entrada.json
```

## Como rodar

```console
./bin/ara1870 serve
```

Depois abra http://127.0.0.1:18700 — Python, standard library only, zero dependencies.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1870","porta":18700}`
- `GET /api/demo` → fictional demo items, scores and summary (deterministic, offline).
- `POST /api/check` → JSON with the fields above; returns score, band, components, recommendations and derived numbers. Invalid values return `400` with an error code.

## Testes

```console
make check
```

## Privacidade

Tudo roda na sua máquina: sem conta, sem telemetria, sem rede externa, zero dependências (só biblioteca padrão). The server binds only to `127.0.0.1:18700`.

## Limites honestos

Regras de entrada, vistos e documentos exigidos são definidos por autoridades oficiais e mudam com frequência — este caderno nunca substitui fontes oficiais consulares ou da agência de fronteira.

## Licença

MIT — veja [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
