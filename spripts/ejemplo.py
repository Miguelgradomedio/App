def calcular_total():
    pass

# Metodo saludar
def saludar(nombre,edad):
    print(f"Hola {nombre}, tienes {edad} años")

def pedir_nombre():
    nombre = input("Ingrese su nombre: ")
    apellido = input("Ingrese su apellido: ")
    return nombre, apellido

def sumar(a,b = 0):
    return a + b

def restar(a,b = 0):
    return a - b

if __name__ == '__main__':
    print("Inicio")
    suma = sumar(a=4,b=10)
    print(suma)
    nombre,apellido = pedir_nombre()
    print(nombre)
    print(apellido)
    saludar(nombre="Miguel",edad=20)
    lista = [1,2,3,4,5]
    tupla = (1,'a',True)
    dicionario = {'nombre':'Miguel','edad':20}

