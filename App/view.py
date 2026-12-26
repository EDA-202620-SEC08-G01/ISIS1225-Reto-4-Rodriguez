import sys
from App import logic
from DataStructures.List import array_list as al

default_limit = 1000
sys.setrecursionlimit(default_limit * 10)

def new_logic():
    """
        Se crea una instancia del controlador
    """
    return logic.new_logic()


def print_menu():
    print("Bienvenido")
    print("0- Cargar información")
    print("1- Ejecutar Requerimiento 1")
    print("2- Ejecutar Requerimiento 2")
    print("3- Ejecutar Requerimiento 3")
    print("4- Ejecutar Requerimiento 4")
    print("5- Ejecutar Requerimiento 5")
    print("6- Ejecutar Requerimiento 6")
    print("7- Salir")

def load_data(control):
    """
    Carga los datos
    """
    size = input("Ingrese el tamaño del dataset (ej. 05, 25, 50, 75, 100): ")
    return logic.load_data(control, size)


def print_data(control, id):
    """
        Función que imprime un dato dado su ID
    """
    #TODO: Realizar la función para imprimir un elemento
    pass



def print_req_1(control):
    o = int(input("Origen: "))
    d = int(input("Destino: "))
    res = logic.req_1(control, o, d)

    print(f"Tiempo: {res['time_ms']:.2f} ms")
    if not res["found"]:
        print("No existe ruta.")
        return

    print(f"Nodos: {res['total_nodes']} | Arcos: {res['total_edges']}")
    print(f"Dist: {res['total_dist']:.2f} m | Tiempo: {res['total_time']:.2f} s")

    print("--- Nodos ---")
    n = al.size(res["nodes"])
    if n <= 10:
        for i in range(n):
            print(al.get_element(res["nodes"], i))
    else:
        for i in range(5):
            print(al.get_element(res["nodes"], i))
        print("...")
        for i in range(n - 5, n):
            print(al.get_element(res["nodes"], i))

    print("--- Arcos ---")
    m = al.size(res["edges"])
    if m <= 10:
        for i in range(m):
            print(al.get_element(res["edges"], i))
    else:
        for i in range(5):
            print(al.get_element(res["edges"], i))
        print("...")
        for i in range(m - 5, m):
            print(al.get_element(res["edges"], i))




def print_req_4(control):
    o = int(input("Nodo inicial: "))
    res = logic.req_4(control, o)

    print(f"Tiempo: {res['time_ms']:.2f} ms")
    print(f"Alcanzables: {res['reachable']} | No alcanzables: {res['unreachable']}")
    print(f"Más lejano T: {res['far_t']} | Más lejano D: {res['far_d']}")

    print("--- Comparación ---")
    n = al.size(res["nodes"])
    if n <= 20:
        for i in range(n):
            print(al.get_element(res["nodes"], i))
    else:
        for i in range(10):
            print(al.get_element(res["nodes"], i))
        print("...")
        for i in range(n - 10, n):
            print(al.get_element(res["nodes"], i))
            
            
            

# Se crea la lógica asociado a la vista
control = new_logic()

# main del ejercicio
def main():
    """
    Menu principal
    """
    working = True
    #ciclo del menu
    while working:
        print_menu()
        inputs = input('Seleccione una opción para continuar\n')
        if int(inputs) == 0:
            print("Cargando información de los archivos ....\n")
            data = load_data(control)
        elif int(inputs) == 1:
            print_req_1(control)

        elif int(inputs) == 2:
            print_req_2(control)

        elif int(inputs) == 3:
            print_req_3(control)

        elif int(inputs) == 4:
            print_req_4(control)

        elif int(inputs) == 5:
            print_req_5(control)

        elif int(inputs) == 5:
            print_req_6(control)

        elif int(inputs) == 7:
            working = False
            print("\nGracias por utilizar el programa") 
        else:
            print("Opción errónea, vuelva a elegir.\n")
    sys.exit(0)
