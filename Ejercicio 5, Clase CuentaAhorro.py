class CuentaBancaria:
    def __init__(Self, Titular_Cuenta, Saldo_Inicial):
        Self.__Titular_Cuenta = Titular_Cuenta
        Self.__Saldo_Cuenta = Saldo_Inicial
    # Metodo Para Depositar Dinero
    def Depositar_Dinero(Self, Monto_Deposito):
        Self.__Saldo_Cuenta = Self.__Saldo_Cuenta + Monto_Deposito
    # Metodo Para Retirar Dinero
    def Retirar_Dinero(Self, Monto_Retiro):
        if Monto_Retiro > Self.__Saldo_Cuenta:
            raise ValueError("Saldo Insuficiente")
        Self.__Saldo_Cuenta = Self.__Saldo_Cuenta - Monto_Retiro
    # Getter Para Consultar Saldo
    def Consultar_Saldo(Self):
        return Self.__Saldo_Cuenta
    # Getter Para Consultar Titular
    def Consultar_Titular(Self):
        return Self.__Titular_Cuenta
class CuentaAhorro(CuentaBancaria):
    def __init__(Self, Titular_Cuenta, Saldo_Inicial, Porcentaje_Interes):
        super().__init__(Titular_Cuenta, Saldo_Inicial)
        Self.__Porcentaje_Interes = Porcentaje_Interes
    # Metodo Para Aplicar Interes al Saldo
    def Aplicar_Interes(Self):
        Saldo_Actual = Self.Consultar_Saldo()
        Interes = Saldo_Actual * (Self.__Porcentaje_Interes / 100)
        Self.Depositar_Dinero(Interes)
    # Metodo Para Consultar el Interes
    def Consultar_Interes(Self):
        return Self.__Porcentaje_Interes
# Prueba del Programa
Cuenta1 = CuentaAhorro("Juan", 1000, 5)
print("Titular:", Cuenta1.Consultar_Titular())
print("Saldo Inicial:", Cuenta1.Consultar_Saldo())
print("Interes:", Cuenta1.Consultar_Interes(), "%")
Cuenta1.Aplicar_Interes()
print("Saldo Despues de Aplicar Interes:", Cuenta1.Consultar_Saldo())