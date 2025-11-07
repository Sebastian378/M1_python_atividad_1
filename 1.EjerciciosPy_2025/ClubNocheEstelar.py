print("Bienvenido a Club Noche Estelar")
Edad = int(input("Ingresa tu edad: "))
documento = input("Tienes documento? (si/no): ").lower()

if Edad >= 18:
  if documento == "si":
    print("Acceso permitido")
  else:
    print("NO puedes ingresar sin documento")
else:
  print("Acceso denegado. Debes ser mayor de edad")