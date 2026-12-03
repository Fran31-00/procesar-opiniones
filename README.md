# Procesamiento de opiniones estudiantiles

Proyecto en Python para analizar opiniones sobre diferentes áreas de una institución educativa. El programa carga un archivo CSV, muestra estadísticas básicas, limpia y lematiza los comentarios, identifica los términos más relevantes mediante TF-IDF y compara el análisis automático de sentimiento con la clasificación de referencia.

## Funcionalidades

- Carga y valida el archivo `dataset_opiniones.csv`.
- Cuenta comentarios por área y por polaridad.
- Calcula el número total y promedio de palabras.
- Convierte los comentarios a minúsculas.
- Elimina signos de puntuación, números y enlaces web.
- Filtra palabras vacías usando `stopwords-es.txt`.
- Aplica lematización con el modelo español de spaCy.
- Muestra una tabla con los comentarios originales y procesados.
- Permite generar gráficos TF-IDF para cada área y para los comentarios negativos.
- Clasifica automáticamente cada comentario como positivo, negativo o neutro con pysentimiento.
- Compara la predicción automática con la polaridad del CSV.

## Estructura de archivos

```text
ProcesarTexto/
├── opiniones.py
├── dataset_opiniones.csv
├── stopwords-es.txt
├── requirements.txt
├── README.md
└── .venv/
```

Los gráficos generados se guardan en la raíz del proyecto:

- `Docencia.png`
- `Plataforma Virtual.png`
- `Infraestructura.png`
- `Atencion Administrativa.png`
- `Biblioteca.png`
- `Negativos.png`

Los graficos de seccion son generacos de forma acumulativa y cada area se va sumando en el orden en que aparecen en los datos.

## Requisitos

- Python 3.10 o superior recomendado.
- pip.
- Acceso a Internet durante la descarga inicial de las dependencias y del modelo de sentimiento.

## Instalación

Desde una terminal de PowerShell, ubicarse en la carpeta del proyecto:

```powershell
cd C:\Users\Ken\Documents\Projects\ProcesarTexto
```

Crear y activar un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m spacy download es_core_news_sm
```

## Preparación del dataset

El programa espera el archivo `dataset_opiniones.csv` en el mismo directorio que `opiniones.py`.

El CSV debe contener estas columnas:

| Columna | Descripción |
|---|---|
| `id` | Identificador del comentario |
| `area` | Área asociada a la opinión |
| `comentario` | Texto escrito por el usuario |
| `polaridad_referencia` | Clasificación esperada: `Positiva`, `Neutra` o `Negativa` |

Ejemplo:

```csv
id,area,comentario,polaridad_referencia
1,Docencia,"El profesor explica con mucha claridad.",Positiva
2,Infraestructura,"Los aires acondicionados no funcionan.",Negativa
```

Las áreas reconocidas por el programa son:

- `Docencia`
- `Plataforma Virtual`
- `Infraestructura`
- `Atención Administrativa`
- `Biblioteca`

## Ejecución

Con el entorno virtual activo, ejecutar:

```powershell
python opiniones.py
```

El programa realizará las siguientes acciones:

1. Leerá el CSV y mostrará estadísticas por consola.
2. Procesará y lematizará los comentarios.
3. Mostrará una tabla que compara el texto original con el texto limpio.
4. Preguntará si desea generar las gráficas TF-IDF.
5. Clasificará los comentarios y mostrará el resultado junto a su polaridad de referencia.

Para generar las gráficas, responder `S` a la pregunta:

```text
Generar/actualizar graficas? (S/N):
```

Las gráficas se generan como imágenes PNG en el directorio actual.

## Componentes principales

- **Procesamiento de texto:** spaCy, expresiones de limpieza manual y stopwords en español.
- **Análisis TF-IDF:** scikit-learn con unigramas y pares de palabras (`ngram_range=(1, 2)`).
- **Visualización:** Matplotlib.
- **Interfaz de consola:** Rich.
- **Análisis de sentimiento:** pysentimiento con el modelo español.
