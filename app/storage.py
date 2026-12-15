import json
import os
from typing import List
from .models import Tarea


class AlmacenJSON:
    def __init__(self, ruta: str):
        self.ruta = ruta

    def cargar(self) -> List[Tarea]:
        if not os.path.exists(self.ruta):
            return []
        with open(self.ruta, "r", encoding="utf-8") as f:
            try:
                datos = json.load(f)
            except json.JSONDecodeError as e:
                raise ValueError(f"Archivo de datos corrupto: {e}") from e
        return [Tarea.desde_dict(d) for d in datos]

    def guardar(self, tareas: List[Tarea]) -> None:
        with open(self.ruta, "w", encoding="utf-8") as f:
            json.dump([t.a_dict() for t in tareas], f, ensure_ascii=False, indent=2)
