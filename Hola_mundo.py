class Saludo:
    def __init__(self, nombre):  # Método constructor
        self.nombre = nombre

    def saludar(self):  # Método para saludar
        print(f"Hola {self.nombre}, bienvenido al mundo de Python!")


persona = Saludo("Juan")  # Crear objeto de la clase
persona.saludar()  # Ejecutar método
