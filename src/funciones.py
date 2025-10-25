print("Bienvenido a la calculadora")

def main():
    print("Pidiendo datos")
    opcion=0
    print("1 = Sumar")
    print("2 = Restar")
    print("3 = Multiplicar")
    print("4 = Dividir")
    opcion=int(input("Digita tu opción"))
    print(type(opcion))
    ejecutarOperacion(opcionLocal=opcion)

def ejecutarOperacion(opcionLocal: int):
    print("Ejecutando operación")
    print(opcionLocal)
    resultadoFinal=0
    if 1 == opcionLocal:
       resultadoFinal=sumar(1,2,3,4,5)
    if 2 == opcionLocal:
        resultadoFinal=restar(3,2)
    if 3 == opcionLocal:
        resultadoFinal=multiplicar(1,2,3,4,5)
    if 4 == opcionLocal:
        resultadoFinal= dividir(1,2)
    print(resultadoFinal)

def sumar(*numeros: int):
    print(numeros)
    resultado=0
    for numero in numeros:
        print(numero, resultado)
        resultado= resultado + numero
    return resultado

def restar(numero1: int, numero2: int)->int:
    resultado=numero1 - numero2
    return resultado

def multiplicar(*numeros: int):
    resultado= 1
    for numero in numeros:
        resultado*= numero
    return resultado 

def dividir(numero1: int, numero2: int):
    resultado= numero1/numero2
    return resultado
main()