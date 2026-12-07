# 🤖 T3 ML — Proyectos de Machine Learning

Repositorio con una colección de proyectos de **Machine Learning, Visión Artificial y Chatbots** desarrollados en Python. Incluye desde la carga y limpieza de datos hasta modelos desplegados con interfaz web.

| | |
|---|---|
| 👨‍💻 **Autor** | John Diaz Correa |
| 👨‍🏫 **Profesor** | Carlos Castro |

## 🔗 Enlaces del proyecto

| Recurso | Enlace |
|---|---|
| 📦 Repositorio en GitHub | https://github.com/johndaviddiax-ai/t3_ml |
| 🌳 Random Forest: diagnóstico clínico | https://t3-ml3494620.streamlit.app/ |
| 👁️ Visión artificial (Vercel) | https://computer-vision-john-api.vercel.app?_vercel_share=l58G53EiRwOCpYoS0Nx9FC6EapvsTmhK |
| 👁️ Detección de rostros (cámara) | https://computer-vision-john-api.vercel.app/vision/ |
| 🏡 Regresión lineal: frontend | https://t3ml-production.up.railway.app/ |
| 🏡 Regresión lineal: API (FastAPI `/docs`) | https://backend-production-deac2ace.up.railway.app/ |
| 💬 Chatbot de Telegram | https://t.me/@Trecientosbot |

## 📑 Contenido

