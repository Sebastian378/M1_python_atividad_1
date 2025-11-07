Libro = 25.000
Estudiante = input("Eres estudiante o no?(si/no): ").lower()

if Estudiante == "si":
  Libro *= 0.85

cupon = input("¿Tienes cupon? (Escribe el codigo del cupon):")
if cupon == "LIBRO10":
  Libro *= 0.90
print(f"El precio final del libro es: ${Libro:.0f}")