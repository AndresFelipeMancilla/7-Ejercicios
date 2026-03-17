class Empleado:
    Total_Empleados = 0
    def __init__(Self, Nombre_Empleado, Salario_Empleado):
        Self.__Nombre_Empleado = Nombre_Empleado
        Self.__Salario_Empleado = Salario_Empleado
        Empleado.Total_Empleados = Empleado.Total_Empleados + 1
    # Metodo Para Consultar Nombre
    def Obtener_Nombre(Self):
        return Self.__Nombre_Empleado
    # Metodo Para Consultar Salario
    def Obtener_Salario(Self):
        return Self.__Salario_Empleado
    # Metodo de Clase Para Consultar Cantidad de Empleados
    @classmethod
    def Cantidad_Empleados(Clase):
        return Clase.Total_Empleados
# Prueba del Programa
Empleado1 = Empleado("Carlos", 2000)
Empleado2 = Empleado("Maria", 2500)
Empleado3 = Empleado("Luis", 2200)
print("Empleado:", Empleado1.Obtener_Nombre())
print("Salario:", Empleado1.Obtener_Salario())
print("Total de Empleados:", Empleado.Cantidad_Empleados())