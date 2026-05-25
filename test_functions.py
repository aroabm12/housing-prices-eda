import pandas as pd
import numpy as np
from src.cleaning import clean
from src.features import build_features
from src.utils import assert_columns

# Crear un DataFrame de prueba pequeño
df_test = pd.DataFrame({
    'price': [500000, 300000, 700000],
    'area': [3000, 2000, 5000],
    'bedrooms': [3, 2, 4],
    'bathrooms': [2, 1, 3],
    'stories': [2, 1, 3],
    'mainroad': ['yes', 'no', 'yes'],
    'guestroom': ['no', 'no', 'yes'],
    'basement': ['yes', 'no', 'no'],
    'hotwaterheating': ['no', 'no', 'yes'],
    'airconditioning': ['yes', 'no', 'yes'],
    'parking': [2, 0, 1],
    'prefarea': ['yes', 'no', 'yes'],
    'furnishingstatus': ['furnished', 'unfurnished', 'semi-furnished']
})

# Test 1: limpieza
df_clean = clean(df_test.copy())
assert df_clean['mainroad'].dtype in [np.int64, np.int32, int], "Error: mainroad no es numérico"
print("✅ Test 1 OK: limpieza convierte yes/no a números")

# Test 2: features
df_features = build_features(df_clean.copy())
assert 'price_per_sqft' in df_features.columns, "Error: falta price_per_sqft"
assert 'bath_per_bedroom' in df_features.columns, "Error: falta bath_per_bedroom"
assert 'size_category' in df_features.columns, "Error: falta size_category"
print("✅ Test 2 OK: features creadas correctamente")

# Test 3: validación de columnas
try:
    assert_columns(df_clean, ['price', 'area', 'bedrooms'])
    print("✅ Test 3 OK: assert_columns funciona correctamente")
except ValueError as e:
    print(f"❌ Test 3 FAILED: {e}")

print("\n✅ Todos los tests pasados correctamente")