import json

# ======================================================
# PARTE 1: MINI-SERIALIZADOR JSON
# ======================================================

def serialize(obj):
    """
    Toma un objeto y devuelve una cadena JSON con sus atributos públicos.
    Los atributos "públicos" son aquellos que no comienzan con '_'.
    """
    public_attrs = {}
    for key, value in vars(obj).items():
        if not key.startswith('_'):
            public_attrs[key] = value
    
    # Usamos indent=4 para que la salida JSON sea legible
    return json.dumps(public_attrs, indent=4)


# ======================================================
# PARTE 2: MINI-VALIDADOR
# ======================================================

class NoVacio:
    """Regla de validación: asegura que el valor no es nulo ni una cadena vacía."""
    def validate(self, value, attr_name):
        if not value or str(value).strip() == "":
            raise ValueError(f"El atributo '{attr_name}' no puede estar vacío.")

class Rango:
    """Regla de validación: asegura que el valor numérico está en un rango."""
    def __init__(self, min_val=None, max_val=None):
        self.min_val = min_val
        self.max_val = max_val

    def validate(self, value, attr_name):
        if not isinstance(value, (int, float)):
            raise TypeError(f"El atributo '{attr_name}' debe ser un número para usar Rango.")
        if self.min_val is not None and value < self.min_val:
            raise ValueError(f"El valor de '{attr_name}' ({value}) debe ser >= {self.min_val}.")
        if self.max_val is not None and value > self.max_val:
            raise ValueError(f"El valor de '{attr_name}' ({value}) debe ser <= {self.max_val}.")

def validate_object(obj):
    """
    Función principal que usa reflexión para encontrar y aplicar las reglas
    de validación definidas en el diccionario `_validators` de una clase.
    """
    class_of_obj = obj.__class__
    # getattr busca el atributo '_validators'; si no existe, devuelve un diccionario vacío {}
    validators = getattr(class_of_obj, '_validators', {})

    print(f"--- Validando objeto de tipo {class_of_obj.__name__} ---")
    
    all_validations_passed = True
    for attr_name, validator_rule in validators.items():
        try:
            # Obtiene el valor del atributo del objeto instancia
            value = getattr(obj, attr_name)
            # Ejecuta la validación
            validator_rule.validate(value, attr_name)
            print(f"  [OK] '{attr_name}': Valor '{value}' es válido.")
        except (ValueError, TypeError) as e:
            # Si la validación falla, imprime el error
            print(f"  [ERROR] '{attr_name}': {e}")
            all_validations_passed = False
            
    return all_validations_passed