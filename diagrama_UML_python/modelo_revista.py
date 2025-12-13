from modelo_producto import Producto

class Revista(Producto):
    def __init__(self, precio, titulo, autor, editorial, año_de_edicion, preferencias, categoria):
        super().__init__(precio, titulo, autor, editorial, año_de_edicion, preferencias)
        self.categoria = categoria

    def imprimir_info(self):
        super().imprimir_info()
        print(f"La categoría de la revista es: {self.categoria}")
        return "Información de la revista impresa con éxito."