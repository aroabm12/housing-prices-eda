print("Iniciando pipeline...")

from src.config import RAW_PATH, OUT_PATH
from src.io import load_csv
from src.cleaning import clean
from src.features import build_features
from src.utils import assert_columns
from src.viz import plot_graph


def main():
    # 1. Cargar datos
    print("Cargando CSV...")
    df = load_csv(RAW_PATH)
    print(f"CSV cargado: {df.shape[0]} filas, {df.shape[1]} columnas")

    # 2. Limpiar
    print("Limpiando datos...")
    df = clean(df)
    assert_columns(df, ['price', 'area', 'bedrooms', 'bathrooms', 
                        'furnishingstatus', 'airconditioning', 'prefarea'])
    print("Validación de columnas OK")

    # 3. Crear features
    print("Creando features...")
    df = build_features(df)
    assert_columns(df, ['price_per_sqft', 'bath_per_bedroom', 'size_category'])
    print("Features OK")

    # 4. Visualizar
    print("Generando gráficos...")
    plot_graph(df)

    # 5. Exportar
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_PATH, index=False)
    print(f"Saved: {OUT_PATH}")


if __name__ == "__main__":
    main()