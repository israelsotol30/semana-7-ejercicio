class Producto:
    
    def __init__(self):
        self.marca =""
        self.precio = 0.0
    def mostrar_informacion(self):
        saludo= "Hola, soy un producto."
        print(saludo)
        print(f"Marca: {self.marca}")
        print(f"Precio: {self.precio}")

producto1 = Producto()
producto1.marca = "Adidas"
producto1.precio = 79.99
producto1.mostrar_informacion()

#def __init__(self, mi_marca="", mi_precio=0.0):
        #self.marca =mi_marca
        #self.precio = mi_precio
#producto1 = Producto("Nike", 99.99)
#producto1.mostrar_informacion()