#conectar con una api
#Se importa request para poder preguntarle datos a un endpoint
import requests


url = 'https://jsonplaceholder.typicode.com/users'

respuesta = requests.get(url) #El resultado se carga en una variable respuesta

#la variable respuesta tendra la funcion para comprobar si es 200 el llamado
if respuesta.status_code == 200:
  usuarios = respuesta.json() #Debo convertir a json el resultado

  for u in usuarios: #Con for u puedo cargar el resultado del json y recorrerlo
    print(f"{u['name']}-{u['email']}")

else:
  print('No se pudo conectar con la api')

