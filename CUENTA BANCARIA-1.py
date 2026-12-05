class CuentaBancaria:
    """Clase que representa una cuenta bancaria del mundo real."""

    def __init__(self, titular, numero_cuenta, saldo_inicial=0.0):
        # Atributos (características del objeto)
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial

    # Métodos (acciones que puede realizar el objeto)
    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Depósito exitoso de ${cantidad:.2f}. Nuevo saldo: ${self.saldo:.2f}")
        else:
            print("La cantidad a depositar debe ser mayor a cero.")

    def retirar(self, cantidad):
        if cantidad <= 0:
            print("La cantidad a retirar debe ser mayor a cero.")
        elif cantidad > self.saldo:
            print(f"Fondos insuficientes. Saldo disponible: ${self.saldo:.2f}")
        else:
            self.saldo -= cantidad
            print(f"Retiro exitoso de ${cantidad:.2f}. Saldo restante: ${self.saldo:.2f}")

    def mostrar_informacion(self):
        print(f"--- Estado de Cuenta ---")
        print(f"Titular: {self.titular}")
        print(f"N° Cuenta: {self.numero_cuenta}")
        print(f"Saldo actual: ${self.saldo:.2f}")
        print("-" * 24)


# --- Ejecución del programa (Creación y uso de objetos) ---

# 1. Creamos una instancia (objeto) de la clase CuentaBancaria
mi_cuenta = CuentaBancaria(titular="María Gómez", numero_cuenta="001-458923", saldo_inicial=500.0)

# 2. Interactuamos con el objeto mediante sus métodos
mi_cuenta.mostrar_informacion()
mi_cuenta.depositar(250.50)
mi_cuenta.retirar(100.00)
mi_cuenta.retirar(800.00)  # Intento de retiro mayor al saldo disponible
mi_cuenta.mostrar_informacion()