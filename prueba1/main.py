from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Text, Optional
from datetime import datetime
from uuid import uuid4 as uuid

app = FastAPI()

libros = []

def FFecha():
    fecha = datetime.now()
    return fecha.strftime("%d/%m/%Y")

class CLibro(BaseModel):
    id:Optional[str]
    titulo:str
    descripcion:Optional[Text]
    fecha_creado:str = FFecha()


@app.get("/")
def FHome():
    return {"message": "hola"}

@app.get("/obtener_libros")
def FObtenerLibros():
    if not libros:
            res = "No hay libros"
    else:
            res = libros

    return res

@app.get("/obtener_ultimo_libro")
def FObtenerUltimoLibro():
    if not libros:
        res = "No hay libros"
    else:
        res = libros[-1]
    return res

@app.get("/buscar_libro/{libro_id}")
def FBuscarLibro(libro_id:str):
    for x in libros:
        if x['id'] == libro_id:
              return x
    raise HTTPException(status_code=404,detail="No hay libros")
    

@app.post("/guardar_libro")
def FGuardarLibro(libro:CLibro):
    libro.id = str(uuid())
    libros.append(libro.dict())
    return "Exito"

@app.delete("/eliminar_libro/{libro_id}")
def FEliminarLibro(libro_id:str):
     if libros:
            for index,elemento in enumerate(libros):
                 if elemento['id'] == libro_id:
                      libros.pop(index)
                      return "Eliminado"
                 else:
                      return "No existe ese libro"
     raise HTTPException(status_code=404,detail="No hay libross")

     
                