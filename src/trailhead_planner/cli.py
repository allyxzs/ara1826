import json, sys
from .core import AGENT, DEMO, PORT, analyze, chart_svg
from .server import serve

TITLES = {"en": "ARA 1826 — Hiking Transport Planner (demo, 2026-12-18)",
          "pt": "ARA 1826 — Planejador de Transporte para Trilha (demo, 2026-12-18)",
          "es": "ARA 1826 — Planificador de Transporte para Senderos (demo, 2026-12-18)"}

def show(result, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for r in result["rows"]:
        print("- " + " · ".join(f"{k}={v}" for k, v in r.items()))
    print(" · ".join(f"{m['key']}={m['value']}{m['unit']}" for m in result["metrics"]))
    print(f"verdict={result['verdict']} warnings={','.join(result['warnings']) or 'none'}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in argv:
        i = argv.index("--lang")
        if i + 1 < len(argv) and argv[i+1] in TITLES: lang = argv[i+1]
        argv = argv[:i] + argv[i+2:]
    cmd = argv[0] if argv else "demo"
    try:
        if cmd in ("--version", "version"):
            print(f"{AGENT} 1.0.0"); return 0
        if cmd == "demo":
            show(analyze(DEMO), lang); return 0
        if cmd == "plan":
            if len(argv) < 2:
                print("usage: ara1826 plan exemplo/acessos.json", file=sys.stderr); return 2
            with open(argv[1], encoding="utf-8") as f:
                show(analyze(json.load(f)), lang)
            return 0
        if cmd == "grafico":
            out = argv[1] if len(argv) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f: f.write(chart_svg())
            print("wrote", out); return 0
        if cmd == "serve":
            serve(); return 0
        print("commands: demo | plan <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]", file=sys.stderr)
        return 2
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
