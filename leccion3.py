print('===CONDICIONALES')

nonmbre = input('Ingrese el nombre?')

edad = int(input('Ingrese su edad?'))

if edad < 0 :
  print('Edad no puede ser menor a cero')
elif edad < 23:
  print('Habilitado para manejar')
elif edad > 50: 
  print('Ya no esta habilitado para manejar')


print('\nGracias por consultar ')