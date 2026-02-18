""" Modulo para interactuar con API de noticias """


import urllib
import json
import ssl
import urllib
import urllib.request
import urllib.parse
from .config import BASE_URL
from .exceptions import APIKeyError

# Important to have if you are using macOS
try:
    import certifi
except Exception:
    certifi = None

def validate_api_key(api_key: str) -> bool:
    """Valida que la API key tenga formato correcto.

    Args:
        api_key (str): La API key a validar.
    Returns:
        bool: True si la API key es válida, False en caso contrario.
    """
    return len(api_key) > 10 and api_key.isalnum()

def guardians_client(api_key: str, section: str, from_date: str, timeout: int = 30, retries: int = 3) -> str:
    """
    Realiza una petición a la API de The Guardian para obtener artículos.

    Parameters
    ----------
    api_key : str
        Clave de autenticación para acceder a la API de The Guardian.
    section : str
        Sección del periódico a consultar (ej: 'world', 'sport', 'technology').
    from_date : str
        Fecha de inicio para filtrar artículos (formato: 'YYYY-MM-DD').
    timeout : int, optional
        Tiempo máximo en segundos para esperar respuesta (default: 30).
    retries : int, optional
        Número de reintentos en caso de fallo (default: 3).

    Returns
    -------
    str
        Cadena formateada con los parámetros de la consulta.
    """
    return f"Guardians: {section} from {from_date} with key {api_key}, timeout {timeout}, retries {retries}"


def newsapi_client(api_key: str, query: str, timeout: int = 30, retries: int = 3):
    """
    Realiza una petición a la API de NewsAPI para buscar artículos.

    Esta función construye y ejecuta una solicitud HTTP GET a NewsAPI
    utilizando los parámetros proporcionados. Maneja la configuración SSL
    automáticamente, con soporte especial para macOS mediante certifi.
    La función decodifica la respuesta JSON y la retorna como un diccionario.

    Parameters
    ----------
    api_key : str
        Clave de autenticación para acceder a la API de NewsAPI. Debe ser
        una API key válida obtenida desde https://newsapi.org.
    query : str
        Término o frase de búsqueda para filtrar los artículos. Se codifica
        automáticamente para URL-safe.
    timeout : int, optional
        Tiempo máximo en segundos para esperar la respuesta del servidor
        antes de abortar la conexión. Por defecto es 30 segundos.
    retries : int, optional
        Número de reintentos en caso de fallo de conexión. Por defecto es 3.
        Nota: Actualmente este parámetro no está implementado en la lógica
        de la función.

    Returns
    -------
    dict
        Diccionario con la respuesta JSON de NewsAPI, que típicamente incluye:
        - 'status': Estado de la respuesta ('ok' o 'error')
        - 'totalResults': Número total de artículos encontrados
        - 'articles': Lista de artículos que coinciden con la búsqueda

    Raises
    ------
    APIKeyError
        Si hay un error HTTP al conectarse a la API (credenciales inválidas,
        límite de peticiones excedido, etc.).
    urllib.error.URLError
        Si hay problemas de red o de conexión no relacionados con HTTP.
    json.JSONDecodeError
        Si la respuesta del servidor no es un JSON válido.
    socket.timeout
        Si la conexión excede el tiempo límite especificado.
    """
    query_string = urllib.parse.urlencode({"q": query, "apiKey": api_key})
    url = f"{BASE_URL}?{query_string}"

    # Include this SSL context to avoid SSL errors on macOS when using urllib
    if certifi:
        context = ssl.create_default_context(cafile=certifi.where())
    else:
        context = ssl.create_default_context()

    try:
        with urllib.request.urlopen(url, timeout=timeout, context=context) as response:
            data = response.read().decode("utf-8")
            return json.loads(data)
    except urllib.error.HTTPError:
        raise APIKeyError("There was an error with the API. Unable to connect.")

    return f"NewsAPI: {query} with timeout{timeout}"


def fetch_news(api_name, *args, **kwargs):
    """
    Conecta con diferentes APIs de noticias de forma unificada.

    Parameters
    ----------
    api_name : str
        Nombre de la API a utilizar ('newsapi' o 'guardians').
    *args
        Argumentos posicionales específicos de cada cliente de API.
    **kwargs
        Argumentos opcionales que sobrescriben la configuración base.
        Los valores por defecto son timeout=30 y retries=3.

    Returns
    -------
    dict
        Respuesta de la API seleccionada con los datos de noticias.

    Raises
    ------
    KeyError
        Si el nombre de API proporcionado no está registrado.
    """
    base_config = {
        "timeout": 30,
        "retries": 3,
    }

    config = {
        **base_config,
        **kwargs,
    }

    api_clients = {
        "newsapi": newsapi_client,
        "guardians": guardians_client,
    }

    client = api_clients[api_name]
    return client(*args, **config)