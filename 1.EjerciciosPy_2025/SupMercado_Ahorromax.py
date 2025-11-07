PrecioProducto = 2000
unidades = int(input("Ingrese la cantidad de productos:"))

if unidades < 0:
    print("Error; No se permiten numero negativos ")

else:
    subtotal = unidades * PrecioProducto
if unidades >= 30:
    descuento = 0.15
elif unidades >= 10:
    descuento = 0.5
else:
    descuento = 0

total_con_descuento = subtotal - (subtotal * descuento)
#Agrega envio si si aplica
if total_con_descuento < 50.000:
    total_con_descuento += 5.000
    print("Se agrego +5.000 por el envio")

#Resultados
print("subtotal: $", subtotal)
print("Descuento aplicado:", descuento * 100, "%")
print("Total final a pagar: $", total_con_descuento)

    
  #PENDIENTES ALGUNAS COSITAS

  