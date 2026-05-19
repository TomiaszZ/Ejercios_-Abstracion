'''
# Empleados
Crea una clase abstracta Empleado con un método abstracto calcular_sueldo(). 
Luego, implementa dos clases concretas, EmpleadoPorHora y EmpleadoFijo, que 
calculen el sueldo de manera diferente.

'''
from abc import ABC, abstractmethod

class Empleado(ABC):
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def calcular_sueldo(self):
        pass

class EmpleadoPorHora(Empleado):
    def __init__(self, nombre, horas_trabajadas, pago_por_hora):
        super().__init__(nombre)
        self.horas_trabajadas = horas_trabajadas
        self.pago_por_hora = pago_por_hora

    def calcular_sueldo(self):
        return self.horas_trabajadas * self.pago_por_hora

class EmpleadoFijo(Empleado):
    def __init__(self, nombre, salario_mensual):
        super().__init__(nombre)
        self.salario_mensual = salario_mensual

    def calcular_sueldo(self):
        return self.salario_mensual