print("Bienvenido al cine de medellin")
print("Dependiendo de tu edad será el valor de tu boleta ;)")
edad = int(input("Escribe tu edad: "))

if edad < 0:
  print("Edad Invalida")
elif edad < 5:
  print("Tu boleta es gratis")
elif edad <= 11:
  print("tu boleta vale 5.000")
elif edad <= 59:
  print("Tu boleta vale 8.000 ")
else:
  print("El precio de tu boleta es de 4.000")
