class Libro:
    def __init__(Self, Titulo_Libro, Autor_Libro, Total_Paginas):
        if Total_Paginas <= 0:
            raise ValueError("El Numero Total De Paginas Debe Ser Mayor Que Cero")
        Self.__Titulo_Libro = Titulo_Libro
        Self.__Autor_Libro = Autor_Libro
        Self.__Total_Paginas = Total_Paginas
        Self.__Pagina_Actual = 1
    # Metodo Para Avanzar Paginas
    def Avanzar_Paginas(Self, Cantidad_Paginas):
        if Self.__Pagina_Actual + Cantidad_Paginas > Self.__Total_Paginas:
            raise ValueError("No Se Puede Superar El Numero Total De Paginas")
        Self.__Pagina_Actual = Self.__Pagina_Actual + Cantidad_Paginas
    # Metodo Para Retroceder Paginas
    def Retroceder_Paginas(Self, Cantidad_Paginas):
        if Self.__Pagina_Actual - Cantidad_Paginas < 1:
            raise ValueError("No Se Puede Retroceder Antes De La Pagina 1")
        Self.__Pagina_Actual = Self.__Pagina_Actual - Cantidad_Paginas
    # Metodo Para Consultar La Pagina Actual
    def Obtener_Pagina_Actual(Self):
        return Self.__Pagina_Actual
    # Metodo Para Obtener La Informacion Completa Del Libro
    def Obtener_Informacion(Self):
        return (
            "Titulo: " + Self.__Titulo_Libro +
            ", Autor: " + Self.__Autor_Libro +
            ", Total De Paginas: " + str(Self.__Total_Paginas) +
            ", Pagina Actual: " + str(Self.__Pagina_Actual)
        )
# Prueba Del Programa
Libro1 = Libro("99 Historias Originales", "Andrés Felipe Mancilla", 99)
print(Libro1.Obtener_Informacion())
Libro1.Avanzar_Paginas(20)
print("Pagina Actual:", Libro1.Obtener_Pagina_Actual())
Libro1.Retroceder_Paginas(10)
print("Pagina Actual:", Libro1.Obtener_Pagina_Actual())