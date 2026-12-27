# Métodos de Optimización

Laboratorios computacionales del curso ICIE1118-001, Escuela de Ingeniería, Universidad Mayor. Primer semestre 2027. Profesor: Gerardo Silva Oelker.

Sitio del curso: <https://gsilvaoelker.github.io/metodos-optimizacion/>

Cada laboratorio es un notebook de Python que resuelve un problema de los apuntes y termina con ejercicios. La numeración es la misma de los apuntes y de las láminas. Los notebooks se pueden leer en el sitio o ejecutar en Google Colab, sin instalar programas. Las instrucciones están en la página [Uso del sitio](https://gsilvaoelker.github.io/metodos-optimizacion/como_usar.html).

## Laboratorios

**Unidad 1. Fundamentos matemáticos**

| Laboratorio | Módulo | Google Colab |
|---|---|---|
| 1.2.1 Series de Taylor en una variable | 1.2 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad1/01_series_taylor.ipynb) |
| 1.3.1 Cálculo numérico de la TIR | 1.3 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad1/02_ecuaciones_no_lineales_tir.ipynb) |
| 1.4.1 Condiciones FONC, SONC y SOSC | 1.4 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad1/03_condiciones_optimalidad.ipynb) |

**Unidad 2. Métodos de primer orden y optimización con restricciones**

| Laboratorio | Módulo | Google Colab |
|---|---|---|
| 2.1.1 Convexidad de conjuntos y funciones | 2.1 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/01_convexidad.ipynb) |
| 2.2.1 Descenso de gradiente con Armijo | 2.2 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/02_descenso_gradiente_armijo.ipynb) |
| 2.2.2 Gradiente conjugado de Fletcher–Reeves | 2.2 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/03_gradiente_conjugado.ipynb) |
| 2.2.3 Localización de instalaciones | 2.2 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/04_aplicacion_localizacion_instalaciones.ipynb) |
| 2.3.1 Multiplicadores de Lagrange | 2.3 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/05_multiplicadores_lagrange.ipynb) |
| 2.4.1 Condiciones KKT | 2.4 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/06_condiciones_kkt.ipynb) |
| 2.5.1 Penalidad cuadrática | 2.5 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/07_metodo_penalidad.ipynb) |
| 2.5.2 Punto interior | 2.5 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/08_metodo_punto_interior.ipynb) |
| Complementario. Entrenamiento de un modelo de lenguaje | 2.2 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad2/09_aplicacion_modelo_lenguaje.ipynb) |

**Unidad 3. Métodos de segundo orden**

| Laboratorio | Módulo | Google Colab |
|---|---|---|
| 3.1.1 Newton multivariado | 3.1 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad3/01_newton_multivariado.ipynb) |
| 3.1.2 BFGS | 3.1 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad3/02_bfgs.ipynb) |
| 3.2.1 Costo de una línea de transmisión | 3.2 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad3/03_aplicacion_minimizacion_costos.ipynb) |
| 3.2.2 Volatilidad implícita de una opción (complementario) | 3.2 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad3/04_aplicacion_volatilidad_implicita.ipynb) |

**Unidad 4. Optimización lineal**

| Laboratorio | Módulo | Google Colab |
|---|---|---|
| 4.1.1 Método Simplex | 4.1 | [Abrir](https://colab.research.google.com/github/gsilvaoelker/metodos-optimizacion/blob/main/unidad4/01_metodo_simplex.ipynb) |

Los laboratorios complementarios no entran en las evaluaciones.

## Código de los métodos

| Archivo | Métodos |
|---|---|
| `unidad1/metodos_unidad1.py` | Bisección, Newton–Raphson, secante y clasificación de matrices |
| `unidad2/metodos_unidad2.py` | Búsqueda de Armijo, descenso de gradiente, gradiente conjugado y subproblemas de penalidad y barrera |
| `unidad3/metodos_unidad3.py` | Newton amortiguado, BFGS y Newton con paso completo |
| `unidad4/metodos_unidad4.py` | Simplex en forma de tablas |

## Licencias

- El código, incluidas las celdas de código de los notebooks, usa la
  [licencia MIT](LICENSE-CODE).
- Los textos, ejercicios, figuras y demás contenido educativo original usan
  [Creative Commons Atribución 4.0 Internacional](LICENSE-CONTENT).
- La delimitación completa para archivos mixtos y las exclusiones de material
  de terceros están en [LICENSE](LICENSE).

## Construcción y publicación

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
jupyter-book clean . --all              # borra la construcción anterior
```

Los notebooks se ejecutan en cada construcción (`execute_notebooks: force`), y
la construcción falla si alguno entrega un error. Para revisar uno solo:
`cd unidad1 && jupyter execute <notebook>.ipynb`.

### Publicar

El archivo `.github/workflows/publicar-sitio.yml` construye y publica el sitio con cada
`push` a `main`. En *Settings → Pages → Source* debe estar seleccionado *GitHub Actions*.

### Modificar un módulo de Python

La primera celda de cada notebook verifica la suma sha256 de los archivos
`metodos_unidadN.py` que descarga en Colab. Si se modifica uno de ellos, se debe
actualizar esa suma en los notebooks que lo usan (`shasum -a 256 <archivo>`). La
prueba `tests/test_notebooks.py` detecta las sumas desactualizadas.

### Agregar una unidad

1. Cree `unidadN/` con los notebooks y, si aplica, `metodos_unidadN.py`.
2. Agregue el bloque en `_toc.yml` (rutas **sin** la extensión `.ipynb`):

   ```yaml
     - caption: Unidad N. Título
       chapters:
         - file: unidadN/01_nombre
           title: N.M.K Nombre breve
   ```

3. Agregue la fila en la tabla de `intro.md` y en la de este README.
4. Publique con `git push`.

### Estructura

```
.github/workflows/publicar-sitio.yml   Construcción y despliegue automáticos
_config.yml                            Configuración de Jupyter Book
_toc.yml                               Tabla de contenidos
_static/curso.css                      Diseño del sitio
requirements.txt                       Dependencias directas para construir
requirements-lock.txt                  Entorno Python 3.11 reproducible
scripts/                               Posproceso y validación del HTML
tests/                                 Pruebas de los métodos y de los notebooks
intro.md                               Página de inicio
como_usar.md                           Instrucciones para estudiantes
autoevaluacion.md                      Controles por unidad
unidad1/  metodos_unidad1.py  + 3 notebooks
unidad2/  metodos_unidad2.py  + 9 notebooks
unidad3/  metodos_unidad3.py  + 4 notebooks
unidad4/  metodos_unidad4.py  + 1 notebook
```

El módulo de la Unidad 3 importa funciones de `metodos_unidad2`. La celda de preparación de cada
notebook lo resuelve tanto al construir el sitio como en Colab.

### Problemas frecuentes

- `jupyter-book: command not found`: falta activar el entorno virtual.
- El sitio entrega un error 404: revise *Settings → Pages → Source*.
- En Colab falla la descarga de un módulo: el repositorio debe ser público y la
  rama llamarse `main`. Si cambia uno u otro, actualice la dirección en la celda de preparación.
- Error de formato en `_config.yml`: el sitio usa Jupyter Book 1.x. La versión 2 no es compatible.
