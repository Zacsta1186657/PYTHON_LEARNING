cantidadNum = int(input("¿Cuántos números deseas ingresar? : "))

listado_numero = []
cont = 0

while cantidadNum > cont:

    numeros = int(input("Ingresa el número " + str(cont + 1) + " : "))

    listado_numero.append(numeros)

    cont = cont + 1

"""Cantidad de Numeros"""
Cant_numeros = len(listado_numero)

"""Suma del Total"""
Sum_total = sum(listado_numero)

"""Promedio"""
Prom = round(Sum_total / Cant_numeros, 2)

"""Numero Mayor"""
Num_Mayor = max(listado_numero)

"""Numero Menor"""
Num_Menor = min(listado_numero)

"""Positivo y Negativo Y Cero"""
Cant_num_nega = 0
Cant_num_posi = 0
Cant_num_cero = 0

for i in listado_numero:
    if(i == 0):
        Cant_num_cero = Cant_num_cero + 1
    elif(i > 0):
        Cant_num_posi = Cant_num_posi + 1
    else:
        Cant_num_nega = Cant_num_nega + 1

"""Pare e Impares"""
Cant_num_pares = 0
Cant_num_impares = 0

for i in listado_numero:
    if(i % 2 == 0):
        Cant_num_pares = Cant_num_pares + 1
    else:
        Cant_num_impares = Cant_num_impares + 1

print("                                         ")
print("-----------------------------------------")
print("Cantidad de números: " + str(Cant_numeros))
print("Suma total: " + str(Sum_total))
print("Promedio: " + str(Prom))
print("Número mayor: " + str(Num_Mayor))
print("Número menor: " + str(Num_Menor))
print("-----------------------------------------")
print("Positivos : " + str(Cant_num_posi))
print("Negativos : " + str(Cant_num_nega))
print("Ceros : " + str(Cant_num_cero))
print("-----------------------------------------")
print("Pares : " + str(Cant_num_pares))
print("Impares : " + str(Cant_num_impares))


