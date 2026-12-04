
# ============================================================
# MEMORIA PERSISTENTE DE CONVERSACIÓN
# Almacenamiento local mediante SQLite
# ============================================================

import sqlite3

from pathlib import Path
from contextlib import closing


# Ruta de la base de datos junto al archivo Python.
BASE_DATOS = Path(__file__).parent / "historial.db"


# 1. INICIALIZACIÓN DE LA BASE DE DATOS

def inicializar_memoria():

    # SQLite crea el archivo si todavía no existe.
    with closing(sqlite3.connect(BASE_DATOS)) as conexion:

        # Creamos una tabla para almacenar las interacciones.
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS conversaciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sesion TEXT NOT NULL,
                texto TEXT NOT NULL,
                resumen TEXT NOT NULL,
                fecha DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conexion.commit()


# 2. GUARDAR UNA INTERACCIÓN

def guardar_interaccion(sesion, texto, resumen):

    with closing(sqlite3.connect(BASE_DATOS)) as conexion:

        # Guardamos el texto introducido y el resumen generado.
        conexion.execute("""
            INSERT INTO conversaciones (sesion, texto, resumen)
            VALUES (?, ?, ?)
        """, (sesion, texto, resumen))

        conexion.commit()


# 3. RECUPERAR EL HISTORIAL

def recuperar_historial(sesion, limite=3):

    with closing(sqlite3.connect(BASE_DATOS)) as conexion:

        # Recuperamos las últimas interacciones de la sesión.
        cursor = conexion.execute("""
            SELECT texto, resumen
            FROM conversaciones
            WHERE sesion = ?
            ORDER BY id DESC
            LIMIT ?
        """, (sesion, limite))

        resultados = cursor.fetchall()

    # Invertimos el orden para obtener primero
    # las interacciones más antiguas.
    return list(reversed(resultados))


# 4. MOSTRAR EL HISTORIAL COMO TEXTO

def obtener_contexto(sesion):

    historial = recuperar_historial(sesion)

    if not historial:
        return "No existen interacciones anteriores."

    contexto = []

    for texto, resumen in historial:

        contexto.append(
            f"Usuario: {texto}\n"
            f"Asistente: {resumen}"
        )

    return "\n\n".join(contexto)
