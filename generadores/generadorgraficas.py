import matplotlib.pyplot as plt


def generarGrafica(tabla, columnaX, columnaY, titulo, colores=None):
    """Genera una gráfica de barras a partir de un DataFrame.

    Parámetros:
    - tabla: pandas.DataFrame
    - columnaX: nombre de la columna para el eje X (agrupación)
    - columnaY: nombre de la columna para sumar (valores)
    - titulo: título de la gráfica
    - colores: lista opcional de colores para las barras
    """

   
    colores = [
        "#DA27F5",
        "#88079C",
        "#F3BBFC",
        "#620570",
        "#EB8FFA"
    ]

    agrupacionDatos = tabla.groupby(columnaX)[columnaY].sum()
    plt.figure(figsize=(10, 5))
    plt.bar(agrupacionDatos.index, agrupacionDatos.values, color=colores)
    plt.title(titulo)
    plt.tight_layout()
    plt.show()
