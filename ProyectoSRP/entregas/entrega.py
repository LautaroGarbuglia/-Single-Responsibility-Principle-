class Entrega:
    def guardar(self, salida, destino="reporte.txt"):
        with open(destino, "w") as f:
            f.write(salida)
