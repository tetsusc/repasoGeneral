import os
class Empleado:
    idcontador=0
    def __init__(self, nombre, email, puesto):
        self.id = Empleado.idcontador
        self.nombre = nombre
        os.chdir(os.getcwd()+"/Empleados")

        File= open(nombre + ".txt","w")
        File.write(self.nombre + " Bienvenido")
                
        Empleado.idcontador +=1
        self.email = email
        self.puesto = puesto
        os.chdir("C:/Users/macga/objetos")
    def crearUsuario(self):
        os.chdir(os.getcwd()+"/Empleados")
        File= open(self.nombre + ".txt", "a" )
        File.write(f"\nBienvenido {self.nombre}")
        File.write(f"\nBienvenid {self.nombre}")
        File.write(f"\nBienvenid {self.nombre}")
        os.chdir("C:/Users/macga/objetos")
print(os.getcwd())
if not os.path.exists("Empleados"):
    os.mkdir("Empleados")
Jose = Empleado("Jose", "jose@ejemplo.com", "puesto1")
print(Jose.id)
print(Jose.idcontador)
print(Jose.nombre)
Tetsu = Empleado(email="tetsu_sc@hotmail.com", nombre="Tetsu", puesto="puesto2")
print(Empleado.idcontador)
print(Tetsu.email)
print(Tetsu.id)
print(Tetsu.nombre)
Tetsu.crearUsuario()
class Local(Empleado):
    def __init__(self, nombreLocal, nombre, email, puesto):
        super().__init__(nombre, email, puesto)
        self.nombreLocal = nombreLocal
class Externo():
    def __init__(self, nombreExterno):
        self.nombreExterno = nombreExterno
class Usuario(Local, Externo):
    def __init__(self, nombre, email, puesto, nombreUsuario, contrasena, nombreExterno, nombreLocal):
        super().__init__()
        Externo.__init__(self, nombreExterno)
        self.nombreUsuario = nombreUsuario
        self.contrasena = contrasena