horas = int(input("Ingrese las horas que tuvo su vehiculo parqueado: "))
if horas < 0:
  print("Datos no validos")
else:
  Tarifa_hora = 2.000
  Multa_fija = 5.000
  total = (horas * Tarifa_hora) + Multa_fija
  print("El valor total a pagar es: ", total)