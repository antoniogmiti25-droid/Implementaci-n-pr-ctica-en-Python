
# Crear la clase Nodo
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


# Insertar elementos en el árbol
def Insertar(raiz, valor):
    if raiz is None:
        return Nodo(valor)

    if valor < raiz.valor:
        raiz.izquierdo = Insertar(raiz.izquierdo, valor)
    elif valor > raiz.valor:
        raiz.derecho = Insertar(raiz.derecho, valor)

    return raiz


# Recorrido Preorden
def Preorden(nodo):
    if nodo is not None:
        print(nodo.valor, end=" ")
        Preorden(nodo.izquierdo)
        Preorden(nodo.derecho)


# Recorrido Inorden
def Inorden(nodo):
    if nodo is not None:
        Inorden(nodo.izquierdo)
        print(nodo.valor, end=" ")
        Inorden(nodo.derecho)


# Recorrido Postorden
def Postorden(nodo):
    if nodo is not None:
        Postorden(nodo.izquierdo)
        Postorden(nodo.derecho)
        print(nodo.valor, end=" ")


# Buscar un elemento
def Buscar(nodo, valor):
    if nodo is None:
        return False

    if nodo.valor == valor:
        return True

    if valor < nodo.valor:
        return Buscar(nodo.izquierdo, valor)

    return Buscar(nodo.derecho, valor)


# Encontrar el menor elemento
def Minimo(nodo):
    actual = nodo
    while actual.izquierdo is not None:
        actual = actual.izquierdo
    return actual


# Eliminar un elemento
def Eliminar(nodo, valor):
    if nodo is None:
        return None

    if valor < nodo.valor:
        nodo.izquierdo = Eliminar(nodo.izquierdo, valor)

    elif valor > nodo.valor:
        nodo.derecho = Eliminar(nodo.derecho, valor)

    else:
        if nodo.izquierdo is None:
            return nodo.derecho

        elif nodo.derecho is None:
            return nodo.izquierdo

        sucesor = Minimo(nodo.derecho)
        nodo.valor = sucesor.valor
        nodo.derecho = Eliminar(nodo.derecho, sucesor.valor)

    return nodo


# Crear el árbol binario
raiz = None

valores = [50, 30, 70, 20, 40, 60, 80]

for valor in valores:
    raiz = Insertar(raiz, valor)


# Mostrar los recorridos
print("Preorden:", end=" ")
Preorden(raiz)

print("\nInorden:", end=" ")
Inorden(raiz)

print("\nPostorden:", end=" ")
Postorden(raiz)


# Buscar elementos
print("\nBuscar 60:", Buscar(raiz, 60))
print("Buscar 90:", Buscar(raiz, 90))


# Eliminar el número 20
raiz = Eliminar(raiz, 20)

print("\nInorden después de eliminar 20:", end=" ")
Inorden(raiz)

print()
