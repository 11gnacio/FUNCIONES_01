# Funciones en Python
def multiplicar(num1, num2):  # definimos la función multiplicación con los párametros
    resultado = num1 * num2  # instrucciones dentro de la función
    return resultado  # regresamos valor de resultado


a = int(input("Ingrese primer número: "))
b = int(input("Ingrese segundo número: "))
resultado_multiplicacion = multiplicar(a, b)
# Llamado a la función con argumentos 5 y 5
print(resultado_multiplicacion)
# Se guarda en la variable el resultado que la función regréso. Imprime: 25
print()

def buenos_dias(nombre):
    print("Buenos días " + nombre)


# Llamada a la función y asignaci´´on de valor a parámetro
buenos_dias("alegría")
buenos_dias("al amor")
buenos_dias("a la vida")
buenos_dias("señor Sol")


def buenos_dias_dos(nombre):
    return "Buenos días " + nombre


# El valor de retorno de la función es "Buenos días Python", por lo que el valor de mi variable frase será ese

frase = buenos_dias_dos("Python")
print(frase)  # Imprime: Buenos días Python
print()

#Ejercicio de retorno de valor.
#Crear una función que reciba una frase en dos parametros, (Una frase + una palabra).
#Devolver el valor de la frase completa e imprimir

def contruccion_frase(frase, palabra):
    return f"{frase} {palabra}"
 
def recibirFraces():
    frase = input("Ingrese una frase: ")
    palabra = input("Ingrese una palabra: ")
    resultadoFrase = contruccion_frase(frase, palabra)
    print(resultadoFrase)