import pytest
import requests
from metodos_http import obtener_usuarios, crear_usuarios, eliminar_usuario
from utils.helpers import logger

URL = "https://jsonplaceholder.typicode.com/users"

def test_API_obtener_usuarios():

    respuesta = obtener_usuarios()
    logger.info("Status code recibido: %s", respuesta.status_code)
    
    assert respuesta.status_code == 200

    datos = respuesta.json()
    print(type(datos)) #esto es para mostrar que tipo de datos son

    assert isinstance(datos,dict)
    assert "id" in datos
    assert "name" in datos
    assert "username" in datos
    assert "email" in datos
    assert datos["id"] == 1
    logger.info("Usuario obtenido correctamente")



def test_API_crear_usuarios():
    respuesta = crear_usuarios()
    logger.info("Status code recibido: %s", respuesta.status_code)

    assert respuesta.status_code == 201
    
    datos = respuesta.json()
    assert datos ["name"] == "Justo"
    assert datos ["username"] == "Vigilante"
    assert datos ["email"] == "JustoVigilante@gmail.com"
    assert "id" in datos 
    logger.info("Usuario creado correctamente")


def test_API_eliminar_usuario():
    respuesta = eliminar_usuario()

    logger.info("Status code recibido: %s", respuesta.status_code)
    assert respuesta.status_code == 200

    datos = respuesta.json()
    assert datos == {}
    logger.info("Usuario eliminado correctamente")
