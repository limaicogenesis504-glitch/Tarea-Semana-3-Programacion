
# TAREA SEMANA 3
# PROGRAMA PRINCIPAL - POO

# Importamos la clase Mascota
from mascota import Mascota

# Creamos el primer objeto
mascota1 = Mascota("Max", "Perro", 3)

# Creamos el segundo objeto
mascota2 = Mascota("Michi", "Gato", 2)

# Mostramos la informacion de la primera mascota
print("===== PRIMERA MASCOTA =====")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print()

# Mostramos la informacion de la segunda mascota
print("===== SEGUNDA MASCOTA =====")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
