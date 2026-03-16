class Estudiante:
    def __init__(Self, Nombre_Estudiante, Edad_Estudiante):
        Self.__Nombre_Estudiante = Nombre_Estudiante
        Self.__Edad_Estudiante = Edad_Estudiante
        Self.__Lista_Notas = []
    # Metodo Para Agregar Una Nota
    def Agregar_Nota(Self, Nueva_Nota):
        if Nueva_Nota < 0 or Nueva_Nota > 100:
            raise ValueError("La Nota Debe Estar Entre 0 y 100")
        Self.__Lista_Notas.append(Nueva_Nota)
    # Metodo Para Calcular El Promedio
    def Calcular_Promedio(Self):
        if len(Self.__Lista_Notas) == 0:
            return 0
        Promedio = sum(Self.__Lista_Notas) / len(Self.__Lista_Notas)
        return Promedio
    # Getter Para Consultar El Nombre
    def Obtener_Nombre(Self):
        return Self.__Nombre_Estudiante
    # Getter Para Consultar La Edad
    def Obtener_Edad(Self):
        return Self.__Edad_Estudiante
# Prueba Del Programa
Estudiante1 = Estudiante("Carlos", 20)
print("Nombre:", Estudiante1.Obtener_Nombre())
print("Edad:", Estudiante1.Obtener_Edad())
Estudiante1.Agregar_Nota(80)
Estudiante1.Agregar_Nota(90)
Estudiante1.Agregar_Nota(70)
print("Promedio De Notas:", Estudiante1.Calcular_Promedio())