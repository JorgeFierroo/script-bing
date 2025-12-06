# Automatización de Búsquedas en Bing

Script en Python para automatizar búsquedas aleatorias en el navegador Bing usando Selenium.

## Requisitos

- Python 3.7 o superior
- Google Chrome instalado
- ChromeDriver (se descarga automáticamente con Selenium 4.6+)

## Instalación

1. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

Ejecuta el script:
```bash
python bing_search_automation.py
```

El script te preguntará cuántas búsquedas quieres realizar y luego ejecutará búsquedas aleatorias de una lista predefinida.

## Características

- Búsquedas aleatorias de términos variados
- Simula comportamiento humano con pausas aleatorias
- Escritura gradual en el campo de búsqueda
- Manejo de errores robusto

## Personalización

Puedes modificar la lista `SEARCH_TERMS` en el script para agregar tus propios términos de búsqueda.

Para ejecutar en modo headless (sin interfaz gráfica), descomenta la línea:
```python
chrome_options.add_argument("--headless")
```

## Notas

- Usa este script de manera responsable
- Respeta los términos de servicio de Bing
- Las pausas aleatorias ayudan a evitar detección como bot
# script-bing
# script-bing
# script-bing
