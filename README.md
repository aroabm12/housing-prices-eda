# Análisis de Precios de Viviendas 🏠

Análisis exploratorio completo sobre un dataset de 545 viviendas para identificar 
qué factores influyen más en el precio. El proyecto incluye limpieza de datos, 
creación de features, visualizaciones, detección de outliers y comparación de modelos predictivos.

## 1) Objetivo

Responder a través de datos qué características de una vivienda tienen mayor impacto 
en su precio, combinando técnicas de EDA con modelos de regresión.


## 2) Dataset

- **Fuente:** [Housing Prices Dataset — Kaggle](https://www.kaggle.com/datasets/yasserh/housing-prices-dataset)
- **Tamaño:** 545 filas, 13 columnas
- **Variables clave:** `price`, `area`, `bedrooms`, `bathrooms`, `furnishingstatus`, `airconditioning`, `prefarea`


## 3) Preguntas

- **Q1:** ¿Qué variables influyen más en el precio de una vivienda?  
  → `area` (0.54), `bathrooms` (0.52) y `stories` (0.42) son las más correlacionadas con el precio.
- **Q2:** ¿Tienen las viviendas amuebladas precios significativamente más altos?  
  → Sí, aunque el impacto del aire acondicionado y la zona preferencial es mayor.
- **Q3:** ¿Es posible predecir el precio con un modelo simple?  
  → Sí, la regresión lineal con 7 variables explica el 61.6% de la varianza (R²=0.616).


## 4) Data issues & fixes

- Columnas binarias (`mainroad`, `guestroom`, `basement`, `hotwaterheating`, `airconditioning`, `prefarea`) → convertidas de `yes/no` a `1/0`
- Columna `furnishingstatus` → normalizada a minúsculas
- `bedrooms` con valor 0 → reemplazado por 1 para evitar divisiones por cero
- Sin valores nulos ni duplicados en este dataset
- 15 outliers en `price` y 12 en `area` detectados con método IQR → se mantienen (valores reales del mercado premium)


## 5) Features creadas

- `price_per_sqft`: precio dividido entre área, para comparar viviendas de distinto tamaño
- `bath_per_bedroom`: ratio baños por habitación, indicador de calidad
- `size_category`: categoría de tamaño (pequeña / mediana / grande / muy grande)


## 6) Pipeline
- raw → clean → features → viz → export a `data/processed/`


## 7) Hallazgos

- Los precios están sesgados a la derecha con 15 outliers que representan el segmento premium
- `area` es la variable más correlacionada con el precio (0.54), seguida de `bathrooms` (0.52) y `stories` (0.42)
- El aire acondicionado (+840K) y la zona preferencial (+765K) son los extras con mayor impacto en el precio
- La regresión lineal explica el 61.6% de la varianza del precio (R²=0.616) con solo 7 variables
- Random Forest (R²=0.578) no supera a la regresión lineal en este dataset pequeño (545 filas)
- Eliminar outliers mejora el R² de 0.616 a 0.630, una diferencia marginal que confirma que son valores reales


## 8) Cómo ejecutar

```bash
# 1. Activar entorno virtual
source .venv/bin/activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar pipeline completo
python main.py

# 4. O abrir el notebook
jupyter notebook notebooks/eda.ipynb
```


### 9) Estructura del proyecto
```
project_demo/
├── main.py
├── data/
│   ├── raw/
│   │   └── Housing.csv
│   └── processed/
├── notebooks/
│   └── eda.ipynb
├── src/
│   ├── cleaning.py
│   ├── features.py
│   ├── viz.py
│   ├── utils.py
│   └── io.py
├── test_functions.py
├── README.md
└── requirements.txt
```


## 10) Tests

```bash
python test_functions.py
```

Valida que las funciones de `src/` funcionan correctamente:
- `clean()` convierte columnas binarias a numérico
- `build_features()` crea las 3 features nuevas
- `assert_columns()` valida que las columnas necesarias existen