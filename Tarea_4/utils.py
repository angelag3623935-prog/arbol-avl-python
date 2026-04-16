import csv

# Cargar datos desde CSV
def cargar_csv(ruta):
    datos = []
    try:
        with open(ruta, newline='') as archivo:
            lector = csv.reader(archivo)
            for fila in lector:
                for valor in fila:
                    datos.append(int(valor))
    except Exception as e:
        print("Error al leer CSV:", e)
    
    return datos


# Generar archivo Graphviz (.dot)
def generar_graphviz(raiz):
    dot = "digraph AVL {\n"

    def recorrer(nodo):
        nonlocal dot
        if nodo:
            if nodo.izquierda:
                dot += f"{nodo.valor} -> {nodo.izquierda.valor};\n"
                recorrer(nodo.izquierda)
            if nodo.derecha:
                dot += f"{nodo.valor} -> {nodo.derecha.valor};\n"
                recorrer(nodo.derecha)

    recorrer(raiz)
    dot += "}"

    # Guardar archivo
    with open("arbol.dot", "w") as f:
        f.write(dot)

    print("Archivo 'arbol.dot' generado correctamente")