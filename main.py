from models import Usuario, Producto
from framework import serialize, validate_object

def demo_serializador():
    """Prueba la funcionalidad del serializador JSON."""
    print("### DEMOSTRACIÓN DEL MINI-SERIALIZADOR JSON ###")
    
    # 1. Creamos una instancia de Usuario
    mi_usuario = Usuario(id=123, nombre="Carlos Ruiz", email="c.ruiz@example.com")
    print(f"Objeto original: {mi_usuario}")
    
    # 2. Serializamos el objeto a JSON
    json_resultado = serialize(mi_usuario)
    
    # 3. Imprimimos el resultado
    print("Resultado JSON serializado (solo atributos públicos):")
    print(json_resultado)
    print("\n" + "="*50 + "\n")

def demo_validador():
    """Prueba la funcionalidad del validador de objetos."""
    print("### DEMOSTRACIÓN DEL MINI-VALIDADOR ###")

    # Caso 1: Un objeto que cumple todas las reglas
    producto_valido = Producto(nombre="Laptop Gamer", stock=25)
    print(f"Probando objeto válido: {producto_valido}")
    es_valido = validate_object(producto_valido)
    print(f"Resultado de la validación: {'Válido' if es_valido else 'Inválido'}\n")

    # Caso 2: Un objeto con un nombre vacío (debería fallar)
    producto_invalido_1 = Producto(nombre="   ", stock=10)
    print(f"Probando objeto con nombre vacío: {producto_invalido_1}")
    es_valido = validate_object(producto_invalido_1)
    print(f"Resultado de la validación: {'Válido' if es_valido else 'Inválido'}\n")

    # Caso 3: Un objeto con stock fuera de rango (debería fallar)
    producto_invalido_2 = Producto(nombre="Monitor 4K", stock=150)
    print(f"Probando objeto con stock fuera de rango: {producto_invalido_2}")
    es_valido = validate_object(producto_invalido_2)
    print(f"Resultado de la validación: {'Válido' if es_valido else 'Inválido'}\n")

if __name__ == "__main__":
    demo_serializador()
    demo_validador()