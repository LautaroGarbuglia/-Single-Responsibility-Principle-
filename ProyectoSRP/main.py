from fuentes.fuente_datos import FuenteDatos
from procesadores.procesador import Procesador
from generadores.generador_salida import GeneradorSalida
from entregas.entrega import Entrega

if __name__ == "__main__":
    # Fuente de datos
    fuente = FuenteDatos()
    datos = fuente.obtener_datos()

    # Procesamiento
    procesador = Procesador()
    resultado = procesador.calcular_promedio(datos)

    # Generación de salida
    generador = GeneradorSalida()
    salida = generador.generar(resultado, formato="json")

    # Entrega
    entrega = Entrega()
    entrega.guardar(salida, destino="reporte.json")
