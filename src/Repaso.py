"""nombre = input("Escribe tu nombre ")
largo = len(nombre)
print(f"La primera letra de tu nombre es:  {nombre[int(largo/2)]}")
archivo = open(nombre + ".txt","w")
archivo.write(nombre[int(largo/2)])
"""
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        archivo = open(nombre + ".txt","w")
    def calcularNacimiento(self):
        fechaNac = 2025 - self.edad
        archivo = open(self.nombre + ".txt","a")
        archivo.write("\n"+str(fechaNac))
persona1 = Persona("Tetsu", 32)
persona1.calcularNacimiento()