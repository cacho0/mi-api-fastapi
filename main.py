from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

@app.get("/")
def raiz():
    return {"mensaje": "API de libros funcionando correctamente", 
            "endpoints_disponibles": ["/libros", "/libros/{id}"]}

# Base de datos simulada
libros_db = {
    1: "El Quijote",
    2: "Cien años de soledad",
    3: "1984"
}

# Modelos Pydantic
class LibroEntrada(BaseModel):
    titulo: str = Field(min_length=1, max_length=100)
    paginas: int = Field(ge=1, le=5000)
    autor: str | None = None

class LibroRespuesta(BaseModel):
    id: int = Field(ge=0)
    titulo: str
    autor: str | None = None


# GET - Todos los libros
@app.get("/libros")
def obtener_todos():
    return {"libros": libros_db}

# GET - Un libro por ID
@app.get("/libros/{id_libro}")
def obtener_libro(id_libro: int):
    if id_libro not in libros_db:
        raise HTTPException(
            status_code=404,
            detail={
                "id": id_libro,
                "mensaje": "Libro no encontrado",
                "ids_disponibles": list(libros_db.keys())
            }
        )
    return {"id": id_libro, "titulo": libros_db[id_libro]}

# POST - Crear libro
@app.post("/libros", response_model=LibroRespuesta, status_code=201)
def crear_libro(libro: LibroEntrada):
    nuevo_id = max(libros_db.keys()) + 1
    libros_db[nuevo_id] = libro.titulo
    return LibroRespuesta(id=nuevo_id, titulo=libro.titulo, autor=libro.autor)