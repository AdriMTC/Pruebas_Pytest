import json
from datetime import date
import pytest
from app.gestor import GestorTareas
from app.storage import AlmacenJSON


def test_persistencia_entre_sesiones(ruta_datos):
    g1 = GestorTareas(AlmacenJSON(ruta_datos))
    g1.agregar("Persistente", "alta", date(2026, 12, 31))
    g1.completar(1)
    g2 = GestorTareas(AlmacenJSON(ruta_datos))
    t = g2.obtener(1)
    assert (t.titulo, t.prioridad, t.completada) == ("Persistente", "alta", True)
    assert t.fecha_limite == date(2026, 12, 31)


def test_archivo_json_bien_formado(gestor_persistente, ruta_datos):
    gestor_persistente.agregar("ñandú con tilde")
    with open(ruta_datos, encoding="utf-8") as f:
        datos = json.load(f)
    assert datos[0]["titulo"] == "ñandú con tilde"


def test_archivo_inexistente_devuelve_lista_vacia(ruta_datos):
    assert AlmacenJSON(ruta_datos).cargar() == []


def test_archivo_corrupto_lanza_error(ruta_datos):
    with open(ruta_datos, "w") as f:
        f.write("{no es json")
    with pytest.raises(ValueError, match="corrupto"):
        GestorTareas(AlmacenJSON(ruta_datos))


def test_eliminar_se_refleja_en_disco(ruta_datos):
    g = GestorTareas(AlmacenJSON(ruta_datos))
    g.agregar("a"); g.agregar("b")
    g.eliminar(1)
    assert [t.titulo for t in GestorTareas(AlmacenJSON(ruta_datos)).tareas] == ["b"]


def test_flujo_completo_usuario(ruta_datos):
    g = GestorTareas(AlmacenJSON(ruta_datos))
    g.agregar("Diseñar", "alta"); g.agregar("Probar", "media"); g.agregar("Entregar", "baja")
    g.completar(1)
    g.eliminar(3)
    g = GestorTareas(AlmacenJSON(ruta_datos))
    assert g.estadisticas() == {"total": 2, "completadas": 1, "pendientes": 1, "porcentaje": 50.0}
