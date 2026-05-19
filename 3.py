# ejercicio tres teres ters BIMBIMBAMBAM
#Crea una clase abstracta Figura con un método abstracto 
#calcular_area(). Luego, implementa dos clases concretas, 
#Circulo y Rectangulo, que calculen el área según su propia lógica.

from abc import ABC, abstractmethod
import math

class Figura(ABC):
    @abstractmethod
    def calcular_area(self):
        pass

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio
    def calcular_area(self):
        return math.pi * (self.radio ** 2)

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def calcular_area(self):
        return self.base * self.altura

circulo = Circulo(5)
rectangulo = Rectangulo(6, 7)
print(f"Área del círculo: {circulo.calcular_area()}")
print(f"Área del rectángulo: {rectangulo.calcular_area()}")