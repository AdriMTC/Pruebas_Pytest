from datetime import date
from typing import List, Optional
from .models import Tarea
from .storage import AlmacenJSON


class TareaNoEncontrada(Exception):
    pass


class GestorTareas:
    def __init__(self, almacen: Optional[AlmacenJSON] = None):
        self.almacen = almacen
        self.tareas: List[Tarea] = almacen.cargar() if almacen else []

    def _siguiente_id(self) -> int:
        return max((t.id for t in self.tareas), default=0) + 1

    def _persistir(self):
        if self.almacen:
            self.almacen.guardar(self.tareas)

    def agregar(self, titulo, prioridad="media", fecha_limite: Optional[date] = None) -> Tarea:
        t = Tarea(self._siguiente_id(), titulo, prioridad, fecha_limite)
        self.tareas.append(t)
        self._persistir()
        return t

    def obtener(self, id_: int) -> Tarea:
        for t in self.tareas:
            if t.id == id_:
                return t
        raise TareaNoEncontrada(f"No existe la tarea {id_}")

    def completar(self, id_: int) -> Tarea:
        t = self.obtener(id_)
        t.completada = True
        self._persistir()
        return t

    def eliminar(self, id_: int) -> None:
        t = self.obtener(id_)
        self.tareas.remove(t)
        self._persistir()

    def buscar(self, texto: str) -> List[Tarea]:
        texto = texto.lower()
        return [t for t in self.tareas if texto in t.titulo.lower()]

    def filtrar(self, prioridad: Optional[str] = None, completada: Optional[bool] = None) -> List[Tarea]:
        res = self.tareas
        if prioridad is not None:
            res = [t for t in res if t.prioridad == prioridad]
        if completada is not None:
            res = [t for t in res if t.completada == completada]
        return list(res)

    def vencidas(self, hoy: Optional[date] = None) -> List[Tarea]:
        return [t for t in self.tareas if t.esta_vencida(hoy)]

    def estadisticas(self) -> dict:
        total = len(self.tareas)
        hechas = sum(t.completada for t in self.tareas)
        return {
            "total": total,
            "completadas": hechas,
            "pendientes": total - hechas,
            "porcentaje": round(hechas * 100 / total, 1) if total else 0.0,
        }
