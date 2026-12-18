<p align="center"><img src="assets/demo.gif" alt="ARA 1826 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1826 logo" width="120"></p>

# ARA 1826 — Planificador de Transporte para Senderos

**Acceso al sendero, lanzaderas y el último regreso, con margen de sobra.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1826/actions/workflows/ci.yml/badge.svg)

## Qué hace

Compara formas de llegar al sendero y volver: hora de llegada, fin de la caminata, margen frente a la última lanzadera/autobús, coste y la mejor opción.

- Panel oscuro premium con metáfora visual propia, números grandes y tarjetas de cristal
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión
- Gráfico (`assets/grafico.svg`) generado por el propio código, verificado byte a byte

## Interfaz

![ARA 1826](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1826 demo
./bin/ara1826 plan exemplo/acessos.json
./bin/ara1826 grafico assets/grafico.svg
./bin/ara1826 serve   # http://127.0.0.1:18260
make check
```

## Demo determinista

```text
ARA 1826 — Hiking Transport Planner (demo, 2026-12-18)
- name=Carro Alugado · mode=car · arrival=06:45 · return_margin_min=420 · cost=150 · status=best
- name=Shuttle do Parque · mode=shuttle · arrival=07:25 · return_margin_min=200 · cost=40 · status=feasible
- name=Ônibus Rural · mode=bus · arrival=08:20 · return_margin_min=85 · cost=18 · status=feasible
- name=Táxi Local · mode=taxi · arrival=08:50 · return_margin_min=-5 · cost=110 · status=blocked
feasible=3 · best_margin_min=420min · cheapest_feasible=18 · earliest_arrival_min=405min
verdict=feasible warnings=none
```

## Ejemplo de entrada

Mira [`exemplo/`](exemplo/): datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Edita el JSON en la página o pasa tu archivo al comando `plan`.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | comprobación de salud |
| GET | `/api/demo` | resultado de la demo determinista |
| POST | `/api/plan` | analiza tu plan en JSON |

Health returns `{"ok":true,"agente":"ara1826","porta":18260}`.

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Los horarios son los que escribes; las lanzaderas cambian con la temporada y el clima. Confirma el último regreso con el operador o el parque antes de empezar.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
