
# Proyecto Final CS1400 - Calculadora de Distancias
# Extension 1: Diferencia horaria

from datetime import datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def calcular_diferencia_horaria(ciudad_origen, ciudad_destino):
    """
    Calcula la diferencia horaria entre dos ciudades.
    Muestra la hora local de cada ciudad y su diferencia.
    """

    try:
        # Obtener las zonas horarias de ambas ciudades
        zona_origen = ZoneInfo(ciudad_origen.timezone)
        zona_destino = ZoneInfo(ciudad_destino.timezone)

        # Obtener el mismo instante en ambas ciudades
        ahora = datetime.now(timezone.utc)

        hora_origen = ahora.astimezone(zona_origen)
        hora_destino = ahora.astimezone(zona_destino)

        # Calcular la diferencia entre sus UTC offsets
        diferencia = (
            hora_destino.utcoffset()
            - hora_origen.utcoffset()
        ).total_seconds() / 3600

        # Mostrar el resultado
        print("\n--- Diferencia horaria ---")
        print(
            f"Hora en {ciudad_origen.nombre}: "
            f"{hora_origen:%H:%M}"
        )
        print(
            f"Hora en {ciudad_destino.nombre}: "
            f"{hora_destino:%H:%M}"
        )

        if diferencia > 0:
            print(
                f"{ciudad_destino.nombre} está "
                f"{diferencia:g} horas por delante "
                f"de {ciudad_origen.nombre}."
            )
        elif diferencia < 0:
            print(
                f"{ciudad_destino.nombre} está "
                f"{abs(diferencia):g} horas por detrás "
                f"de {ciudad_origen.nombre}."
            )
        else:
            print("Ambas ciudades tienen la misma hora.")

    except (ZoneInfoNotFoundError, TypeError, ValueError):
        print("No se pudo calcular la diferencia horaria.")
