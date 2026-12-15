from datetime import date, timedelta
import pytest
from app.models import Tarea


def test_crear_tarea_valida():
    t = Tarea(1, "  Estudiar pytest  ", "alta")
    assert t.titulo == "Estudiar pytest"
    assert t.completada is False


@pytest.mark.parametrize("titulo", ["", "   ", None])
def test_titulo_vacio_lanza_error(titulo):
    with pytest.raises(ValueError, match="vacío"):
        Tarea(1, titulo)


def test_titulo_demasiado_largo():
    with pytest.raises(ValueError, match="100"):
        Tarea(1, "x" * 101)


def test_titulo_limite_100_caracteres_ok():
    assert len(Tarea(1, "x" * 100).titulo) == 100


def test_prioridad_invalida():
    with pytest.raises(ValueError, match="Prioridad"):
        Tarea(1, "algo", "urgente")


def test_tarea_vencida():
    ayer = date.today() - timedelta(days=1)
    assert Tarea(1, "a", fecha_limite=ayer).esta_vencida() is True


def test_tarea_no_vencida_hoy_ni_futura():
    assert Tarea(1, "a", fecha_limite=date.today()).esta_vencida() is False
    assert Tarea(1, "a", fecha_limite=date.today() + timedelta(days=3)).esta_vencida() is False


def test_tarea_completada_no_esta_vencida():
    ayer = date.today() - timedelta(days=1)
    assert Tarea(1, "a", fecha_limite=ayer, completada=True).esta_vencida() is False


def test_tarea_sin_fecha_no_vence():
    assert Tarea(1, "a").esta_vencida() is False


def test_serializacion_ida_y_vuelta():
    t = Tarea(7, "Informe", "baja", date(2026, 12, 31), True)
    t2 = Tarea.desde_dict(t.a_dict())
    assert t2 == t
