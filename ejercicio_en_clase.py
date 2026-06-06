class Contacto:
    def __init__(self, nombre="", telefono="",correo=""):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
    
    def mostrar_informacion(self):
        print("Hola, soy un contacto.")
        print(f"Nombre: {self.nombre}")
        print(f"Teléfono: {self.telefono}")
        print(f"Correo: {self.correo}")

contacto1 = Contacto("Israel", "0983857856", "israelsoto14@gmail.com")
contacto1.mostrar_informacion()
contacto2 = Contacto("Maria", "0921588669", "mariaisabel125@gmail.com")
contacto2.mostrar_informacion()