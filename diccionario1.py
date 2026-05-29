productos=[
    ["Xbox Series S", 300000],
    ["Sony PS5", 600000],
    ["LGTV 60 Pulgadas", 450000]
]

def menuProd():
    select=1
    for p in productos:
        print(f"{select}.- Producto: {p[0]} Precio: ${p[1]}")
        select+=1

def selectAdmin():
    while True:
        print("1.- Agregar producto")
        print("2.- Eliminar producto")
        print("3.- Actualizar producto")
        print("4.- Mostrar producto")
        op=int(input("Seleccione una opción: "))
        match op:
            case 1:
                nuevoProd=input("Ingrese el nombre del producto: ")
                precioProd=int(input("Ingrese su precio: "))
                productos.append([nuevoProd, precioProd])
            case 2:
                eliminaProd=input("(Ingrese 'salir' para salir) Ingrese el nombre del producto: ")
                while eliminaProd not in productos[0] and eliminaProd.lower!="salir":
                    eliminaProd=input("(Ingrese 'salir' para salir) Ingrese un nombre de la lista: ")
                    if eliminaProd.lower=="salir":
                        op=0
                        break
                    else:
                        productos.remove(eliminaProd)
                        op=0
            case 4:
                menuProd()
                op=0

                    

def menuPrincipal():
    print("1. Menú admin")
    print("2. Menú cliente")
    print("3. Menú salir")

def selectProd():
    op=0
    total=0
    while op!=4:
        menuProd()
        op=int(input("Seleccione una opcion: "))
        match op:
            case 1:
                print("El valor a pagar ", 250000*1.19)
                total+=250000*1.19
            case 2:
                print("El valor a pagar ", 500000*1.19)
                total+=500000*1.19
            case 3:
                print("El valor a pagar ", 600000*1.19)
                total+=600000*1.19
            case 4:
                print("Saliendo")
                print(f"El total a pagar es {total}")
            case _:
                print("Opcion Invalida")

def selectPrincipal():
    while True:
        menuPrincipal()
        op=int(input("Seleccione una opción: "))
        match op:
            case 1:
                print("---Menú Admin---")
                selectAdmin()
            case 2:
                print("---Menú Cliente---")
                selectProd()
            case 3:
                print("---Salir---")
                break

selectPrincipal()