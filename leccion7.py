#Combinar datos de entrada con condicionales
nombre = input('Ingresar el nombre :')
edad = int(input('Ingresar la edad :'))

#Ingresar calificacion
calificacion = int(input('Ingresar el puntaje del estudiante:'))

#Comparar para ver si paso o no en la materia
print(f"El estudiante {nombre} con {edad}:")
if calificacion > 70:
  print('Paso con muy buena nota')
elif calificacion > 50 and calificacion < 70:
  print('Paso con una nota bastante arriesgada')
else:
  print('No paso la materia')
