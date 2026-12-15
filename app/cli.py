import argparse
import sys
from datetime import date
from .gestor import GestorTareas, TareaNoEncontrada
from .storage import AlmacenJSON


def construir_parser():
    p = argparse.ArgumentParser(prog="tareas")
    p.add_argument("--datos", default="tareas.json")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("agregar")
    a.add_argument("titulo")
    a.add_argument("--prioridad", default="media")
    a.add_argument("--limite", help="YYYY-MM-DD")
    sub.add_parser("listar")
    c = sub.add_parser("completar")
    c.add_argument("id", type=int)
    e = sub.add_parser("eliminar")
    e.add_argument("id", type=int)
    sub.add_parser("stats")
    return p


def main(argv=None) -> int:
    args = construir_parser().parse_args(argv)
    g = GestorTareas(AlmacenJSON(args.datos))
    try:
        if args.cmd == "agregar":
            lim = date.fromisoformat(args.limite) if args.limite else None
            t = g.agregar(args.titulo, args.prioridad, lim)
            print(f"Tarea {t.id} creada: {t.titulo}")
        elif args.cmd == "listar":
            if not g.tareas:
                print("No hay tareas")
            for t in g.tareas:
                marca = "x" if t.completada else " "
                print(f"[{marca}] {t.id}. {t.titulo} ({t.prioridad})")
        elif args.cmd == "completar":
            g.completar(args.id)
            print(f"Tarea {args.id} completada")
        elif args.cmd == "eliminar":
            g.eliminar(args.id)
            print(f"Tarea {args.id} eliminada")
        elif args.cmd == "stats":
            s = g.estadisticas()
            print(f"Total: {s['total']} | Completadas: {s['completadas']} | Pendientes: {s['pendientes']} | {s['porcentaje']}%")
        return 0
    except (ValueError, TareaNoEncontrada) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
