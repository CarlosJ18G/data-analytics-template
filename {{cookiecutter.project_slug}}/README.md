# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

**Autor:** {{ cookiecutter.author_name }}

## Estructura del Proyecto
- `config/`: Parámetros y rutas del proyecto.
- `dashboards/`: Archivos de visualización (Power BI, etc.).
- `data/`: Capas `raw` (inmutables), `interim` y `processed`.
- `logs/`: Registros de ejecución del pipeline.
- `notebooks/`: Exploración inicial (EDA).
- `reports/`: Gráficos y reportes de calidad de datos.
- `sql/`: Consultas y scripts SQL.
- `src/`: Módulos productivos del pipeline ETL.
- `tests/`: Pruebas automatizadas con pytest.

## Cómo ejecutar
```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py