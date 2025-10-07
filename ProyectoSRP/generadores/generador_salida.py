import json

class GeneradorSalida:
    def generar(self, resultado, formato="texto"):
        if formato == "texto":
            return f"El promedio es {resultado}"
        elif formato == "json":
            return json.dumps({"promedio": resultado})
        elif formato == "html":
            return f"<html><body><h1>Promedio: {resultado}</h1></body></html>"
        else:
            raise ValueError("Formato no soportado")
