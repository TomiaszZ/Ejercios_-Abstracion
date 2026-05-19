'''
# Sistema de Notificaciones
Define una clase abstracta Notificacion con un método abstracto enviar(). 
Crea dos clases concretas, Email y SMS, que implementen el método enviar() de manera diferente.

'''
from abc import ABC, abstractmethod

class Notificacion(ABC):
    @abstractmethod
    def enviar(self, mensaje):
        pass

class Email(Notificacion):
    def __init__(self, correo_destino):
        self.correo_destino = correo_destino

    def enviar(self, mensaje):
        return f"Enviando Email {self.correo_destino} : '{mensaje}'"

class SMS(Notificacion):
    def __init__(self, numero_celular):
        self.numero_celular = numero_celular

    def enviar(self, mensaje):
        return f"Enviando SMS {self.numero_celular}: '{mensaje}'"