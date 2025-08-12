class Persona:
  #cada clase si o si debe tener un constructor
  #El constructor se compone de todas las variables que se usara para la funcion o funciones de la clase
  def __init__(self, nombre, edad):
    self.nombre = nombre
    self.edad = edad

  #Como ya recibi los valores en el constructor, y los cargue en el self, son esos valores los que usare para mi funcion
  def saludar(self): 
    print(f"Hola {self.nombre} , tienes {self.edad} años")


#crea el objeto
#abajo instancio la clase con persona1 = Persona(nombre, edad)
persona1 = Persona("Jorge", 30)

#Luego simplemente llamo la entidad
persona1.saludar()

#Atributos modificables

persona1.edad = 31 

persona1.saludar()


#Herencia 
#Llama al constructor de persona

class Estudiante(Persona):
  def __init__(self, nombre, edad,carrera):
    super().__init__(nombre, edad)
    self.carrera = carrera

  def estudiar(self):
    print(f" El estudiante {self.nombre} , de {self.edad} de edad, esta estudian {self.carrera}")



#instanciar

info = Estudiante("Jorge",34, "Lcik")

info.estudiar()


#Encapsulamiento
#el campo saldo se vuelve privado anteponiendo dos guines bajos seguidos a la variable 
class CuentaBancaria:
  def __init__(self,titular, saldo):
    self.titular = titular
    self.__saldo = saldo

  def depositar(self, monto):
    self.__saldo += monto     

  def mostrar_saldo(self):
    print(f"Saldo actual:{self.__saldo}")


cuenta = CuentaBancaria("Jorge",10000)

cuenta.depositar(500)

cuenta.mostrar_saldo()






