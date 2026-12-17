
# TAREA SEMANA 3
# PROGRAMACION TRADICIONAL
# Sistema de gestion de mascotas

# Funcion para registrar los datos de la mascota
def registrar_mascota():
    print("===== REGISTRO DE MASCOTA =====")

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")

    return nombre, especie, edad


# Funcion para mostrar la informacion registrada
def mostrar_mascota(nombre, especie, edad):
    print("\n===== INFORMACION DE LA MASCOTA =====")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Programa principal
mascota_nombre, mascota_especie, mascota_edad = registrar_mascota()

mostrar_mascota(mascota_nombre, mascota_especie, mascota_edad)
