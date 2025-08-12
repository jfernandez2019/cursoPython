#Escribir un documento
# modo = "w" = escribir (sobreescribe si existe)
# with es una buena practica por que cierra el archivo automaticamente
with open("datos.txt","w",encoding="utf-8") as archivo:
  archivo.write("Primer archivo registrado utilizando with open")
  archivo.write("with open(nombre.txt,w = accion write,encoding=utf-8) as archivo:")

# el modo de accion a es para agregar contenido sin sobre escribir

with open("datos.txt","a",encoding="utf-8") as archivo:
  archivo.write("Esta linea se agrega al final de las primeras funciones")

