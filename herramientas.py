
# ============================================================
# HERRAMIENTAS DE LANGCHAIN
# Herramienta de análisis de textos
# ============================================================

from langchain_core.tools import tool


# El decorador @tool convierte la función
# en una herramienta utilizable por LangChain.

@tool
def analizar_texto(texto: str) -> dict:
    """
    Analiza un texto y devuelve su número de palabras,
    caracteres y tiempo estimado de lectura.
    """

    # Contamos las palabras del texto.
    palabras = len(texto.split())

    # Contamos todos los caracteres.
    caracteres = len(texto)

    # Estimamos una velocidad de lectura
    # de 200 palabras por minuto.
    tiempo_lectura = palabras / 200

    # Devolvemos los resultados en un diccionario.
    return {
        "palabras": palabras,
        "caracteres": caracteres,
        "tiempo_lectura_min": round(tiempo_lectura, 2)
    }
