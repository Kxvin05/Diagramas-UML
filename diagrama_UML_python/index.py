from modelo_producto import Producto
from modelo_libro import Libro
from modelo_revista import Revista
from modelo_articulo_online import ArticuloOnline
from modelo_articulo_de_segunda_mano import ArticuloSegundaMano
from modelo_novedades import Novedades
from modelo_usuario import Usuario
from modelo_editorial import Editorial
from modelo_servidor import Servidor
from modelo_procesador import Procesador
from modelo_indexador import Indexador
from modelo_recolector import Recolector
from modelo_hilo import Hilo


def main():
    print("------SISTEMA DE PUBLICACIONES ONLINE------")

    # Componentes del sistema
    servidor = Servidor()
    procesador = Procesador()
    indexador = Indexador()
    recolector = Recolector()
    hilo = Hilo()

    # Entidades principales
    editorial = Editorial(
        nombre="Editorial Alfa",
        direccion="Calle 123",
        telefono="3001234567"
    )

    usuario = Usuario(
        nombre="Kevin",
        apellido="Gomez",
        N_cuenta="CUENTA001",
        direccion="Bogota",
        login="kevin123",
        password="1234"
    )

    # Productos 
    libro = Libro(
        precio=45000,
        titulo="Python Basico",
        autor="Juan Perez",
        editorial=editorial.nombre,
        año_de_edicion=2023,
        preferencias="Programacion",
        genero="Educativo"
    )

    revista = Revista(
        precio=15000,
        titulo="Tech Today",
        autor="Varios",
        editorial=editorial.nombre,
        año_de_edicion=2024,
        preferencias="Tecnologia",
        categoria="Informatica"
    )

    articulo_online = ArticuloOnline(
        precio=0,
        titulo="Introduccion a UML",
        autor="Ana López",
        editorial=editorial.nombre,
        año_de_edicion=2024,
        preferencias="Ingenieria de Software",
        tema="Modelado UML"
    )

    articulo_segunda_mano = ArticuloSegundaMano(
        precio=20000,
        titulo="Libro Usado de Java",
        autor="Carlos Ruiz",
        editorial="Editorial Beta",
        año_de_edicion=2018,
        preferencias="Programacion",
        clasificacion="Usado - Buen estado",
        tema="Programacion Java",
        vendedor="Usuario123"
    )

    # Novedades 
    novedad = Novedades(
        clasificacion="Destacado",
        tema="Programación"
    )

    # Simulación del flujo del sistema
    servidor.muestra_pagina()

    usuario.leer(libro.titulo)
    usuario.comprar(libro.titulo)

    libro.vender()
    revista.ver_catalogo()

    articulo_online.publicar()
    articulo_segunda_mano.mostrar_detalles()

    hilo.busca_novedades()
    recolector.enviar_novedades()

    indexador.actualizar_alamcen()

    print("------FIN DEL SISTEMA------")


# Punto de entrada
if __name__ == "__main__":
    main()
