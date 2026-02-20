class Nodo:
	def __init__(self, data):
		self.data = data
		self.siguiente = None

class ListaCC:
  def __init__(self):
    self.cabeza = None
  
  def vacio(self):
    if self.cabeza == None:
      print("Está vacia")
    else:
      print("Lista no vacia")

  def agregarInicio(self, data):
    nuevo_nodo = Nodo(data)
    if self.cabeza is None:
      self.cabeza = nuevo_nodo
      return
    else:
      nuevo_nodo.siguiente = self.cabeza
      self.cabeza = nuevo_nodo

  #Buscar un elemento
  def buscarElemento(self, valor):
    actual = self.cabeza
    while actual != None:
      if actual == valor:
        print("True")
        return True
      actual = actual.siguiente
    print("False")
    return False
    
  # Contar elementos
  def contarElementos(self, data):
    actual = self.cabeza
    cont = 0
    while actual != None:
      cont += 1
      actual = actual.siguiente
    print(f"Hay {cont} huespedes en la lista")


class ListaName:

  def __init__(self):
    self.cabeza = None

  def vacio(self):
    if self.cabeza == None:
      print("Está vacia")
    else:
      print("Lista no vacia")

  def agregarInicio(self, data):
    nuevo_nodo = Nodo(data)
    if self.cabeza is None:
      self.cabeza = nuevo_nodo
      return
    else:
      nuevo_nodo.siguiente = self.cabeza
      self.cabeza = nuevo_nodo

  def buscarElemento(self, valor):
    actual = self.cabeza
    while actual != None:
      if actual == valor:
        print("True")
        return True
      actual = actual.siguiente
    print("False")
    return False
    
    # Contar elementos
  def contarElementos(self, data):
    actual = self.cabeza
    cont = 0
    while actual != None:
      cont += 1
      actual = actual.siguiente
    print(f"Hay {cont} huespedes en la lista")

if __name__ == '__main__':
  lista = ListaCC()

  cc = int(input('Ingrese el número de cédula del cliente: '))
  name = str(input('Ingrese el nombre del cliente: '))

  lista.agregarInicio(cc)
  print(f"El número de cédula {cc} fue agregado a la lista")
  print(f"El nombre {name} fue agregado a la lista")
  print(lista)