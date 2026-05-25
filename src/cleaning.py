import pandas as pd
import numpy as np


def clean(df: pd.DataFrame) -> pd.DataFrame:
    # 1. Eliminar duplicados
    n_before = len(df)
    df = df.drop_duplicates()
    print(f"Duplicados eliminados: {n_before - len(df)}")

    # 2. Verificar nulos
    nulls = df.isnull().sum().sum()
    print(f"Valores nulos encontrados: {nulls}")

    # 3. Convertir columnas sí/no a 1/0
    yes_no_cols = ['mainroad', 'guestroom', 'basement', 'hotwaterheating',
                   'airconditioning', 'prefarea']
    for col in yes_no_cols:
        df[col] = df[col].map({'yes': 1, 'no': 0})

    # 4. Normalizar texto de furnishingstatus
    df['furnishingstatus'] = df['furnishingstatus'].str.strip().str.lower()

    # 5. Validar tipos finales
    assert df['price'].dtype in [np.int64, np.float64], "price debe ser numérico"
    assert df['area'].dtype in [np.int64, np.float64], "area debe ser numérico"
    print("Validación de tipos OK")

    # 6. Detectar outliers en price y area con IQR
    for col in ['price', 'area']:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        outliers = df[(df[col] < Q1 - 1.5 * IQR) | (df[col] > Q3 + 1.5 * IQR)]
        print(f"Outliers detectados en {col}: {len(outliers)}")

    # 7. Evitar divisiones por cero en bath_per_bedroom
    df['bedrooms'] = df['bedrooms'].replace(0, 1)

    return df