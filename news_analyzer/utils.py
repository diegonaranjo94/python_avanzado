""" Utils module for news analyzer project. """


def clean_text(text: str) -> str:
    """
    Limpia y normaliza una cadena de texto.

    Esta función elimina espacios en blanco al inicio y final del texto,
    y convierte todos los caracteres a minúsculas. Si se proporciona una
    cadena vacía o None, retorna una cadena vacía.

    Parameters
    ----------
    text : str
        La cadena de texto a limpiar y normalizar.

    Returns
    -------
    str
        El texto limpio con espacios eliminados y convertido a minúsculas.
        Retorna una cadena vacía si el texto de entrada es vacío o None.

    Raises
    ------
    AttributeError
        Si el argumento proporcionado no es una cadena de texto y no tiene
        los métodos strip() o lower().
    """

    if not text:
        return ""
    return text.strip().lower()


def process_article_data(raw_data: dict) -> dict:
    """
    Procesa datos crudos de artículo.
    Args:
        raw_data (dict): Diccionario con datos crudos del artículo. Se espera que
                         contenga las claves 'title', 'author' y 'content'.
    Returns:
        dict: Diccionario con datos procesados y normalizados del artículo.
    """
    
    processed_data = {}

    # Procesar título: eliminar espacios y capitalizar apropiadamente
    if 'title' in raw_data and raw_data['title']:
        processed_data['title'] = raw_data['title'].strip()
    else:
        processed_data['title'] = ""
    
    # Procesar autor: eliminar espacios y normalizar
    if 'author' in raw_data and raw_data['author']:
        processed_data['author'] = raw_data['author'].strip()
    else:
        processed_data['author'] = "Unknown"
    
    # Procesar contenido: eliminar espacios en blanco excesivos
    if 'content' in raw_data and raw_data['content']:
        # Eliminar espacios al inicio/final y normalizar espacios internos
        content = raw_data['content'].strip()
        # Reemplazar múltiples espacios por uno solo
        content = ' '.join(content.split())
        processed_data['content'] = content
    else:
        processed_data['content'] = ""
    
    # Añadir metadatos adicionales
    processed_data['has_title'] = bool(processed_data['title'])
    processed_data['has_content'] = bool(processed_data['content'])
    processed_data['word_count'] = len(processed_data['content'].split()) if processed_data['content'] else 0
    
    return processed_data


def get_unique_sources(articles):
    """
    Extrae los nombres únicos de fuentes de una lista de artículos.

    Esta función recorre una lista de artículos y recopila todos los nombres
    de fuentes únicos presentes. Utiliza un set comprehension para garantizar
    que cada fuente aparezca solo una vez, sin importar cuántos artículos
    provengan de ella. La función maneja de forma segura artículos con
    estructura incompleta o faltante.

    Parameters
    ----------
    articles : list[dict]
        Lista de diccionarios que representan artículos. Se espera que cada
        diccionario pueda contener una clave 'source' con un diccionario
        anidado que incluya la clave 'name' (str). Los artículos con
        estructura incompleta son omitidos automáticamente.

    Returns
    -------
    set[str]
        Conjunto (set) con los nombres únicos de las fuentes encontradas.
        Retorna un conjunto vacío si no se encuentran fuentes válidas o si
        la lista de artículos está vacía. El orden de los elementos no está
        garantizado debido a la naturaleza de los sets.

    Raises
    ------
    TypeError
        Si 'articles' no es iterable.
    AttributeError
        Si algún elemento de 'articles' no es un diccionario o no tiene
        el método get().
    """
    return {
        article.get("source").get("name")
        for article in articles
        if article.get("source") and article.get("source").get("name")
    }


def get_articles_by_source(articles: list[dict], source: str) -> list[dict]:
    """
    Filtra artículos por nombre de fuente.

    Esta función busca y retorna todos los artículos que provienen de una
    fuente específica. La comparación se realiza de manera case-insensitive,
    por lo que "BBC", "bbc" y "Bbc" se consideran equivalentes.

    Parameters
    ----------
    articles : list[dict]
        Lista de diccionarios que representan artículos. Cada diccionario
        debe contener una clave 'source' que a su vez debe ser un diccionario
        con la clave 'name' (str) que identifica el nombre de la fuente.
    source : str
        Nombre de la fuente por la cual filtrar los artículos. La búsqueda
        no distingue entre mayúsculas y minúsculas.

    Returns
    -------
    list[dict]
        Lista de artículos que coinciden con la fuente especificada. Retorna
        una lista vacía si no se encuentran coincidencias. Los artículos
        retornados son referencias a los diccionarios originales, no copias.

    Raises
    ------
    KeyError
        Si algún artículo en la lista no contiene la clave 'source' o si
        el diccionario 'source' no contiene la clave 'name'.
    AttributeError
        Si el valor de 'source' en el parámetro no es una cadena de texto
        o si 'name' dentro de article['source'] no es una cadena.
    TypeError
        Si 'articles' no es iterable o si contiene elementos que no son
        diccionarios.
    """
    return list(
        filter(
            lambda article: article["source"]["name"].lower() == source.lower(),
            articles,
        )
    )


def get_reading_time(article: dict) -> dict:
    """
    Calcula y añade el tiempo estimado de lectura a un artículo.

    Esta función estima el tiempo de lectura de un artículo basándose en
    la longitud del contenido, asumiendo una velocidad de lectura promedio
    de 200 caracteres por minuto. El resultado se añade como una nueva
    clave 'reading_time' en el diccionario del artículo, modificándolo
    in-place.

    Parameters
    ----------
    article : dict
        Diccionario que representa un artículo. Debe contener obligatoriamente
        la clave 'content' con el texto del artículo como valor (str).

    Returns
    -------
    dict
        El mismo diccionario de entrada modificado, ahora incluyendo la clave
        'reading_time' con el valor en minutos (int) del tiempo estimado de
        lectura.

    Raises
    ------
    KeyError
        Si el diccionario 'article' no contiene la clave 'content'.
    TypeError
        Si 'article' no es un diccionario o si 'content' no es una cadena
        de texto que permita calcular su longitud.
    """
    minutes = len(article["content"]) // 200 + 1
    article["reading_time"] = minutes
    return article