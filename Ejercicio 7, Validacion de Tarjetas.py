class TarjetaCredito:
    def __init__(Self, Numero_Tarjeta):
        Self.__Numero_Tarjeta = Numero_Tarjeta
    # Getter Para Consultar El Numero De Tarjeta
    def Obtener_Numero(Self):
        return Self.__Numero_Tarjeta
    # Metodo Estatico Para Validar La Tarjeta
    @staticmethod
    def Validar_Tarjeta(Numero):
        Digitos = [int(Digito) for Digito in str(Numero)]
        Digitos.reverse()
        Suma_Total = 0
        for Posicion in range(len(Digitos)):
            Digito = Digitos[Posicion]
            if Posicion % 2 == 1:
                Digito = Digito * 2
                if Digito > 9:
                    Digito = Digito - 9
            Suma_Total = Suma_Total + Digito
        if Suma_Total % 10 == 0:
            return True
        else:
            return False
# Prueba Del Programa
Tarjeta1 = TarjetaCredito(4532015112830366)
print("Numero de Tarjeta:", Tarjeta1.Obtener_Numero())
if TarjetaCredito.Validar_Tarjeta(Tarjeta1.Obtener_Numero()):
    print("La Tarjeta es Valida")
else:
    print("La Tarjeta no es Valida")