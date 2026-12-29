# ICNS Maker

Aplicación de macOS para convertir imágenes PNG en iconos ICNS con CustomTkinter, Pillow e `iconutil`.

Arrastra un PNG a la ventana o selecciónalo con el botón. Pulsa **Convert to ICNS** para guardar el icono junto al PNG. Desmarca **Delete iconset folder after conversion** si quieres conservar las imágenes de cada tamaño.

**Aviso** La conversión elimina cualquier carpeta `.iconset` previa con el mismo nombre que el PNG, incluso si desmarcas la casilla.

## Ejecutar desde el código

Probado en macOS con Apple Silicon y Python 3.12 con Tk. Desde la raíz del repositorio ejecuta lo siguiente.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
```

## Crear la aplicación

Con el entorno virtual activo, ejecuta estos comandos.

```sh
python -m PyInstaller "ICNS maker.spec"
open "dist/ICNS Maker.app"
```

## Estructura

- `src/main.py` contiene la versión activa 1.0, basada en `icons10.py`.
- `src/assets/` contiene la imagen de vista previa y el icono de la aplicación.
- `design/` reúne los originales gráficos y la paleta de colores.
- `archive/versions/` conserva las diez iteraciones originales como referencia. Las rutas de recursos corresponden a su estructura original.
- `archive/` también conserva el primer diseño, las notas antiguas y la copia de TkDND que ahora proporciona `tkinterdnd2`.
- Git ignora los resultados de compilación en `build/` y `dist/`, así como las compilaciones antiguas en `archive/generated/`.
