# Tablero de videojuegos con RAWG

Este proyecto usa Streamlit y RAWG API. El entregable cuenta con controles laterales,
indicadores, cuatro gráficas y manejo de errores.

**App publicada:** https://tablero-api-videojuegos-dxispem3jdfpxb7n9mxq95.streamlit.app/

**Repositorio público:** https://github.com/manuurc12-hash/tablero-api-videojuegos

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
`.streamlit/secrets.toml.ejemplo`, las capturas del tablero y el reporte PDF.
En Streamlit Cloud agrega:

```toml
mi_token = "TU_CLAVE"
```
