
sabores = {
  1 : ("chocolate", 4000),
  2 : ("vainilla", 3500)
}

sabor = int(input("Elige el sabor de helado (1:chocolate/2:vainilla):"))
if sabor not in sabores:
  print("Sabor no disponible")
else:
  nombre_sabor, precio = sabores[sabor]
  print(f"Elegiste {nombre_sabor}. Precio base: ${precio}")


topping = input("¿Quieres topping? (si/no): ").lower()
if topping == "si":
  total = precio + 1000
else:
  total = precio
print(f"total a pagar: ${total}")