import requests
from utils.helpers import logger


URL = 'https://jsonplaceholder.typicode.com/users'

def obtener_usuarios():
    logger.info("Enviando GET para obtener el usuario 1")
    return requests.get(f"{URL}/1")



def crear_usuarios():
    datos = {
        "name": "Justo",
        "username": "Vigilante",
        "email": "JustoVigilante@gmail.com"
    }
    logger.info("Enviando POST para crear un usuario")
    respuesta = requests.post(URL,json=datos)
    return respuesta


def eliminar_usuario():
    logger.info("Enviando DELETE para eliminar el usuario 1")
    return requests.delete(f"{URL}/1")
