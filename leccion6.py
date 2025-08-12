#Combinar entrada de datos con condicionales

nombre = input('Ingresa tu nombre :')
edad = int(input('Ingresa tu edad :'))

if edad > 18:
  print(f"{nombre}tiene {edad} y es mayor de edad")
else:
  print(f"{nombre} tiene {edad} y es menor de edad")
