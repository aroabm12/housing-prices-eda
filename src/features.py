import pandas as pd

def build_features(df: pd.DataFrame) -> pd.DataFrame:
    # Feature 1: precio por metro cuadrado
    df['price_per_sqft'] = df['price'] / df['area']

    # Feature 2: ratio baños por habitación
    df['bath_per_bedroom'] = df['bathrooms'] / df['bedrooms']

    # Feature 3: categoría de tamaño de la casa
    df['size_category'] = pd.cut(
        df['area'],
        bins=[0, 3000, 6000, 10000, float('inf')],
        labels=['pequeña', 'mediana', 'grande', 'muy grande']
    )

    return df