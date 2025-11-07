MenuDelDia = 12000
bebida = 3000
pregunta = input("quieres bebida si/no: ").lower()

if pregunta == "si":
  subtotal = MenuDelDia + bebida
elif pregunta == "no":
  subtotal = MenuDelDia
else:
  print("Respuesta no valida. Escribe si o no.")
  subtotal = 0

if subtotal > 0:
  iva = subtotal * 0.08
  total = subtotal + iva
  print("Subtotal: $", subtotal)
  print("IVA (8%): $", iva)
  print("Total a pagar: $", total)