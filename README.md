# Métodos de Optimización — Sitio del curso

Ejemplos en Python de **INGT1030 — Métodos de Optimización**, Universidad Mayor,
semestre 2026-2. Sitio construido con [Jupyter Book](https://jupyterbook.org)
y publicado en GitHub Pages.

**Sitio publicado:** <https://gsilvaoelker.github.io/metodos-optimizacion/>

## Contenido

| Semana | Notebook | Tema |
|---|---|---|
| 3 | `unidad1/01_series_taylor.ipynb` | Series de Taylor y error de truncamiento |
| 4 | `unidad1/02_ecuaciones_no_lineales_tir.ipynb` | Bisección, Newton-Raphson, secante. Aplicación: TIR |
| 7 | `unidad1/03_condiciones_optimalidad.ipynb` | FONC/SONC/SOSC, matrices definidas positivas |

Los algoritmos reutilizables están en `unidad1/metodos_unidad1.py`; los
notebooks lo importan y muestran su código fuente, sin duplicarlo.

Unidades 2, 3 y 4: pendientes.

---

## 1. Abrir los notebooks en Colab

Es la vía recomendada para los estudiantes: **no requiere instalar nada**.

- Desde el sitio: haz clic en la insignia **Open in Colab** al comienzo de cada
  capítulo, o en el ícono del cohete de la barra superior derecha.
- Directamente por URL:

  ```
  https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad1/01_series_taylor.ipynb
  https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad1/02_ecuaciones_no_lineales_tir.ipynb
  https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad1/03_condiciones_optimalidad.ipynb
  ```

El patrón general es:

```
https://colab.research.google.com/github/<usuario>/<repositorio>/blob/<rama>/<ruta-al-notebook>
```

En Colab, numpy, scipy, matplotlib, pandas y sympy ya vienen instalados. La
primera celda de código de los notebooks 02 y 03 descarga `metodos_unidad1.py`
desde este repositorio de forma automática.

---

## 2. Ejecutar el sitio localmente

Requiere Python 3.11 o superior.

```bash
git clone https://github.com/gsilvaoelker/metodos-optimizacion.git
cd metodos-optimizacion

python3 -m venv .venv
source .venv/bin/activate          # en Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

Para trabajar en los notebooks con JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

Ejecutar un notebook completo sin abrir la interfaz (útil para verificar que no
se rompió nada):

```bash
cd unidad1
jupyter execute 01_series_taylor.ipynb
```

---

## 3. Construir el Jupyter Book

Desde la raíz del repositorio:

```bash
jupyter-book build .
```

El sitio queda en `_build/html/`. Para abrirlo:

```bash
open _build/html/index.html          # macOS
xdg-open _build/html/index.html      # Linux
start _build\html\index.html         # Windows
```

Construcción estricta, idéntica a la que corre en GitHub Actions (falla ante
cualquier advertencia):

```bash
jupyter-book build . --warningiserror
```

Los notebooks se **re-ejecutan en cada construcción** (`execute_notebooks:
force` en `_config.yml`), así que el sitio publicado nunca muestra resultados
obsoletos y la construcción falla si un notebook deja de funcionar.

Si necesitas partir de cero:

```bash
jupyter-book clean . --all
```

---

## 4. Publicar en GitHub Pages

La publicación es automática: el workflow `.github/workflows/publicar-sitio.yml`
construye y despliega el sitio en cada `push` a `main`.

### Configuración inicial (una sola vez)

> **En este repositorio ya está hecha.** Los pasos siguientes quedan
> documentados por si hay que reconstruirlo desde cero o replicarlo en otro
> curso. Para el uso diario basta la sección *Publicaciones posteriores*.

1. Crea el repositorio `metodos-optimizacion` en GitHub, **público** (GitHub
   Pages requiere repositorio público en las cuentas gratuitas).

2. Sube el contenido de esta carpeta:

   ```bash
   git init
   git add .
   git commit -m "Sitio del curso: Unidad 1"
   git branch -M main
   git remote add origin https://github.com/gsilvaoelker/metodos-optimizacion.git
   git push -u origin main
   ```

3. **Activa GitHub Pages con GitHub Actions.** Este paso es manual y el workflow
   no puede hacerlo por sí solo:

   En el repositorio → **Settings** → **Pages** → sección *Build and deployment*
   → en **Source** elige **GitHub Actions** (no «Deploy from a branch»).

4. Espera a que termine el workflow (pestaña **Actions**, unos 2–3 minutos). El
   sitio queda en:

   <https://gsilvaoelker.github.io/metodos-optimizacion/>

### Publicaciones posteriores

```bash
git add .
git commit -m "Descripción del cambio"
git push
```

Eso es todo: el workflow construye y publica solo. También puedes lanzarlo a
mano desde **Actions** → *Construir y publicar el sitio* → **Run workflow**.

---

## 5. Agregar una unidad nueva

1. Crea la carpeta `unidadN/` con los notebooks y, si corresponde, su módulo
   `metodos_unidadN.py`.
2. Agrega el bloque en `_toc.yml`:

   ```yaml
     - caption: Unidad N — Título
       chapters:
         - file: unidadN/01_nombre_del_notebook
   ```

   Sin la extensión `.ipynb`.
3. Agrega la fila correspondiente a la tabla de `intro.md`.
4. `git push`.

---

## Estructura del repositorio

```
.
├── .github/workflows/publicar-sitio.yml   Construcción y despliegue automáticos
├── _config.yml                            Configuración de Jupyter Book
├── _toc.yml                               Tabla de contenidos
├── requirements.txt                       Dependencias para construir el sitio
├── intro.md                               Página de inicio
├── como_usar.md                           Instrucciones para estudiantes
└── unidad1/
    ├── metodos_unidad1.py                 Algoritmos reutilizables
    ├── 01_series_taylor.ipynb
    ├── 02_ecuaciones_no_lineales_tir.ipynb
    └── 03_condiciones_optimalidad.ipynb
```

## Problemas frecuentes

**`jupyter-book: command not found`** — falta activar el entorno virtual
(`source .venv/bin/activate`).

**La construcción falla al ejecutar un notebook** — ejecútalo a mano para ver el
error completo: `cd unidad1 && jupyter execute <notebook>.ipynb`.

**El workflow termina bien pero el sitio da 404** — falta el paso 3 de la
sección 4: *Settings → Pages → Source → GitHub Actions*.

**En Colab falla `import metodos_unidad1`** — el repositorio debe ser público y
la rama llamarse `main`, porque la primera celda descarga el módulo desde
`raw.githubusercontent.com`. Si cambias el nombre del repositorio o de la rama,
actualiza `URL_BASE` en esa celda de los notebooks 02 y 03.

**Error de formato en `_config.yml` tras actualizar** — verifica que
`jupyter-book` siga siendo 1.x (`jupyter-book --version`). La versión 2.x usa un
formato de configuración distinto e incompatible con este repositorio.
