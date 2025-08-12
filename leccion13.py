#Ahora entramos con funciones
def saludo():
  print("Bienvenido al curso de python")


saludo()

#Funcion con parametro
def saludo(nombre):
  print(f"Hola {nombre.upper()} bienvenido al curso de python")


saludo("Jorge")

#Funciones con varios parametros

def calculaSuma(a, b):
  print('La suma de ambos numeros es:',a+b)

calculaSuma(5,6)

