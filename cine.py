# Crear matriz 3x4 con todos los asientos libres (0)
asientos = [[0 for j in range(4)] for i in range(3)]

while True:
    print("\n--- Reserva de Asiento ---")
    
    f = int(input("Ingrese fila (0 a 2): "))
    c = int(input("Ingrese columna (0 a 3): "))

    if 0 <= f <= 2 and 0 <= c <= 3:
        if asientos[f][c] == 0:
            asientos[f][c] = 1
            print("Asiento reservado correctamente.")
        else:
            print("Ese asiento ya está reservado.")
    else:
        print("Fila o columna fuera de rango.")

    print("\nEstado de la sala:")
    for i in range(3):
        for j in range(4):
            print(asientos[i][j], end=" ")
        print()

    opcion = input("\n¿Desea reservar otro asiento? (s/n): ")
    if opcion.lower() != "s":
        break

print("Programa finalizado.")