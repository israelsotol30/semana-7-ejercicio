class Persona :
    def __init__(self):
        self.nombre = "maria"
        self.edad = 0

    def saludar(self):
        print("Hola, soy una persona.")
persona1 = Persona()
persona1.nombre = "Juan"
persona1.edad = 30

print(persona1.nombre)
print(persona1.edad)
persona1.saludar()

persona2 = Persona()
print(persona2.nombre)
persona2.saludar()

