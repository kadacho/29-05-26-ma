frutas=["Maracuyá", "Pera"]

def muestraFruta():
    print("-"*20)
    c=1
    for f in frutas:
        print(f"{c}.- Fruta: {f}")
        c+=1
    print("-"*20)
def quitarFruta():
    fquitar=int(input("Ingrese el número de la fruta a quitar: "))
    frutas.pop(fquitar-1)
def actuFruta():
    opc=int(input("Ingrese el número de la fruta a actualizar: "))
    nuv=input("Ingrese la nueva fruta: ")
    frutas[opc-1]=nuv
def agreFruta():
    nombreF=input("Ingrese el nombre de la fruta: ")
    frutas.append(nombreF)

def feria():
    while True:
        print("1.- Agregar fruta")
        print("2.- Eliminar fruta")
        print("3.- Actualizar fruta")
        print("4.- Mostrar frutas")
        print("5.- Volver al menú principal")
        op=int(input("Seleccione una opción: "))
        match op:
            case 1:
                muestraFruta()
                agreFruta()
            case 2:
                muestraFruta()
                quitarFruta()
            case 3:
                muestraFruta()
                actuFruta()
            case 4:
                muestraFruta()
            case 5:
                break

feria()