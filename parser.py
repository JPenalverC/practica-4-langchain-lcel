# ============================================================
# PARSER PERSONALIZADO
# Validación de resúmenes de exactamente tres viñetas
# ============================================================

import re


def validar_vinetas(texto):
    """
    Valida que el resumen contiene exactamente tres viñetas
    y normaliza los símbolos utilizados por el modelo.
    """

    # 1. Dividimos el texto en líneas y eliminamos las vacías.
    lineas = [
        linea.strip()
        for linea in texto.splitlines()
        if linea.strip()
    ]

    # 2. Comprobamos el número de líneas.
    if len(lineas) != 3:
        raise ValueError(
            f"Se han detectado {len(lineas)} líneas. "
            "El resumen debe contener exactamente tres viñetas."
        )

    # 3. Creamos una lista para guardar las viñetas.
    vinetas = []

    # 4. Validamos el formato de cada línea.
    for linea in lineas:

        # Admitimos diferentes símbolos utilizados por el LLM.
        coincidencia = re.fullmatch(
            r"[-–—−•*]\s+(.+)", linea
        )

        # Rechazamos las líneas que no sean viñetas.
        if not coincidencia:
            raise ValueError(
                f"Formato de viñeta incorrecto: {linea}"
            )

        # Normalizamos todas las viñetas con un guion.
        contenido = coincidencia.group(1)
        vinetas.append("- " + contenido)

    # 5. Devolvemos el resumen validado.
    return "\n".join(vinetas)