<p align="center"><img src="assets/demo.gif" alt="ARA 1826 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1826 logo" width="120"></p>

# ARA 1826 — Planejador de Transporte para Trilha

**Acesso à trilha, transfers e a última volta — com folga de sobra.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1826/actions/workflows/ci.yml/badge.svg)

## O que faz

Compara jeitos de chegar à trilha e voltar: hora de chegada, fim da caminhada, folga contra o último transfer/ônibus, custo e a melhor opção ranqueada.

- Dashboard escuro premium com metáfora visual própria, números grandes e cartões de vidro
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline
- Gráfico (`assets/grafico.svg`) gerado pelo próprio código, conferido byte a byte

## Interface

![ARA 1826](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1826 demo
./bin/ara1826 plan exemplo/acessos.json
./bin/ara1826 grafico assets/grafico.svg
./bin/ara1826 serve   # http://127.0.0.1:18260
make check
```

## Demo determinística

```text
ARA 1826 — Hiking Transport Planner (demo, 2026-12-18)
- name=Carro Alugado · mode=car · arrival=06:45 · return_margin_min=420 · cost=150 · status=best
- name=Shuttle do Parque · mode=shuttle · arrival=07:25 · return_margin_min=200 · cost=40 · status=feasible
- name=Ônibus Rural · mode=bus · arrival=08:20 · return_margin_min=85 · cost=18 · status=feasible
- name=Táxi Local · mode=taxi · arrival=08:50 · return_margin_min=-5 · cost=110 · status=blocked
feasible=3 · best_margin_min=420min · cheapest_feasible=18 · earliest_arrival_min=405min
verdict=feasible warnings=none
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Edite o JSON na página ou passe seu arquivo ao comando `plan`.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | verificação de saúde |
| GET | `/api/demo` | resultado da demo determinística |
| POST | `/api/plan` | analisa seu plano em JSON |

Health returns `{"ok":true,"agente":"ara1826","porta":18260}`.

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Horários são os que você digita; transfers mudam com estação e clima. Confirme a última volta com a operadora ou o parque antes de começar a trilha.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
