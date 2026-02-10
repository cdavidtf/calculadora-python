while True:
    print("===== Calculadora =====")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Porcentaje")
    print("6. Salir")

    option = input("Seleccione una opción: ")

    if option == "6":
        print("Saliendo del programa...")
        break

    if option not in ["1", "2", "3", "4", "5"]:
        print("Opción inválida")
        continue

    a = float(input("Ingrese un número: "))
    b = float(input("Ingrese otro número: "))

    if option == "1":
        print("Resultado:", a + b)

    elif option == "2":
        print("Resultado:", a - b)

    elif option == "3":
        print("Resultado:", a * b)

    elif option == "4":
        if b == 0:
            print("No se puede dividir entre cero")
        else:
            print("Resultado:", a / b)

    elif option == "5":
        print("Resultado:", (a * b) / 100)