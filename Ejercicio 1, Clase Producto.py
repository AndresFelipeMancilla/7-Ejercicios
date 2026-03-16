class Producto:
    def __init__(Self, Nombre_Producto, Precio_Producto):
        if Precio_Producto <= 0:
            raise ValueError("El Precio Debe Ser Mayor Que Cero")
        Self.__Nombre_Producto = Nombre_Producto
        Self.__Precio_Producto = Precio_Producto
    # Getter para Consultar el Precio
    def Obtener_Precio(Self):
        return Self.__Precio_Producto
    # Getter para Consultar el Nombre
    def Obtener_Nombre(Self):
        return Self.__Nombre_Producto
    # Setter Para Cambiar el Precio
    def Cambiar_Precio(Self, Nuevo_Precio):
        if Nuevo_Precio <= 0:
            raise ValueError("El Nuevo Precio Debe Ser Mayor Que Cero")
        Self.__Precio_Producto = Nuevo_Precio
    # Metodo Para Aplicar Descuento
    def Aplicar_Descuento(Self, Porcentaje_Descuento):
        if Porcentaje_Descuento < 0 or Porcentaje_Descuento > 100:
            raise ValueError("El Descuento Debe Estar Entre 0 y 100")
        Descuento = Self.__Precio_Producto * (Porcentaje_Descuento / 100)
        Self.__Precio_Producto = Self.__Precio_Producto - Descuento
# Prueba del Programa
Producto1 = Producto("Laptop", 2000)
print("Producto:", Producto1.Obtener_Nombre())
print("Precio Actual:", Producto1.Obtener_Precio())
Producto1.Aplicar_Descuento(10)
print("Precio con Descuento:", Producto1.Obtener_Precio())
Producto1.Cambiar_Precio(1800)
print("Nuevo Precio:", Producto1.Obtener_Precio())