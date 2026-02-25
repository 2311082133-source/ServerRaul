# models.py

class Piloto:
    def __init__(self, nombre, edad, equipo, categoria):
        self.nombre = nombre
        self.edad = int(edad)
        self.equipo = equipo
        self.categoria = categoria

class Vehiculo:
    def __init__(self, modelo, numero, tipo, estado):
        self.modelo = modelo
        self.numero = numero
        self.tipo = tipo
        self.estado = estado

class Carrera:
    def __init__(self, nombre, fecha, lugar, estado="Pendiente"):
        self.nombre = nombre
        self.fecha = fecha
        self.lugar = lugar 
        self.estado = estado 

class Autodromo:
    def __init__(self, nombre, estado):
        self.nombre = nombre
        self.estado = estado
