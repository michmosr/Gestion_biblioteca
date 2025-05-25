from libro import Libro
from usuario import Usuario

libros = {}
usuarios = {}

def registrar_libro():
    id_libro = input("ID del libro: ")
    if id_libro in libros:
        print("❌ El ID ya existe.")
        return
    nombre = input("Nombre del libro: ")
    autor = input("Autor del libro: ")
    libros[id_libro] = Libro(id_libro, nombre, autor)
    print("✅ Libro registrado exitosamente.")

def registrar_usuario():
    cedula = input("Cédula del usuario: ")
    if not cedula.isdigit():
        print("❌ La cédula debe ser numérica.")
        return
    if cedula in usuarios:
        print("❌ El usuario ya existe.")
        return
    nombre = input("Nombre: ")
    apellidos = input("Apellidos: ")
    usuarios[cedula] = Usuario(cedula, nombre, apellidos)
    print("✅ Usuario registrado exitosamente.")

def prestar_libro():
    id_libro = input("ID del libro a prestar: ")
    if id_libro not in libros:
        print("❌ El libro no existe.")
        return
    libro = libros[id_libro]
    if not libro.disponible:
        print("❌ El libro no está disponible.")
        return
    cedula = input("Cédula del usuario: ")
    if cedula not in usuarios:
        print("❌ Usuario no registrado.")
        return
    libro.disponible = False
    libro.prestado_a = usuarios[cedula].nombre
    print("✅ Préstamo realizado con éxito.")

def devolver_libro():
    id_libro = input("ID del libro a devolver: ")
    if id_libro in libros and not libros[id_libro].disponible:
        libros[id_libro].disponible = True
        libros[id_libro].prestado_a = None
        print("✅ Libro devuelto con éxito.")
    else:
        print("❌ Libro no prestado o no existe.")

def listar_libros():
    if not libros:
        print("No hay libros registrados.")
        return
    for libro in libros.values():
        print(libro)

def menu():
    while True:
        print("\n--- Menú Biblioteca ---")
        print("1. Registrar libro")
        print("2. Registrar usuario")
        print("3. Prestar libro")
        print("4. Devolver libro")
        print("5. Listar libros")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            registrar_libro()
        elif opcion == "2":
            registrar_usuario()
        elif opcion == "3":
            prestar_libro()
        elif opcion == "4":
            devolver_libro()
        elif opcion == "5":
            listar_libros()
        elif opcion == "6":
            break
        else:
            print("❌ Opción inválida.")

if __name__ == "__main__":
    menu()
