from nodo import Nodo

class ABB:

    # Insertar nodo
    def insertar(self, raiz, valor):
        if not raiz:
            return Nodo(valor)
        
        if valor < raiz.valor:
            raiz.izquierda = self.insertar(raiz.izquierda, valor)
        else:
            raiz.derecha = self.insertar(raiz.derecha, valor)

        return raiz

    # Buscar nodo
    def buscar(self, raiz, valor):
        if raiz is None or raiz.valor == valor:
            return raiz
        
        if valor < raiz.valor:
            return self.buscar(raiz.izquierda, valor)
        
        return self.buscar(raiz.derecha, valor)

    # Obtener el nodo con el valor mínimo
    def minimo(self, nodo):
        actual = nodo
        while actual.izquierda:
            actual = actual.izquierda
        return actual

    # Eliminar nodo
    def eliminar(self, raiz, valor):
        if not raiz:
            return raiz
        
        if valor < raiz.valor:
            raiz.izquierda = self.eliminar(raiz.izquierda, valor)
        
        elif valor > raiz.valor:
            raiz.derecha = self.eliminar(raiz.derecha, valor)
        
        else:
            # Caso 1: sin hijo o un hijo
            if not raiz.izquierda:
                return raiz.derecha
            elif not raiz.derecha:
                return raiz.izquierda
            
            # Caso 2: dos hijos
            temp = self.minimo(raiz.derecha)
            raiz.valor = temp.valor
            raiz.derecha = self.eliminar(raiz.derecha, temp.valor)

        return raiz