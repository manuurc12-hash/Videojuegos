# Tablero de videojuegos con RAWG

Este proyecto usa Streamlit y RAWG API. El entregable cuenta con controles laterales,
indicadores, cuatro gráficas y manejo de errores.

## Configuración local

1. Crea una clave gratuita en RAWG.
2. Copia `.streamlit/secrets.toml.ejemplo` a `.streamlit/secrets.toml`.
3. Sustituye `AQUI_VA_TU_TOKEN` por tu clave.
4. Instala dependencias y ejecuta:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

No subas `.streamlit/secrets.toml` al repositorio.

## Publicación

Sube a un repositorio público `app.py`, `requirements.txt`, `.gitignore`,
`.streamlit/secrets.toml.ejemplo` y el reporte PDF. En Streamlit Cloud agrega:

```toml
mi_token = "TU_CLAVE"
```
