
# Extension 2
# Grecia y Gaby

from api import obtener_coordenadas
from ciudad import Ciudad


def destinos_multiples():
    """
    Permite ingresar varios destinos desde una ciudad de origen.
    Calcula las distancias y las ordena de menor a mayor.
    """

    print("\n--- Destinos multiples ---")

    nombre_origen = input("Ciudad de origen: ").strip()

    try:
        datos_origen = obtener_coordenadas(nombre_origen)

        if not datos_origen:
            print("Ciudad de origen no encontrada.")
            return

        origen = Ciudad(
            datos_origen["nombre"],
            datos_origen["pais"],
            datos_origen["lat"],
            datos_origen["lon"]
        )

    except Exception as error:
        print(f"No se pudo consultar la ciudad: {error}")
        return

    destinos = []

    print("\nIngresa tus destinos.")
    print("Escribe 'listo' para terminar.")

    while True:
        nombre_destino = input("\nCiudad de destino: ").strip()

        if nombre_destino.lower() == "listo":
            break

        if not nombre_destino:
            print("Debes escribir una ciudad.")
            continue

        try:
            datos_destino = obtener_coordenadas(nombre_destino)

            if not datos_destino:
                print("Ciudad no encontrada. Intenta otra.")
                continue

            destino = Ciudad(
                datos_destino["nombre"],
                datos_destino["pais"],
                datos_destino["lat"],
                datos_destino["lon"]
            )

            distancia = origen.distancia_a(destino)

            destinos.append((distancia, destino))

            print(f"{destino.nombre} agregado correctamente.")

        except Exception as error:
            print(f"No se pudo consultar el destino: {error}")

    if not destinos:
        print("\nNo ingresaste destinos validos.")
        return

    destinos_ordenados = sorted(destinos, key=lambda elemento: elemento[0])

    print("\n--- Destinos ordenados por distancia ---")

    for indice, (distancia, destino) in enumerate(destinos_ordenados, start=1):
        print(f"{indice}. {destino.nombre}, {destino.pais}: {distancia:.2f} km")
