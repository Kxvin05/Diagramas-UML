from modelo_producto import Producto

class Libro(Producto):
    def __init__(self, precio, titulo, autor, editorial, año_de_edicion, preferencias, genero,):
        super().__init__(precio, titulo, autor, editorial, año_de_edicion, preferencias)
        self.genero = genero

    def imprimir_info(self):
        super().imprimir_info()
        print(f"El género del libro es: {self.genero}")
        return "Información del libro impresa con éxito."