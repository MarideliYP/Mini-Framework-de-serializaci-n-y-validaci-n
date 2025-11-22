# Importamos las reglas de validación que definimos en nuestro framework
from framework import NoVacio, Rango

class Usuario:
    """Una clase simple para demostrar el serializador."""
    def __init__(self, id, nombre, email):
        self.id = id
        self.nombre = nombre
        self.email = email
        self._api_key_secreta = "ESTO NO DEBERIA APARECER EN EL JSON"

    def __repr__(self):
        return f"Usuario(id={self.id}, nombre='{self.nombre}')"

class Producto:
    """
    Una clase para demostrar el validador.
    El diccionario `_validators` actúa como nuestras "anotaciones".
    """
    _validators = {
        'nombre': NoVacio(),
        'stock': Rango(min_val=0, max_val=100)
    }

    def __init__(self, nombre, stock):
        self.nombre = nombre
        self.stock = stock

    def __repr__(self):
        return f"Producto(nombre='{self.nombre}', stock={self.stock})"