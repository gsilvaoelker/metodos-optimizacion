# Métodos de Optimización

Ejemplos en Python de **INGT1030**, Universidad Mayor.

### 📘 Sitio del curso: <https://gsilvaoelker.github.io/metodos-optimizacion/>

---

## Empieza aquí

**No necesitas instalar nada.** Cada ejemplo es un *notebook*: un documento que
mezcla la explicación, el código y los resultados, y que puedes ejecutar y
modificar desde el navegador.

Haz clic en el botón para abrirlo en Google Colab (necesitas tu cuenta Google,
sirve la institucional):

**Unidad 1 — Fundamentos**

| Semana | Tema | Abrir |
|---|---|---|
| 3 | Series de Taylor | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad1/01_series_taylor.ipynb) |
| 4 | Ecuaciones no lineales: bisección, Newton-Raphson y secante | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad1/02_ecuaciones_no_lineales_tir.ipynb) |
| 7 | Condiciones de optimalidad (FONC/SONC/SOSC) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad1/03_condiciones_optimalidad.ipynb) |

**Unidad 2 — Métodos de gradiente y restricciones**

| Semana | Tema | Abrir |
|---|---|---|
| 8 | Convexidad | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/01_convexidad.ipynb) |
| 8–9 | Descenso de gradiente con Armijo | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/02_descenso_gradiente_armijo.ipynb) |
| 9 | Gradiente conjugado (Fletcher-Reeves) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/03_gradiente_conjugado.ipynb) |
| 9 | Aplicación: localización de instalaciones | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/04_aplicacion_localizacion_instalaciones.ipynb) |
| 11 | Multiplicadores de Lagrange | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/05_multiplicadores_lagrange.ipynb) |
| 11 | Condiciones KKT | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/06_condiciones_kkt.ipynb) |
| 11 | Método de penalidad cuadrática | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/07_metodo_penalidad.ipynb) |
| 11 | Método de punto interior | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/08_metodo_punto_interior.ipynb) |
| — | Aplicación: entrenar un modelo de lenguaje 🔹 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/09_aplicacion_modelo_lenguaje.ipynb) |

**Unidad 3 — Métodos de segundo orden**

| Semana | Tema | Abrir |
|---|---|---|
| 13 | Newton multivariado | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad3/01_newton_multivariado.ipynb) |
| 13 | Cuasi-Newton BFGS | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad3/02_bfgs.ipynb) |
| 13 | Aplicación: minimización de costos | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad3/03_aplicacion_minimizacion_costos.ipynb) |
| — | Aplicación: volatilidad implícita 🔹 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad3/04_aplicacion_volatilidad_implicita.ipynb) |

**Unidad 4 — Optimización lineal**

| Semana | Tema | Abrir |
|---|---|---|
| 14 | Programación lineal y método Simplex | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad4/01_metodo_simplex.ipynb) |

Al abrirlo, Colab crea **una copia solo tuya**. Puedes romper lo que quieras:
no afectas a nadie y siempre puedes volver a empezar.

🔹 **Material complementario**: no entra en las evaluaciones.

## Cómo trabajar un notebook

Estos ejemplos no son para mirar. Son para que los rompas y veas qué pasa.

1. **Ejecuta todo primero.** `Entorno de ejecución → Ejecutar todas`, o
   `Ctrl+F9`. Deberías obtener resultados numéricamente consistentes con el
   sitio; las últimas cifras pueden variar entre versiones de las bibliotecas.

2. **Ubica la celda de parámetros.** Está en la sección 2 y se ve así:

   ```python
   # ---- PARÁMETROS DEL ESTUDIANTE -----------------------------------------
   ORDEN_MAXIMO = 4
   # ------------------------------------------------------------------------
   ```

   Es la única que necesitas editar.

3. **Cambia un solo valor** y vuelve a ejecutar todo. Si cambias varios a la
   vez, no vas a saber cuál causó qué: ese es el error más común.

4. **Predice antes de ejecutar.** Escribe qué esperas que pase. Cuando el
   resultado te contradice es cuando de verdad aprendes algo.

5. **Responde las preguntas de la sección 6.** Están al final de cada notebook
   y cada una tiene una respuesta observable en pantalla.

## Cómo está armado cada notebook

Todos siguen el mismo orden, así sabes dónde buscar:

| Sección | Qué encuentras |
|---|---|
| Objetivo | Qué se resuelve y por qué importa |
| 1. Explicación matemática | Las fórmulas, lo mínimo necesario |
| 2. Parámetros modificables | **La celda que editas** |
| 3. Implementación | El código del método numérico |
| 4. Resultados numéricos | Tablas de valores y convergencia |
| 5. Gráficos | Lo que acabas de calcular, dibujado |
| 6. Preguntas | Qué cambiar y qué observar |

Los algoritmos están en un módulo por unidad, en vez de copiados en cada
notebook. La sección 3 te muestra el código completo igual.

