for numero in range(1, 11):
    print(numero, end=" ")
print("fin conteo")

# end=" ", evita el salto de linea y pone un espacio.


for numero in range(10, 0, -1):
    print(numero, end=" ")
print("fin conteo regresivo")



suma = 0
for numero in range(1, 101):
    suma += numero
print("La suma de los primeros 100 números es:", {suma})  
print("fin")

for numero in range(1, 21):
    if numero % 2 == 1:
        continue
    print(numero)
print("fin numeros pares")



for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")
print("fin multiplicar tabla del 7 ")   



suma, conteo = 0, 0
while True:
    dato = input("monto (preciona para terminar enter): ")
    if dato == "":
        break
    monto = float(dato)
    suma = suma + monto
    conteo = conteo + 1
if conteo > 0:
    print(f'total {suma} promedio {suma / conteo}')
print("fin del promedio y total")  
  


N = 10
while N >= 0:
    print(N)
    N -= 1
print("fin conteo regresivo")



suma = 0
while True:
    n = int(input("monto (o 0 para finalizar): "))
    if n == 0:
        break
        continue
    suma = suma + n
print(f'la suma unicamente de los positivos es: {suma}')
print("fin")


while True:
    nota = float(input("hola, ingresa la nota: "))
    if nota >= 0 and nota >= 5:
        print(f"La nota válida ingresada es: {nota}")
        break
    else:
        print("Error: Inténtalo de nuevo")
print("fin")


leer_nombres = False
while True:
    palabra = input('ingrese un nombre o s para salir: ')
    if palabra == "s":
        break
    if palabra == 'ana' or palabra == 'Ana':
        leer_nombres = True
if leer_nombres:
    print('si se encontro "a"')
else:
    print("no se encontro 'a'")
print("fin")
        



total = 40
while True:
    print("--- Menú ---")
    print("1. sumar al total")
    print("2. ver total")
    print("0. salir")
    
    opcion = int(input("ingrese una opcion: "))
    
    if opcion == 1:
        valor = float(input("dame un numero a sumar: "))
        total += valor
    elif opcion == 2:
        print(f"El total es: {total}")
    elif opcion == 0:
        print("Salió del programa.")
        break
    else:
        print("Intente de nuevo.")
print("fin")


minimo = {}
maximo = {}
while True:
    entrada = input("ingresa un numero(o 'ENTER' para salir): ")
    if entrada == "":
        break
    numero = float(entrada)
    if "min" not in minimo or numero < minimo["min"]:
        minimo["min"] = numero
    if "max" not in maximo or numero > maximo["max"]:
        maximo["max"] = numero
if minimo:
    print("El mínimo es:", minimo["min"])
if maximo:
    print("El máximo es:", maximo["max"])
else:
    print("No hubo datos ingresados.")
print("fin")