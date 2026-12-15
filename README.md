# Entorno de pruebas - Gestor de Tareas (Actividad 2)

Pruebas automatizadas con **Pytest** para la aplicación Gestor de Tareas (Python).
Todo el código de pruebas fue generado mediante un asistente de IA.

## Requisitos
- Python 3.10 o superior
- Visual Studio Code con la extensión Python

## Instalación
```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecución
```bash
pytest                                        # todas las pruebas
pytest tests/test_models.py                   # solo unitarias del modelo
pytest --cov=app --cov-report=term-missing    # con cobertura
pytest --cov=app --cov-report=html            # informe HTML en htmlcov/
```

## Estructura
```
app/        código de la aplicación
tests/      conftest.py (fixtures), test_models, test_gestor (unitarias),
            test_integracion (persistencia JSON), test_cli (interfaz de línea de comandos)
```
