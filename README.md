# Pre-Entrega QA Automation#
*Pre-entrega: QA Automation*
*Alumno: Camila Pianeta*
*E-mail: camilasanjunapianeta@gmail.com*

## Propósito del proyecto
Realizar pruebas automatizadas sobre el sitio web SauceDemo para verificar su funcionamiento segun las consignas e instrucciones dadas.

## Tecnologías utilizadas
- Python
- Selenium
- pytest
- WebDriver Manager
- pytest-html

## INSTALACION DE DEPENDECIAS:
*Ejecutar el siguiente comando desde la carpeta del proyecto:*
py -m pip install selenium pytest webdriver-manager pytest-html


## EJECUCION DE PRUEBAS:
*Para ejecutar todas las pruebas:*
py -m pytest tests/ -v

*Para ejecutar las pruebas y generar el reporte HTML:*
py -m pytest tests/ -v --html=reports/reporte.html --self-contained-html