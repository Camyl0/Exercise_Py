try:
    number_1 = int(input("Escribe tu primer numero:"))
    number_2 = int(input("Escribe tu segundo numero:"))
    
    suma = number_1 + number_2

    print(f"La sumatoria es: {suma}")

except ValueError:
    print("verifica si es un numero , no se admiten letras, o caracteres especiales")
    
