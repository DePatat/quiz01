import time

class Nodo:
    def __init__(self, cedula, nombre, habitacion):
        self.cedula = cedula
        self.nombre = nombre
        self.habitacion = habitacion
        self.siguiente = None

class Hotel:
    def __init__(self, total_habitaciones):
        self.vigentes = None
        self.salidas = None
        self.total_habitaciones = total_habitaciones

    def habitacion_ocupada(self, num):
        actual = self.vigentes
        while actual:
            if actual.habitacion == num:
                return True
            actual = actual.siguiente
        return False

    def registrar_entrada(self, cedula, nombre, habitacion):
        if habitacion < 1 or habitacion > self.total_habitaciones:
            print(f"La habitación {habitacion} no existe.")
            return
        if self.habitacion_ocupada(habitacion):
            print(f"La habitación {habitacion} ya está ocupada.")
            return
        nuevo = Nodo(cedula, nombre, habitacion)
        if not self.vigentes:
            self.vigentes = nuevo
        else:
            actual = self.vigentes
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo
        print(f"Huésped \033[1m{nombre}\033[0m registrado en habitación {habitacion}.")

    def registrar_salida(self, cedula):
        actual = self.vigentes
        previo = None
        while actual:
            if actual.cedula == cedula:
                if previo:
                    previo.siguiente = actual.siguiente
                else:
                    self.vigentes = actual.siguiente
                nuevo_salida = Nodo(actual.cedula, actual.nombre, actual.habitacion)
                if not self.salidas:
                    self.salidas = nuevo_salida
                else:
                    aux = self.salidas
                    while aux.siguiente:
                        aux = aux.siguiente
                    aux.siguiente = nuevo_salida
                print(f"Salida registrada: {actual.nombre} ha liberado la habitación {actual.habitacion}.")
                return
            previo = actual
            actual = actual.siguiente
        print("No se encontró un huésped vigente con esa cédula.")

    def consulta_individual(self, cedula):
        actual = self.vigentes
        while actual:
            if actual.cedula == cedula:
                print(f"\n--- Datos del Huésped ---")
                print(f"Nombre: {actual.nombre}\nCédula: {actual.cedula}\nHabitación: {actual.habitacion}")
                return
            actual = actual.siguiente
        print("Huésped no encontrado en los registros vigentes.")

    def consulta_total_llegada(self):
        actual = self.vigentes
        if not actual:
            print("No hay huéspedes registrados.")
            return
        print("\n--- Huéspedes por Orden de Llegada ---")
        while actual:
            print(f"[{actual.cedula}] - {actual.nombre} (Hab: {actual.habitacion})")
            actual = actual.siguiente

    def consulta_total_cedula(self):
        if not self.vigentes:
            print("No hay huéspedes registrados.")
            return
        lista_temp = []
        actual = self.vigentes
        while actual:
            lista_temp.append(actual)
            actual = actual.siguiente
        for i in range(len(lista_temp)):
            for j in range(0, len(lista_temp) - i - 1):
                if lista_temp[j].cedula > lista_temp[j + 1].cedula:
                    lista_temp[j], lista_temp[j + 1] = lista_temp[j + 1], lista_temp[j]
        print("\n--- Huéspedes por Cédula ---")
        for h in lista_temp:
            print(f"[{h.cedula}] - {h.nombre} (Hab: {h.habitacion})")

    def listar_habitaciones(self, tipo):
        ocupadas = []
        actual = self.vigentes
        while actual:
            ocupadas.append(actual.habitacion)
            actual = actual.siguiente
        if tipo == 1:
            print("\n--- Habitaciones Disponibles ---")
            for i in range(1, self.total_habitaciones + 1):
                if i not in ocupadas: print(f"Habitación {i}", end=" | ")
            print()
        else:
            print("\n--- Habitaciones Ocupadas ---")
            if not ocupadas: print("Ninguna.")
            for i in ocupadas: print(f"Habitación {i}", end=" | ")
            print()

hotel = Hotel(20)

while True:
    print("\n --- Sistema de Administración Hotelera --- \n")
    print("1. Registrar entrada")
    print("2. Registrar salida")
    print("3. Consultas de huéspedes vigentes")
    print("4. Consulta de habitaciones")
    print("5. Salir")
    try:
        opc = int(input("\nSeleccione una opción: "))
    except ValueError:
        continue
    match opc:
        case 1:
            c = input("Cédula del cliente: ")
            n = input("Nombre del cliente: ")
            h = int(input("Número de habitación: "))
            hotel.registrar_entrada(c, n, h)
            time.sleep(1)
        case 2:
            c = input("Cédula del cliente que se retira: ")
            hotel.registrar_salida(c)
            time.sleep(1)
        case 3:
            print("\n1. Consulta Individual\n2. Consulta Total")
            sub = int(input("Opción: "))
            if sub == 1:
                c = input("Ingrese cédula: ")
                hotel.consulta_individual(c)
            elif sub == 2:
                print("1. Por Cédula\n2. Por Orden de Llegada")
                tipo = int(input("Opción: "))
                if tipo == 1: hotel.consulta_total_cedula()
                else: hotel.consulta_total_llegada()
            time.sleep(2)
        case 4:
            print("\n1. Disponibles\n2. Ocupadas")
            tipo = int(input("Opción: "))
            hotel.listar_habitaciones(tipo)
            time.sleep(2)
        case 5:
            print("Cerrando sistema...")
            time.sleep(0.75)
            break