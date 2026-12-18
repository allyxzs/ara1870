# ARA 1870 · Border Crossing Planner

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1870 Border Crossing Planner demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1870 logo" width="96" align="left">

**Documentos listos, fila cronometrada, margen honesto — cruce la frontera con calma.**

Compruebe la preparación para frontera terrestre según vigencia del pasaporte, documentos reunidos, fila esperada, margen de tiempo y días de seguro de viaje; compare cruces ficticios y estime tiempo total y documentos faltantes. Todo funciona en su máquina: sin cuenta, sin telemetría, sin red externa, cero dependencias (solo biblioteca estándar).

<br clear="left">

![La página panel oscura premium.](assets/print.png)

## Qué hace

- Puntuación 0-100 con nivel (excelente / bueno / atención / arriesgado), puntos por componente, recomendaciones para componentes débiles y dos cifras clave derivadas.
- Página trilingüe — interfaz completa en inglés (predeterminado), portugués y español, selector EN/PT/ES visible, preferencia guardada en `localStorage`, diseño móvil seguro en los tres.
- UI: border barrier line (accent `#f87171`), dark glass dashboard, big numbers, pills — its own layout, no shared skeleton.

- **Vigencia del pasaporte** (`passportMonths`, mo, 0-120, 25 pts) — Mantenga 6+ meses de vigencia en el pasaporte.
- **Documentos reunidos** (`documents`, docs, 0-12, 25 pts) — Reúna el conjunto completo de documentos (6 ítems).
- **Fila esperada** (`queueMin`, min, 0-600, 20 pts) — Cruce fuera de hora pico para fila menor de 20 min.
- **Margen de tiempo** (`bufferMin`, min, 0-600, 20 pts) — Reserve 2 h de margen tras el cruce.
- **Seguro de viaje** (`insuranceDays`, days, 0-365, 10 pts) — Cubra toda la estancia con seguro de viaje.

![Puntuaciones de la demo, generadas por el propio agente (comando `grafico`, determinista byte a byte).](assets/grafico.svg)

## Ejemplo real (demo determinista)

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

Analice sus propios valores desde un archivo JSON (vea `exemplo/entrada.json`):

```console
./bin/ara1870 check exemplo/entrada.json
```

## Cómo ejecutar

```console
./bin/ara1870 serve
```

Luego abra http://127.0.0.1:18700 — Python, standard library only, zero dependencies.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1870","porta":18700}`
- `GET /api/demo` → fictional demo items, scores and summary (deterministic, offline).
- `POST /api/check` → JSON with the fields above; returns score, band, components, recommendations and derived numbers. Invalid values return `400` with an error code.

## Pruebas

```console
make check
```

## Privacidad

Todo funciona en su máquina: sin cuenta, sin telemetría, sin red externa, cero dependencias (solo biblioteca estándar). The server binds only to `127.0.0.1:18700`.

## Límites honestos

Las reglas de entrada, visados y documentos exigidos los fijan autoridades oficiales y cambian a menudo — este cuaderno nunca sustituye fuentes oficiales consulares o de la agencia fronteriza.

## Licencia

MIT — vea [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
