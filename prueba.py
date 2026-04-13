import requests

# Configuración
BASE_URL = "https://mi-api-fastapi-kjgs.onrender.com"

# 1. Probar GET a todos los libros
def prueba_get_todos():
    respuesta = requests.get(f"{BASE_URL}/libros")
    print("=== GET /libros ===")
    print("Status:", respuesta.status_code)
    print("Respuesta:", respuesta.json())
    print()

# 2. Probar GET a un libro que SÍ existe
def prueba_get_exitoso():
    respuesta = requests.get(f"{BASE_URL}/libros/1")
    print("=== GET /libros/1 (existe) ===")
    print("Status:", respuesta.status_code)
    print("Respuesta:", respuesta.json())
    print()

# 3. Probar GET a un libro que NO existe (error 404)
def prueba_error_404():
    respuesta = requests.get(f"{BASE_URL}/libros/99")
    print("=== GET /libros/99 (no existe) ===")
    print("Status:", respuesta.status_code)
    if respuesta.status_code == 404:
        print("Detalle del error:", respuesta.json()["detail"])
    print()

# 4. Probar POST para crear un libro
def prueba_post_crear():
    nuevo_libro = {
        "titulo": "Fahrenheit 451",
        "paginas": 158,
        "autor": "Ray Bradbury"
    }
    respuesta = requests.post(f"{BASE_URL}/libros", json=nuevo_libro)
    print("=== POST /libros ===")
    print("Status:", respuesta.status_code)
    print("Respuesta:", respuesta.json())
    print()

# Ejecutar todas las pruebas
if __name__ == "__main__":
    prueba_get_todos()
    prueba_get_exitoso()
    prueba_error_404()
    prueba_post_crear()
    
    # Verificar que se agregó el nuevo libro
    print("=== Verificando que el nuevo libro existe ===")
    prueba_get_todos()