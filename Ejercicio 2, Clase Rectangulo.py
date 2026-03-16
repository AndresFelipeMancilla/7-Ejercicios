class Rectangulo:
    def __init__(Self, Largo_Rectangulo, Ancho_Rectangulo):
        if Largo_Rectangulo <= 0 or Ancho_Rectangulo <= 0:
            raise ValueError("El Largo y el Ancho Deben Ser Mayores Que Cero")
        Self.__Largo_Rectangulo = Largo_Rectangulo
        Self.__Ancho_Rectangulo = Ancho_Rectangulo
    # Metodo Para Cambiar Las Dimensiones
    def Cambiar_Dimensiones(Self, Nuevo_Largo, Nuevo_Ancho):
        if Nuevo_Largo <= 0 or Nuevo_Ancho <= 0:
            raise ValueError("Las Dimensiones Deben Ser Mayores Que Cero")
        Self.__Largo_Rectangulo = Nuevo_Largo
        Self.__Ancho_Rectangulo = Nuevo_Ancho
    # Metodo Para Calcular El Area
    def Calcular_Area(Self):
        Area = Self.__Largo_Rectangulo * Self.__Ancho_Rectangulo
        return Area
    # Metodo Para Calcular El Perimetro
    def Calcular_Perimetro(Self):
        Perimetro = 2 * (Self.__Largo_Rectangulo + Self.__Ancho_Rectangulo)
        return Perimetro
    # Metodo Para Consultar Las Dimensiones
    def Obtener_Dimensiones(Self):
        return Self.__Largo_Rectangulo, Self.__Ancho_Rectangulo
# Prueba Del Programa
Rectangulo1 = Rectangulo(10, 5)
print("Dimensiones Actuales:", Rectangulo1.Obtener_Dimensiones())
print("Area:", Rectangulo1.Calcular_Area())
print("Perimetro:", Rectangulo1.Calcular_Perimetro())
Rectangulo1.Cambiar_Dimensiones(8, 4)
print("Nuevas Dimensiones:", Rectangulo1.Obtener_Dimensiones())
print("Nueva Area:", Rectangulo1.Calcular_Area())
print("Nuevo Perimetro:", Rectangulo1.Calcular_Perimetro())