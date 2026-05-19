from abc import ABC, abstractmethod

class Pago(ABC):
    @abstractmethod
    def procesar_pago(self, monto):
        print("Quiero queque")
        pass
    
class TarjetaCredito(Pago):
    def __init__(self, email):
        self.email = email
        
    def procesar_pago(self, monto):
        return f"Pago de tarjeta en proceso para {self.email}, de ${monto}"

class PayPal(Pago):
    def __init__(self, email):
        self.email = email
        
    def procesar_pago(self, monto):
        return f"Pago de PayPal proceso para {self.email}, de ${monto}"

pago_tarjeta = TarjetaCredito("juan.perez@email.com")
pago_paypal = PayPal("maria.lopez@email.com")

print(pago_tarjeta.procesar_pago(1500))
print(pago_paypal.procesar_pago(2500))