- [Estructura del repositorio](#-estructura-del-repositorio)
- [Requisitos generales](#-requisitos-generales)
- [1. Carga de datos](#1--carga-de-datos-data_load)
- [2. Random Forest: diagnóstico clínico](#2--random-forest-diagnóstico-clínico)
- [3. Regresión lineal: precio de terrenos](#3--regresión-lineal-precio-de-terrenos)
- [4. Visión artificial: detección de rostros](#4--visión-artificial-detección-de-rostros)
- [5. Chatbot de Telegram](#5--chatbot-de-telegram)
- [Despliegue en Vercel](#-despliegue-en-vercel)
- [Problemas conocidos y soluciones](#-problemas-conocidos-y-soluciones)

---

## 📂 Estructura del repositorio

```text
t3_ml/
├── data_load/                         # Cuadernos de carga de datos
│   ├── 1.load_excel.ipynb
│   ├── 2.load_csv.ipynb
│   ├── 3.load_api.ipynb
│   ├── 4.load_wescraping.ipynb
│   └── data/
│       ├── dataset_ventas.xlsx
│       └── ventas.csv
│
├── ml_models/
│   ├── random_forest/                 # Clasificador de enfermedades
│   │   ├── 1.Crear_dataset.py
│   │   ├── 2.Entrenar_modelo.py
│   │   ├── 3.Predecir_enfermedad.py   # App Streamlit
│   │   ├── data/dataset_medico_ampliado.csv
│   │   ├── models/modelo_random_forest_ampliado.pkl
│   │   └── requirements.txt
│   │
│   ├── linear_regression/             # Estimador de precio de terrenos
│   │   ├── backend/                   # API con FastAPI
│   │   └── frontend/                  # Interfaz con Django
│   │
│   ├── computer_vision/               # Detección de rostros
│   │   ├── main.ipynb                 # Cuaderno explicativo
│   │   ├── haarcascade_frontalface_default.xml
│   │   ├── personas.webp
│   │   └── frontend/                  # App Django + OpenCV (Vercel)
│   │
│   └── chatbot/                       # Bot de Telegram
│       ├── bot.py
│       └── requirements.txt
│
├── .gitignore
└── README.md
```

---

## 🧰 Requisitos generales

- **Python 3.12 o superior** (necesario para las versiones recientes de Django).
- `pip` y, recomendado, un entorno virtual.
- Git.

Crear y activar un entorno virtual:

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

> Cada proyecto tiene su propio `requirements.txt`. Instala las dependencias dentro de la carpeta del proyecto que vayas a usar.

---

## 1. 📥 Carga de datos (`data_load/`)

Cuadernos de Jupyter que muestran cómo cargar y preparar datos con **pandas** desde distintas fuentes.

| Cuaderno | Fuente | Qué muestra |
|---|---|---|
| `1.load_excel.ipynb` | Archivo Excel | Lectura con `read_excel`, nulos y duplicados |
| `2.load_csv.ipynb` | Archivo CSV | Conversión de Excel a CSV y lectura con `read_csv` |
| `3.load_api.ipynb` | API REST | Consumo de la API de Rick and Morty y conversión a `DataFrame` |
| `4.load_wescraping.ipynb` | Web scraping | Carga y exploración de datos |

**Dataset de ejemplo** (`ventas`): columnas `fecha, ciudad, categoria, producto, cantidad, precio_unitario, total_venta`.

```bash
pip install pandas openpyxl requests jupyter
jupyter notebook
```

---

## 2. 🩺 Random Forest: diagnóstico clínico

Clasificador **Random Forest** que predice una enfermedad a partir de **34 variables clínicas** (datos demográficos, signos vitales, factores de riesgo y síntomas).

**Enfermedades que clasifica:** infarto, neumonía, gripe, ansiedad y gastroenteritis.

### Flujo de trabajo

| Paso | Script | Descripción |
|---|---|---|
| 1 | `1.Crear_dataset.py` | Genera un dataset sintético de pacientes |
| 2 | `2.Entrenar_modelo.py` | Entrena el modelo (70 % train / 30 % test), muestra métricas y guarda el `.pkl` |
| 3 | `3.Predecir_enfermedad.py` | App web en **Streamlit** para ingresar síntomas y obtener el diagnóstico |

### Ejecución

> ⚠️ Los scripts usan rutas relativas desde la **raíz del repositorio**, así que ejecútalos desde allí.

```bash
pip install -r ml_models/random_forest/requirements.txt

python ml_models/random_forest/1.Crear_dataset.py
python ml_models/random_forest/2.Entrenar_modelo.py
streamlit run ml_models/random_forest/3.Predecir_enfermedad.py
```

**Aplicación desplegada:** https://t3-ml3494620.streamlit.app/

**Tecnologías:** scikit-learn, pandas, numpy, joblib, plotly, Streamlit.

---

## 3. 🏡 Regresión lineal: precio de terrenos

Sistema de dos partes que estima el precio (en pesos colombianos) de una vivienda o terreno según su superficie en m².

### Arquitectura

```text
Usuario ──► Frontend (Django) ──► Backend (FastAPI) ──► Modelo (LinearRegression)
```

### Backend (`linear_regression/backend`)

API con **FastAPI** que carga el modelo `linear_model.joblib`.

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/predict` | Devuelve el tipo de modelo cargado |
| `POST` | `/predict` | Recibe `{"terreno_m2": 100}` y devuelve el precio estimado |

```bash
cd ml_models/linear_regression/backend
pip install -r requirements.txt
python train.py                      # Entrena y guarda el modelo
uvicorn main:app --reload --port 8000
```

Ejemplo de petición:

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"terreno_m2": 100}'
```

Documentación interactiva automática en `http://127.0.0.1:8000/docs`.

### Frontend (`linear_regression/frontend`)

Aplicación **Django** con un formulario que consulta a la API.

```bash
cd ml_models/linear_regression/frontend
pip install -r requirements.txt
python manage.py runserver 8001
```

**Variables de entorno:**

| Variable | Por defecto | Descripción |
|---|---|---|
| `BACKEND_URL` | `http://127.0.0.1:8000/predict` | URL de la API FastAPI |
| `DEBUG` | `True` | Modo depuración |
| `RAILWAY_PUBLIC_DOMAIN` | — | Dominio público si se despliega en Railway |

> 📝 El modelo se entrena con pocos datos de ejemplo, por lo que para áreas fuera del rango (70–150 m²) puede devolver valores poco realistas.

---

## 4. 👁️ Visión artificial: detección de rostros

Detección de rostros en tiempo real usando la **cámara del navegador**, **Django** y **OpenCV** con el clasificador **Haar Cascade**.

> 🧠 **Detección ≠ reconocimiento:** el sistema solo responde "aquí hay una cara", no "de quién es".

### Cómo funciona

1. El navegador accede a la cámara con `getUserMedia`.
2. El JavaScript (`camera.js`) captura fotogramas y los envía por `POST` a `/detect/`.
3. Django decodifica la imagen, la convierte a escala de grises y ejecuta `detectMultiScale`.
4. El servidor devuelve las coordenadas de los rostros y el navegador dibuja los recuadros.

### Rutas

| Ruta | Descripción |
|---|---|
| `/` | Página de inicio |
| `/vision/` | Detección de rostros con cámara |
| `/detect/` | Endpoint `POST` que recibe el fotograma (`frame`) y devuelve JSON |

Respuesta de `/detect/`:

```json
{
  "total": 1,
  "rostros": [{ "x": 120, "y": 80, "width": 150, "height": 150 }]
}
```

### Ejecución local

```bash
cd ml_models/computer_vision/frontend
pip install -r requirements.txt
python manage.py runserver
```

Abre `http://127.0.0.1:8000` y permite el acceso a la cámara.

### Dependencias (`requirements.txt`)

```text
Django
numpy
opencv-python-headless==4.11.0.86
whitenoise
```

> ⚠️ **Importante:** usa OpenCV **4.x**. En OpenCV 5.x el `CascadeClassifier` ya no está incluido en el paquete base y la app falla con `module 'cv2' has no attribute 'CascadeClassifier'`. Además, usa la variante **headless** en servidores. No instales `opencv-python` y `opencv-contrib-python` junto a `headless`: se pisan entre sí.

### Cuaderno explicativo

`computer_vision/main.ipynb` explica paso a paso qué es la visión artificial y cómo detectar rostros en una imagen estática (`personas.webp`).

---

## 5. 💬 Chatbot de Telegram

Bot sencillo con **pyTelegramBotAPI** que responde a `/start`, `/help` y repite los mensajes de texto recibidos.

### Configuración

1. Crea un bot con [@BotFather](https://t.me/BotFather) en Telegram y copia el token.
2. Define la variable de entorno `TELEGRAM_BOT_TOKEN`.

```bash
# Windows (PowerShell)
$env:TELEGRAM_BOT_TOKEN="tu_token"

# macOS / Linux
export TELEGRAM_BOT_TOKEN="tu_token"
```

### Ejecución

```bash
cd ml_models/chatbot
pip install -r requirements.txt
python bot.py
```

> ⚠️ **No funciona en Vercel.** El bot usa `infinity_polling()`, que necesita un proceso corriendo de forma continua y Vercel es *serverless*. Despliégalo en **Railway, Render o Fly.io**, o conviértelo a **webhook**.

---

## 🚀 Despliegue en Vercel

La app de visión artificial está preparada para Vercel.

### Archivos clave

- `api/index.py`: punto de entrada WSGI que expone `app`.
- `vercel.json`: redirige todas las rutas a la función.
- `requirements.txt`: dependencias.

`vercel.json`:

```json
{
  "builds": [{ "src": "api/index.py", "use": "@vercel/python" }],
  "routes": [{ "src": "/(.*)", "dest": "api/index.py" }]
}
```

### Pasos

1. Sube el repositorio a GitHub.
2. En Vercel, importa el proyecto y define el **Root Directory** como `ml_models/computer_vision/frontend`.
3. Agrega las variables de entorno:

| Variable | Descripción |
|---|---|
| `DJANGO_SECRET_KEY` | Clave secreta de Django (usa una larga y aleatoria) |
| `DJANGO_DEBUG` | `False` en producción |

4. Despliega.

### Consideraciones

- Los archivos estáticos se sirven con **WhiteNoise** (`WHITENOISE_USE_FINDERS = True`), sin necesidad de `collectstatic`.
- El sistema de archivos de Vercel es de **solo lectura**: no uses SQLite para guardar datos ni el panel `/admin`.
- La cámara solo funciona en **HTTPS** (Vercel lo incluye) o en `localhost`.
- Si usas un dominio propio, añádelo a `ALLOWED_HOSTS` y `CSRF_TRUSTED_ORIGINS` en `settings.py`.

---

## 🛠️ Problemas conocidos y soluciones

| Problema | Causa | Solución |
|---|---|---|
| **Error 500 sin errores en los logs** | Con `DEBUG=False`, Django no imprime errores en consola | Se configuró `LOGGING` a stdout en `settings.py` |
| **500 al arrancar en Vercel** | OpenCV no headless (falta `libGL`) o versión inexistente | Usar `opencv-python-headless==4.11.0.86` |
| **404 "Not Found"** | Ruta mal reenviada por Vercel | `vercel.json` con `routes` y envoltorio en `api/index.py` |
| **CSS/JS no cargan** | Django no sirve estáticos con `DEBUG=False` | Se añadió WhiteNoise |
| **`cv2` no tiene `CascadeClassifier`** | Se instaló OpenCV 5.x | Fijar OpenCV 4.x |
| **Cámara no se activa** | Página sin HTTPS o permiso denegado | Usar HTTPS/`localhost` y permitir la cámara |
| **`FileNotFoundError` en Random Forest** | Rutas relativas | Ejecutar desde la raíz del repositorio |

---

## ⚠️ Aviso importante

El proyecto de **diagnóstico clínico** es un ejercicio **académico**. Usa datos **sintéticos** y **no debe emplearse para tomar decisiones médicas reales**. Ante cualquier síntoma, consulta a un profesional de la salud.

---

## 📚 Referencias y documentación

- [Python](https://www.python.org/)
- [pandas](https://pandas.pydata.org/docs/)
- [scikit-learn](https://scikit-learn.org/stable/)
- [Streamlit](https://docs.streamlit.io/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Django](https://docs.djangoproject.com/)
- [OpenCV](https://docs.opencv.org/4.x/)
- [Haar Cascade en OpenCV](https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html)
- [pyTelegramBotAPI](https://pytba.readthedocs.io/)
- [BotFather (Telegram)](https://t.me/BotFather)
- [WhiteNoise](https://whitenoise.readthedocs.io/)
- [Vercel: Python](https://vercel.com/docs/functions/runtimes/python)
- [Rick and Morty API](https://rickandmortyapi.com/)

---

## 👥 Créditos

- **Desarrollado por:** John Diaz Correa
- **Profesor:** Carlos Castro

---

## 🧪 Tecnologías utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?logo=vercel&logoColor=white)
