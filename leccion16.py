#Estructura de datos

#listas

frutas = ["manzana","pera","banana"]

print(frutas[0]) #manzana
print(frutas[-1]) #banana

#Reemplazo el primer contenido, el que ocupa el indicie 0 de los 3 elementos
frutas[0] = "Kiwi"

print(frutas)

#agregar

frutas.append("uva")

print(frutas)

#remover por valor

frutas.remove("banana")

print(frutas)

#remover por indice 

frutas.pop(1)

print(frutas)

