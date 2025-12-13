class Editorial():
    def __init__(self, nombre, direccion, telefono,):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
  
    def vender(self, producto):
        print(f"Vendiendo {producto.titulo} de la editorial {self.nombre}")
        
    def mostrar_info(self):
        print(f"Editorial: {self.nombre}")
        print(f"Dirección: {self.direccion}")
        print(f"Teléfono: {self.telefono}")
        print(f"Email: {self.email}")
        return "Información de la editorial mostrada con éxito."