class Novedades:
    def __init__(self, clasificacion, tema):
        self.clasificacion = clasificacion
        self.tema = tema

    def cambiar_clasificacion(self):
        print(f"Clasificación: {self.clasificacion}")
        print(f"Tema: {self.tema}")
