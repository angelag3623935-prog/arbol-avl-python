from arbol_avl import AVL
from utils import cargar_csv, generar_graphviz

def menu():
    arbol = AVL()
    raiz = None

    while True:
        print("\n--- MENÚ ÁRBOL AVL ---")
        print("1. Insertar número")
        print("2. Buscar número")
        print("3. Eliminar número")
        print("4. Cargar desde CSV")
        print("5. Visualizar con Graphviz")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                valor = int(input("Ingrese número: "))
                raiz = arbol.insertar(raiz, valor)
                print("Insertado correctamente")
            except:
                print("Entrada inválida")

        elif opcion == "2":
            try:
                valor = int(input("Número a buscar: "))
                resultado = arbol.buscar(raiz, valor)
                if resultado:
                    print("Elemento encontrado")
                else:
                    print("No se encuentra en el árbol")
            except:
                print("Entrada inválida")

        elif opcion == "3":
            try:
                valor = int(input("Número a eliminar: "))
                raiz = arbol.eliminar(raiz, valor)
                print("Eliminado correctamente")
            except:
                print("Entrada inválida")

        elif opcion == "4":
            ruta = input("Ingrese ruta del archivo CSV: ")
            datos = cargar_csv(ruta)
            for num in datos:
                raiz = arbol.insertar(raiz, num)
            print("Datos cargados correctamente")

        elif opcion == "5":
            if raiz is None:
                print("El árbol está vacío")
            else:
                generar_graphviz(raiz)
                print("Ahora ejecuta: dot -Tpng arbol.dot -o arbol.png")

        elif opcion == "6":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida")


if __name__ == "__main__":
    menu()