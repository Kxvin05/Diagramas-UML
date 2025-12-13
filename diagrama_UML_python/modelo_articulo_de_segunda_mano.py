from modelo_producto import Producto

class ArticuloSegundaMano(Producto):
    def __init__(self, precio, titulo, autor, editorial, año_de_edicion, preferencias,clasificacion, tema, vendedor):
        super().__init__(precio, titulo, autor, editorial, año_de_edicion, preferencias)
        self.clasificacion = clasificacion
        self.tema = tema
        self.vendedor = vendedor

    def mostrar_detalles(self):
        print(f"Título: {self.titulo}")
        print(f"Clasificación: {self.clasificacion}")
        print(f"Tema: {self.tema}")
        print(f"Vendedor: {self.vendedor}")
