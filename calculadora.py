#Funciones
def calcular_promedio(lista):
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)

def celsius_a_fahrenheit(c):
    return c * 9 / 5 + 32

def km_a_millas(km):
    return km * 0.621371

def kg_a_libras(kg):
    return kg * 2.20462

while True:
    print("===MENU DE OPCIONES===" "\n"
      "1)Promedio de Calificaciones" "\n"
      "2)Conversor de Unidades" "\n"
      "3)Salir" "\n")
    opcion = input("Ingresa el numero de la opcion que deseas ejecutar: ")
    if opcion not in ("1","2","3"):
        print("Opcion invalida")
    elif opcion == "1":
        calificaciones = []
        print("\n")
        print("ESCRIBE 'SALIR' para terminar ejecucion")
        while True:
            respuesta = input("Ingresa una calificacion: ").lower()
            if respuesta == "salir":
                break
            else:
                numero = float(respuesta)
                if numero < 0 or numero > 10:
                    print("Calificacion invalida: escribe un numero de 0 a 10")
                else:
                    calificaciones.append(numero)
        if len(calificaciones) == 0:
            print("No capturaste ninguna calificacion")
            print("\n")
        else:
           
            print(f"Promedio: {calcular_promedio(calificaciones):.2f}")
            print("\n")
    elif opcion == "2":
        print("===MENU DE CONVERSIONES===" "\n"
            "1)Celsius a Fahrenheit" "\n"
            "2)Kilometros a Millas" "\n"
            "3)Kilogramos a libras" "\n")
        opcion_conversion = input("Ingresa el numero de la conversion que quieres ejecutar: ")
        if opcion_conversion not in ("1","2","3"):
            print("Tu opcion ingresada no corresponde con ninguna de las opciones disponibles")
            print("\n")
        else:
            valor_a_convertir = float(input("Ingresa el valor que deseas convertir: "))
            match opcion_conversion:
                case "1":
                    print(f"{valor_a_convertir:.2f}°C = {celsius_a_fahrenheit(valor_a_convertir):.2f}°F")
                    print("\n")
                case "2":
                    print(f"{valor_a_convertir:.2f} Km = {km_a_millas(valor_a_convertir):.2f} millas")
                    print("\n")
                case "3":
                    print(f"{valor_a_convertir:.2f} Kg = {kg_a_libras(valor_a_convertir):.2f} libras")
                    print("\n")
    elif opcion == "3":
        print("Gracias por usar nuestro menu, vuelva pronto")
        break
print("\n")






