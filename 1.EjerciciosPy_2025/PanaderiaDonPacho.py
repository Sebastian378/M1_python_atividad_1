precioPan = 300
cantidad = int(input("Escribe la cantidad de panes que deseas llevar: "))

if cantidad < 0:
  print(" Cantidad Invalida")
else:
  total = cantidad * precioPan

if cantidad >= 50:
  descuento = 0.20

elif cantidad >= 20:
  descuento = 0.10

else:
  descuento = 0.0

totalConDescuento = total * (1 - descuento)
print("total a pagar: ", "$", totalConDescuento)