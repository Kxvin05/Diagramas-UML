from modelo_producto import Producto

class ArticuloOnline(Producto):
    def __init__(self, precio, titulo, autor, editorial, año_de_edicion, preferencias, tema):
        super().__init__(precio, titulo, autor, editorial, año_de_edicion, preferencias)
        self.tema = tema

    def publicar(self):
        print(f"Publicando el artículo en línea: {self.titulo}")

