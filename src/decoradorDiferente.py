from functools import wraps
def saludar(fun):
    print("Bienvenido a mi sistema")
    @wraps(fun)
    def pepe(*args):
        fun(*args)
    return pepe
@saludar
def guardandoUsuario(nombre):
    print(f"Guardando {nombre}")
guardandoUsuario("Tetsu")