| Módulo | Qué contiene |
|---|---|
| `unidad1/metodos_unidad1.py` | Bisección, Newton-Raphson, secante, clasificación de matrices |
| `unidad2/metodos_unidad2.py` | Armijo, descenso de gradiente, gradiente conjugado, Newton para penalidad y barrera |
| `unidad3/metodos_unidad3.py` | Newton multivariado, BFGS, Newton puro |
| `unidad4/metodos_unidad4.py` | Simplex tabular |

**Para los talleres puedes importar el módulo que necesites y usar los métodos
sin copiar y pegar.** En Colab se descargan solos.

## Si algo sale mal

| Problema | Solución |
|---|---|
| Los números no calzan con el sitio | `Entorno de ejecución → Reiniciar y ejecutar todo` |
| Rompiste el notebook sin remedio | `Entorno de ejecución → Restablecer el entorno` y recarga la página |
| `NameError: name '...' is not defined` | Ejecutaste una celda sin las anteriores. Ejecuta todo desde arriba |
| Colab se desconectó | Normal si lo dejaste inactivo. Vuelve a ejecutar todo |

Tus cambios **no se guardan solos**. Si quieres conservarlos:
`Archivo → Guardar una copia en Drive`.

## Licencias

- El código, incluidas las celdas de código de los notebooks, usa la
  [licencia MIT](LICENSE-CODE).
- Los textos, ejercicios, figuras y demás contenido educativo original usan
  [Creative Commons Atribución 4.0 Internacional](LICENSE-CONTENT).
- La delimitación completa para archivos mixtos y las exclusiones de material
  de terceros están en [LICENSE](LICENSE).

---

<details>
<summary><b>Para el equipo docente: construir y publicar el sitio</b></summary>

### Trabajar localmente

Requiere Python 3.11 o superior.

```bash
git clone https://github.com/gsilvaoelker/metodos-optimizacion.git
cd metodos-optimizacion
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-lock.txt
```

### Construir el libro

```bash
jupyter-book build . --warningiserror   # ejecuta los 17 notebooks
python scripts/postprocess_html.py _build/html
python scripts/validate_site.py _build/html
python -m pytest -q
jupyter-book clean . --all              # partir de cero
```

Los notebooks se **re-ejecutan en cada construcción** (`execute_notebooks:
force`), así que el sitio nunca muestra resultados obsoletos y la construcción
falla si un notebook se rompe. Para depurar uno solo:
`cd unidad1 && jupyter execute <notebook>.ipynb`.

### Publicar

Automático: `.github/workflows/publicar-sitio.yml` construye y despliega en cada
`push` a `main`. Basta con `git push`.

La configuración inicial (repositorio público + *Settings → Pages → Source →
GitHub Actions*) **ya está hecha**. Solo hace falta repetirla si se reconstruye
el repositorio desde cero o se replica en otro curso.

### Agregar una unidad

1. Crea `unidadN/` con los notebooks y, si aplica, `metodos_unidadN.py`.
2. Agrega el bloque en `_toc.yml` (rutas **sin** la extensión `.ipynb`):

   ```yaml
     - caption: Unidad N — Título
       chapters:
         - file: unidadN/01_nombre
   ```

3. Agrega la fila en la tabla de `intro.md` y en la de este README.
4. `git push`.

### Estructura

```
.github/workflows/publicar-sitio.yml   Construcción y despliegue automáticos
_config.yml                            Configuración de Jupyter Book
_toc.yml                               Tabla de contenidos
requirements.txt                       Dependencias directas para construir
requirements-lock.txt                  Entorno Python 3.11 reproducible
scripts/                               Posproceso y validación del HTML
tests/                                 Pruebas adversariales de métodos y notebooks
intro.md                               Página de inicio
como_usar.md                           Instrucciones para estudiantes
unidad1/  metodos_unidad1.py  + 3 notebooks
unidad2/  metodos_unidad2.py  + 9 notebooks
unidad3/  metodos_unidad3.py  + 4 notebooks
unidad4/  metodos_unidad4.py  + 1 notebook
```

Los módulos de la Unidad 3 importan de `metodos_unidad2` (Armijo y Rosenbrock),
para no repetir código. La celda de preparación de cada notebook resuelve eso
automáticamente, tanto al construir el sitio como en Colab.

### Problemas frecuentes

- **`jupyter-book: command not found`** — falta activar el entorno virtual.
- **El workflow pasa pero el sitio da 404** — *Settings → Pages → Source* debe
  ser **GitHub Actions**.
- **En Colab falla `import metodos_unidad1`** — el repositorio debe ser público
  y la rama llamarse `main`; la primera celda descarga el módulo desde
  `raw.githubusercontent.com`. Si cambias uno u otro, actualiza `URL_BASE` en
  los notebooks 02 y 03.
- **Error de formato en `_config.yml`** — verifica que `jupyter-book` siga
  siendo 1.x. La versión 2.x usa un formato incompatible.

</details>
