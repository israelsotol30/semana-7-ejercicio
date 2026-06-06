class Producto :
    def __init__(self, nombre="", precio=0.00,stock=0):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    def mostrar_informacion(self):
        print("Hola, este es el producto que estabas buscando: ")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: {self.precio}")
        print(f"Stock: {self.stock}")

producto1= Producto("Procesador, Intel Core i7", 299.99, 10)
producto1.mostrar_informacion()
producto2= Producto("Tarjeta gráfica, NVIDIA GeForce RTX 3080", 699.99, 5)
producto2.mostrar_informacion()
producto3= Producto("Monitor, LG UltraFine 4K", 499.99, 3)
producto3.mostrar_informacion()