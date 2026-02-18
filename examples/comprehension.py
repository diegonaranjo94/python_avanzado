sample_articles = [
    {
        "title": "Python logra nuevo éxito",
        "source": {"name": "TechNews"},
        "description": "Gran noticia",
        "category": "Tecnología",
    },
    {
        "title": "Mercado en crisis",
        "source": {"name": "Finance"},
        "description": "Análisis completo",
        "category": "Economía",
    },
    {
        "title": "Nueva tecnología",
        "source": {"name": "TechNews"},
        "description": "Innovación",
        "category": "Tecnología",
    },
    {
        "title": "Deportes hoy",
        "source": {"name": "Sports"},
        "description": "Resultados",
        "category": "Deportes",
    },
    {
        "title": "Política actual",
        "source": {"name": "News"},
        "description": "Actualidad",
        "category": "Política",
    },
    {
        "title": "Ciencia avanza",
        "source": {"name": "Science"},
        "description": "Descubrimientos",
        "category": "Ciencia",
    },
]


def extract_title_traditional_1(articles):
    """Extrae solo los titulos usando un for tradicional"""
    titles = []
    for article in articles:
        titles.append(article["title"])
    return titles


def extract_titles_1(articles):
    """Extrae solo los titulos usando un for comprehension"""
    return [article["title"] for article in articles]


def extract_title_traditional_2(articles):
    """Extrae solo los titulos usando un for tradicional"""
    titles = []
    for article in articles:
        if len(article["title"]) > 10:
            titles.append(article["title"])
    return titles


def extract_titles_2(articles):
    """Extrae solo los titulos usando un for comprehension"""
    return [article["title"] for article in articles if len(article["title"]) > 10]


def extract_article_summary(articles):
    """Extrae un diccionario con el titulo y la descripcion de cada articulo en un for comprehension"""
    return {article["title"]: article["description"] for article in articles}


# print(extract_article_summary(sample_articles))
# print("-----")
# print(extract_titles_2(sample_articles))


def get_sources_traditional(articles):
    """Uso de set con ciclo for tradicional"""
    sources = set()
    for article in articles:
        if article.get("source") and article.get("source").get("name"):
            sources.add(article.get("source").get("name"))
    return sources

def get_sources(articles):
    """Uso de set con ciclo for comprehension"""
    return {
        article.get("source").get("name")
        for article in articles
        if article.get("source") and article.get("source").get("name")
    }

# print(get_sources_traditional(sample_articles))
# print("-----")
# print(get_sources(sample_articles))

def categorize_traditional(articles):
    """"""
    sources = get_sources(articles)
    results = {}

    for source in sources:
        if source not in results:
            results[source] = []

        for article in articles:
            if source == article.get("source").get("name"):
                results[source].append(article)

    return results

def categorize(articles):
    """"""
    sources = get_sources(articles)
    return {
        source: [
            article
            for article in articles
            if source == article.get("source").get("name")
        ]
        for source in sources
    }

# print(categorize_traditional(sample_articles))
# print("-----")
# print(categorize(sample_articles))