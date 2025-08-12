#Debo retornar el valor de una funcion para usar afuera
opcion = 0

while opcion == 0:
  def saludoInicial(nombre, nota):
    print(f"Hola {nombre} ")
    print(f"Tu nota es {nota}")
    return nota

  nombre = input("Ingrese su nombre")
  nota = int(input("Ingrese la nota de su examen"))
  notaObtenida = saludoInicial(nombre,nota)

  if notaObtenida > 90:
    print("Ha pasado la materia de manera satisfactoria")
  else:
    print("No paso la materia")

  opcion = int(input("Ingrese 0 si desea controlar si el alumno paso de grado"))

print('Gracias por utilizar nuestro sistema')

