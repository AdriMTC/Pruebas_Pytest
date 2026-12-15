import pytest
from app.gestor import GestorTareas
from app.storage import AlmacenJSON


@pytest.fixture
def gestor():
    return GestorTareas()


@pytest.fixture
def ruta_datos(tmp_path):
    return str(tmp_path / "tareas.json")


@pytest.fixture
def gestor_persistente(ruta_datos):
    return GestorTareas(AlmacenJSON(ruta_datos))
