# ==============================
# Sistema de Gestión de Biblioteca Digital
# Autor: Paul Figueroa
# Fecha: 2025-09-07
# ==============================

# Clase Libro
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # Usamos una tupla inmutable para título y autor
        self.info = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    def __str__(self):
        return f"{self.info[0]} - {self.info[1]} (Categoría: {self.categoria}, ISBN: {self.isbn})"


# Clase Usuario
class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []  # Lista de libros prestados

    def prestar_libro(self, libro):
        self.libros_prestados.append(libro)

    def devolver_libro(self, libro):
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)

    def listar_libros_prestados(self):
        if not self.libros_prestados:
            return "No tiene libros prestados."
        return "\n".join(str(libro) for libro in self.libros_prestados)

    def __str__(self):
        return f"Usuario: {self.nombre} (ID: {self.id_usuario})"


# Clase Biblioteca
class Biblioteca:
    def __init__(self):
        self.libros = {}          # Diccionario: ISBN -> Libro
        self.usuarios = {}        # Diccionario: ID -> Usuario
        self.ids_usuarios = set()   # Conjunto para asegurar IDs únicos

    # Gestión de libros
    def agregar_libro(self, libro):
        if libro.isbn not in self.libros:
            self.libros[libro.isbn] = libro
            print(f"Libro agregado: {libro}")
        else:
            print("Ya existe un libro con ese ISBN.")

    def quitar_libro(self, isbn):
        if isbn in self.libros:
            eliminado = self.libros.pop(isbn)
            print(f"Libro eliminado: {eliminado}")
        else:
            print("No se encontró el libro con ese ISBN.")

    # Gestión de usuarios
    def registrar_usuario(self, usuario):
        if usuario.id_usuario not in self.ids_usuarios:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_usuarios.add(usuario.id_usuario)
            print(f"Usuario registrado: {usuario}")
        else:
            print("El ID de usuario ya existe.")

    def dar_baja_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            eliminado = self.usuarios.pop(id_usuario)
            self.ids_usuarios.remove(id_usuario)
            print(f"Usuario dado de baja: {eliminado}")
        else:
            print("Usuario no encontrado.")

    # Préstamo y devolución de libros
    def prestar_libro(self, id_usuario, isbn):
        if id_usuario not in self.usuarios:
            print("Usuario no registrado.")
            return
        if isbn not in self.libros:
            print("Libro no disponible en la biblioteca.")
            return

        usuario = self.usuarios[id_usuario]
        libro = self.libros.pop(isbn)  # Lo sacamos de disponibles
        usuario.prestar_libro(libro)
        print(f"Libro prestado: {libro} a {usuario.nombre}")

    def devolver_libro(self, id_usuario, isbn):
        if id_usuario not in self.usuarios:
            print("Usuario no registrado.")
            return

        usuario = self.usuarios[id_usuario]
        for libro in usuario.libros_prestados:
            if libro.isbn == isbn:
                usuario.devolver_libro(libro)
                self.libros[isbn] = libro  # Lo regresamos a disponibles
                print(f"Libro devuelto: {libro} por {usuario.nombre}")
                return
        print("El usuario no tenía prestado ese libro.")

    # Búsquedas
    def buscar_por_titulo(self, titulo):
        resultados = [libro for libro in self.libros.values() if libro.info[0].lower() == titulo.lower()]
        return resultados if resultados else "No se encontraron libros con ese título."

    def buscar_por_autor(self, autor):
        resultados = [libro for libro in self.libros.values() if libro.info[1].lower() == autor.lower()]
        return resultados if resultados else "No se encontraron libros de ese autor."

    def buscar_por_categoria(self, categoria):
        resultados = [libro for libro in self.libros.values() if libro.categoria.lower() == categoria.lower()]
        return resultados if resultados else "No se encontraron libros en esa categoría."

    # Mostrar libros prestados por usuario
    def listar_libros_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            return self.usuarios[id_usuario].listar_libros_prestados()
        else:
            return "Usuario no encontrado."


# ==============================
# PRUEBAS DEL SISTEMA
# ==============================

if __name__ == "__main__":
    biblioteca = Biblioteca()

    # Crear libros
    libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", "Novela", "123")
    libro2 = Libro("El Principito", "Antoine de Saint-Exupéry", "Infantil", "456")
    libro3 = Libro("Python Básico", "Guido van Rossum", "Programación", "789")

    # Agregar libros a la biblioteca
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    # Registrar usuarios
    usuario1 = Usuario("Juan Pérez", "U001")
    usuario2 = Usuario("María López", "U002")
    biblioteca.registrar_usuario(usuario1)
    biblioteca.registrar_usuario(usuario2)

    # Prestar libro
    biblioteca.prestar_libro("U001", "123")

    # Listar libros prestados
    print("\nLibros prestados a Juan Pérez:")
    print(biblioteca.listar_libros_usuario("U001"))

    # Devolver libro
    biblioteca.devolver_libro("U001", "123")

    # Buscar libros
    print("\nBúsqueda por autor 'Guido van Rossum':")
    print(biblioteca.buscar_por_autor("Guido van Rossum"))
