import json, sys
from .core import analyze, demo_text, grafico_svg

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print("ara1870 1.0.0"); return 0
    if cmd == "demo":
        print(demo_text()); return 0
    if cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as fh: fh.write(svg)
        else:
            sys.stdout.write(svg)
        return 0
    if cmd == "serve":
        from .server import serve; serve(); return 0
    if cmd == "check":
        if len(args) < 2:
            print("usage: ara1870 check <file.json>", file=sys.stderr); return 2
        try:
            with open(args[1], encoding="utf-8") as fh:
                print(json.dumps(analyze(json.load(fh)), indent=2))
            return 0
        except Exception as exc:
            print(f"error: {exc}", file=sys.stderr); return 1
    print("usage: ara1870 [demo|check <file.json>|grafico [path]|serve|--version]", file=sys.stderr)
    return 2
