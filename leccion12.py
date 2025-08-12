#salir de un menu con el procedimiento do while
mensajeSalidaDelSistema = 'Ha salido del sistema con éxito'
opcion = 1
while opcion != 0:
  print('Seguimos dentro del sistema')  
  opcion = int(input('Presione 0(cero)si desea salir del sistema'))
  
print(mensajeSalidaDelSistema.upper())
