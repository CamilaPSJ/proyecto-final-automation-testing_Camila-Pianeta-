import logging
import pathlib

#Registro cronologico de todo lo hecho en mis test
#esto es para que si esa carpeta no existe la cree:
carpeta_logs = pathlib.Path('logs') # en logs(carpeta) se van a guardar mis archivos
carpeta_logs.mkdir(exist_ok=True)

#config global
logging.basicConfig(
    filename=carpeta_logs / 'Tests.log', #nombre del archivo log
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(name)s - %(message)s',
    datefmt='%H:%M:%S',
    force=True
)

#logger que usaran los tests:
logger = logging.getLogger('Proyecto QA')