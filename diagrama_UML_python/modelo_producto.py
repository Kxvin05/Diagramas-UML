class Producto:
    def __init__(self, precio, titulo, autor, editorial, año_de_edicion, preferencias):
        self.precio = precio
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.año_de_edicion = año_de_edicion
        self.preferencias = preferencias

    def vender(self):
        print(f"Vendido: {self.titulo} por {self.precio} COP")

    def comprar(self):
        print(f"Comprado por la edcitorial: {self.editorial}")

    def ver_catalogo(self):
        print(f"Catalogo: {self.titulo} de {self.autor}, publicado por {self.editorial} en {self.año_de_edicion}. Precio: {self.precio} COP")

    def imprimir_info(self):
        print(f"El precio del producto es: {self.precio} COP")
        print(f"El título del producto es: {self.titulo}")
        print(f"El autor del producto es: {self.autor}")
        print(f"La editorial del producto es: {self.editorial}")
        print(f"El año de edición del producto es: {self.año_de_edicion}")
        print(f"Las preferencias del producto son: {self.preferencias}")
        return "Información del producto impresa con éxito."