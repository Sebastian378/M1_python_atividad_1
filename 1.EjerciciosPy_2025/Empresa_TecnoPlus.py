Prueba_Tecnica = float(input("Escribe tu nota de la prueba tecnica (0.0 - 5.0): "))
Prueba_Logica = float(input("Escribe tu nota de la prueba logica (0.0 - 5.0): "))

if 0.0 <= Prueba_Tecnica <= 5.0 and 0.0 <= Prueba_Logica <= 5.0:
    #calcular la nota final
    nota_final = (Prueba_Tecnica * 0.7) + (Prueba_Logica * 0.3)
    print("nota final: ", round(nota_final, 2))

#Evaluamos el resultado
if nota_final > 3:
    print("resultado : Aprobado")
elif 2 < nota_final <= 3:
    print("Resultado : Revision")
else:
    print("Reprobaste")
