print("\n**BIENVENIDO**")

def quick_sort(lista):
    if len(lista) <= 1:
        return lista

    pivote = lista[0]
    menores = [x for x in lista[1:] if x < pivote]
    iguales = [x for x in lista if x == pivote]
    mayores = [x for x in lista[1:] if x > pivote]

    return quick_sort(menores) + iguales + quick_sort(mayores)

def Registrar_Estudiantes():
    nombres = []
    cantidad = int(input("Cuantos estudiantes desea registrar? "))
    for x in range(cantidad):
        nombre = input(f"Ingrese el nombre del estudiante #{x+1} ")
        nombres.append(nombre)
    return nombres
lista_nombres = Registrar_Estudiantes()
nombres = quick_sort(lista_nombres)
print(f"\nLISTA DE NOMBRES ORDENADOS")
for x in nombres:
    print(x)