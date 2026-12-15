from dataclasses import dataclass, field, asdict
from datetime import date, datetime
from typing import Optional

PRIORIDADES = ("baja", "media", "alta")


@dataclass
class Tarea:
    id: int
    titulo: str
    prioridad: str = "media"
    fecha_limite: Optional[date] = None
    completada: bool = False
    creada: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))

    def __post_init__(self):
        self.titulo = (self.titulo or "").strip()
        if not self.titulo:
            raise ValueError("El título no puede estar vacío")
        if len(self.titulo) > 100:
            raise ValueError("El título no puede superar 100 caracteres")
        if self.prioridad not in PRIORIDADES:
            raise ValueError(f"Prioridad inválida: {self.prioridad}")

    def esta_vencida(self, hoy: Optional[date] = None) -> bool:
        hoy = hoy or date.today()
        return bool(self.fecha_limite and not self.completada and self.fecha_limite < hoy)

    def a_dict(self) -> dict:
        d = asdict(self)
        d["fecha_limite"] = self.fecha_limite.isoformat() if self.fecha_limite else None
        return d

    @classmethod
    def desde_dict(cls, d: dict) -> "Tarea":
        fl = d.get("fecha_limite")
        return cls(
            id=d["id"],
            titulo=d["titulo"],
            prioridad=d.get("prioridad", "media"),
            fecha_limite=date.fromisoformat(fl) if fl else None,
            completada=d.get("completada", False),
            creada=d.get("creada", datetime.now().isoformat(timespec="seconds")),
        )
