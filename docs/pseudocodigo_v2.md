## Nuevas funciones del programa

Agregamos el cálculo de tiempos estimados de viaje en avión (800 km/h) y automóvil (80 km/h), utilizando la función `convertir_tiempo()` para mostrar las horas y minutos. También incluimos un resumen final con las distancias en kilómetros y millas.

## Pruebas realizadas

Probamos entradas vacías, ciudades inexistentes, errores de conexión, ciudades iguales y opciones inválidas. El programa manejó correctamente estos casos sin cerrarse inesperadamente.

# Extension 1: Diferencia horaria

Esta extensión permite conocer la hora actual y la diferencia horaria entre dos ciudades. Utilizamos la API Open-Meteo para obtener las zonas horarias y los módulos datetime y zoneinfo de Python para calcular la diferencia, considerando el horario de verano.

Cómo utilizarla: Seleccionamos la opción 2 del menú e ingresamos la ciudad de origen y destino.

Ejemplo de salida:

Hora en Lyon: 03:33
Hora en Salt Lake City: 19:33
Salt Lake City está 8 horas por detrás de Lyon.

Si una ciudad no existe o hay un error de conexión, el programa muestra un mensaje y regresa al menú principal.

# Extension 2: Calculadora de Distancias

Para el Paso 7 de nuestro proyecto final CS1400, reorganizamos nuestra calculadora utilizando Programación Orientada a Objetos (POO).

Creamos una clase llamada `Ciudad` en el archivo `ciudad.py`, que contiene cuatro atributos: nombre, país, latitud y longitud. Utilizamos el constructor `__init__()` para guardar estos datos y el método `__str__()` para mostrar la información de cada ciudad.

También agregamos el método `distancia_a()`, que permite calcular la distancia entre dos objetos Ciudad utilizando la función `calcular_distancia()` del archivo `utils.py`, donde aplicamos la fórmula de Haversine.

En `main.py`, el usuario ingresa las ciudades de origen y destino. El programa consulta sus coordenadas mediante `api.py` y crea dos objetos de la clase `Ciudad`. Después calcula la distancia utilizando `origen.distancia_a(destino)`, realiza la conversión a millas y estima los tiempos de viaje en avión y automóvil.

Finalmente, muestra un resumen del viaje y regresa al menú principal, permitiendo realizar otro cálculo o salir del programa.