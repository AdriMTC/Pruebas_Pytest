from datetime import date, timedelta
import pytest
from app.gestor import TareaNoEncontrada


def test_agregar_asigna_ids_consecutivos(gestor):
    assert gestor.agregar("a").id == 1
    assert gestor.agregar("b").id == 2


def test_id_no_se_reutiliza_tras_eliminar_intermedia(gestor):
    gestor.agregar("a"); gestor.agregar("b"); gestor.agregar("c")
    gestor.eliminar(2)
    assert gestor.agregar("d").id == 4


def test_completar_tarea(gestor):
    t = gestor.agregar("a")
    gestor.completar(t.id)
    assert gestor.obtener(t.id).completada is True


def test_completar_inexistente(gestor):
    with pytest.raises(TareaNoEncontrada):
        gestor.completar(99)


def test_eliminar_tarea(gestor):
    t = gestor.agregar("a")
    gestor.eliminar(t.id)
    assert gestor.tareas == []


def test_eliminar_inexistente(gestor):
    with pytest.raises(TareaNoEncontrada):
        gestor.eliminar(1)


def test_buscar_ignora_mayusculas(gestor):
    gestor.agregar("Comprar LECHE"); gestor.agregar("Estudiar")
    assert [t.titulo for t in gestor.buscar("leche")] == ["Comprar LECHE"]


def test_buscar_sin_resultados(gestor):
    gestor.agregar("a")
    assert gestor.buscar("zzz") == []


def test_filtrar_por_prioridad_y_estado(gestor):
    gestor.agregar("a", "alta"); b = gestor.agregar("b", "alta"); gestor.agregar("c", "baja")
    gestor.completar(b.id)
    assert len(gestor.filtrar(prioridad="alta")) == 2
    assert [t.titulo for t in gestor.filtrar(prioridad="alta", completada=False)] == ["a"]
    assert len(gestor.filtrar(completada=True)) == 1


def test_vencidas(gestor):
    ayer = date.today() - timedelta(days=1)
    gestor.agregar("vieja", fecha_limite=ayer)
    gestor.agregar("futura", fecha_limite=date.today() + timedelta(days=5))
    assert [t.titulo for t in gestor.vencidas()] == ["vieja"]


def test_estadisticas_vacio(gestor):
    assert gestor.estadisticas() == {"total": 0, "completadas": 0, "pendientes": 0, "porcentaje": 0.0}


def test_estadisticas_con_datos(gestor):
    gestor.agregar("a"); gestor.agregar("b"); gestor.agregar("c")
    gestor.completar(1)
    s = gestor.estadisticas()
    assert s["completadas"] == 1 and s["pendientes"] == 2 and s["porcentaje"] == 33.3
