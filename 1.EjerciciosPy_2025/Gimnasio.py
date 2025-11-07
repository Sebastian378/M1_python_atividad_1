print("Veamos que tanta disciplina tienes")
dias_Entrenados = int(input("Escribe los dias que entrenaste: "))

if dias_Entrenados < 0:
  print("Texto Invalido")
elif dias_Entrenados <= 1:
  print("no aflojes, tu puedes mejorar")
elif dias_Entrenados <= 3:
  print("Bien, pero puedes dar más")
elif dias_Entrenados >= 4:
  print("Excelente disciplina +1 punto") 
else:
  print("Error")