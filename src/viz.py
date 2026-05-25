import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns


def plot_graph(df: pd.DataFrame) -> None:
    sns.set_theme(style="whitegrid")

    # Gráfico 1: Distribución de precios
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df['price'], bins=30, kde=True, ax=ax, color='steelblue')
    ax.set_title('Distribución de precios de viviendas')
    ax.set_xlabel('Precio')
    ax.set_ylabel('Frecuencia')
    plt.tight_layout()
    plt.savefig('data/processed/plot_precios.png')
    plt.close()

    # Gráfico 2: Precio por estado de amueblado
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, x='furnishingstatus', y='price', 
                hue='furnishingstatus', legend=False, ax=ax, palette='Set2')
    ax.set_title('Precio según estado de amueblado')
    ax.set_xlabel('Estado de amueblado')
    ax.set_ylabel('Precio')
    plt.tight_layout()
    plt.savefig('data/processed/plot_amueblado.png')
    plt.close()

    # Gráfico 3: Scatter área vs precio
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.scatterplot(data=df, x='area', y='price', 
                    hue='furnishingstatus', ax=ax, palette='Set2', alpha=0.6)
    ax.set_title('Precio vs Área de la vivienda')
    ax.set_xlabel('Área')
    ax.set_ylabel('Precio')
    plt.tight_layout()
    plt.savefig('data/processed/plot_area_precio.png')
    plt.close()

    # Gráfico 4: Precio por número de baños
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, x='bathrooms', y='price',
                hue='bathrooms', legend=False, ax=ax, palette='Blues')
    ax.set_title('Precio según número de baños')
    ax.set_xlabel('Número de baños')
    ax.set_ylabel('Precio')
    plt.tight_layout()
    plt.savefig('data/processed/plot_banos.png')
    plt.close()

    # Gráfico 5: Precio por size_category
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, x='size_category', y='price',
                hue='size_category', legend=False, ax=ax, palette='Set3')
    ax.set_title('Precio según categoría de tamaño')
    ax.set_xlabel('Categoría de tamaño')
    ax.set_ylabel('Precio')
    plt.tight_layout()
    plt.savefig('data/processed/plot_size_category.png')
    plt.close()

    # Gráfico 6: Heatmap de correlaciones
    fig, ax = plt.subplots(figsize=(10, 7))
    numeric_cols = ['price', 'area', 'bedrooms', 'bathrooms', 
                    'stories', 'parking', 'price_per_sqft']
    sns.heatmap(df[numeric_cols].corr(), annot=True, fmt='.2f', 
                cmap='coolwarm', ax=ax, linewidths=0.5, vmin=-1, vmax=1)
    ax.set_title('Matriz de correlaciones entre variables numéricas')
    plt.tight_layout()
    plt.savefig('data/processed/plot_correlaciones.png')
    plt.close()

    print("6 gráficos guardados en data/processed/")