# Programa para analizar temperaturas durante 10 días

temperaturas = []
suma = 0
mayor = None
menor = None
contador_mayor_30 = 0

# Entrada y proceso
for i in range(10):
    temp = float(input(f"Ingrese la temperatura del día {i + 1}: "))
    temperaturas.append(temp)
    
    suma += temp
    
    if i == 0:
        mayor = temp
        menor = temp
    else:
        if temp > mayor:
            mayor = temp
        if temp < menor:
            menor = temp
    
    if temp > 30:
        contador_mayor_30 += 1

# Cálculo del promedio
promedio = suma / 10

# Salidas
print("Temperatura más alta:", mayor)
print("Temperatura más baja:", menor)
print("Promedio de temperaturas:", promedio)
print("Días con temperatura mayor a 30°C:", contador_mayor_30)
