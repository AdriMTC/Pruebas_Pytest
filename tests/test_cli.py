from app.cli import main


def test_cli_agregar_y_listar(ruta_datos, capsys):
    assert main(["--datos", ruta_datos, "agregar", "Tarea CLI", "--prioridad", "alta"]) == 0
    assert main(["--datos", ruta_datos, "listar"]) == 0
    salida = capsys.readouterr().out
    assert "Tarea 1 creada" in salida
    assert "[ ] 1. Tarea CLI (alta)" in salida


def test_cli_listar_vacio(ruta_datos, capsys):
    main(["--datos", ruta_datos, "listar"])
    assert "No hay tareas" in capsys.readouterr().out


def test_cli_completar_y_stats(ruta_datos, capsys):
    main(["--datos", ruta_datos, "agregar", "a"])
    main(["--datos", ruta_datos, "completar", "1"])
    main(["--datos", ruta_datos, "stats"])
    assert "100.0%" in capsys.readouterr().out


def test_cli_error_tarea_inexistente(ruta_datos, capsys):
    assert main(["--datos", ruta_datos, "eliminar", "42"]) == 1
    assert "Error" in capsys.readouterr().err


def test_cli_error_titulo_vacio(ruta_datos, capsys):
    assert main(["--datos", ruta_datos, "agregar", " "]) == 1
    assert "vacío" in capsys.readouterr().err


def test_cli_eliminar_exitoso(ruta_datos, capsys):
    main(["--datos", ruta_datos, "agregar", "a"])
    assert main(["--datos", ruta_datos, "eliminar", "1"]) == 0
    assert "eliminada" in capsys.readouterr().out
