# Herramientas de la traducción al castellano

Cómo sacar una versión nueva:

1. Editar el texto en `work/translation/es/done/*.es.json` (y `es/extra/rest.es.json`, `es/variants.json`).
2. `python3 tools/es/apply_es.py` — vuelca el castellano a `work/translation/en/rows`.
3. `sh tools/es/mkchk.sh` — comprueba que ningún diálogo pase de 3 líneas (`/tmp/p_M?.txt`).
   - `longrows.py`, `wcheck.py`, `fixrows.py`, `setrows.py`: buscar y acortar líneas largas.
4. `python3 tools/build.py --version X-es` — compila el BIN (necesita `work/source` extraído del disco japonés).
5. Vídeo de la intro: ver `tools/es/video/LEEME.txt` (jPSXdec + `run.py`).
6. Parche: xdelta del Track 1 japonés al Track 1 nuevo (`pyxdelta.run(origen, nuevo, parche)`).

Gráficos: `work/ui/cm_labels.json` (menús, carteles) y `work/ui/gfx_text.json` (título, intro, créditos).
Fuente gótica: `tools/es/fonts/Pirata.ttf`. Vídeo de YouTube: `tools/es/video/youtube.py`.
Pruebas: Mednafen con BIOS SCPH-1001 (no incluida).
