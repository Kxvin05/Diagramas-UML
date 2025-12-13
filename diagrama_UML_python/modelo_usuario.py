class Usuario:
    def __init__(self, nombre, apellido, N_cuenta, direccion, login, password):
        self.nombre = nombre
        self.apellido = apellido
        self.N_cuenta = N_cuenta
        self.direccion = direccion
        self.login = login
        self.password = password

    def enviar_sugerencia(self, sugerencia):
        print(f"Sugerencia enviada por {self.nombre}: {sugerencia}")

    def leer(self, nombre):
        print(f"{self.nombre} está leyendo {nombre}")

    def comprar(self, producto):
        print(f"{self.nombre} ha comprado {producto}")

    def vender(self, producto):
        print(f"{self.nombre} ha vendido {producto}")

    def realizar_reclamo(self, reclamo):
        print(f"{self.nombre} ha realizado un reclamo: {reclamo}")

    def info_usuario(self):
        print(f"Nombre: {self.nombre}")
        print(f"Numero de cuenta: {self.N_cuenta}")
        print(f"Direccion: {self.direccion}")
        print(f"Login: {self.login}")
        print(f"Password: {self.password}")
