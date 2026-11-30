# Práctica 4 - LangChain Fundamentos Prácticos

## Objetivo

Desarrollar una cadena LCEL (LangChain Expression Language)
capaz de recibir un texto largo y generar un resumen
compuesto exactamente por tres viñetas.

## Tecnologías utilizadas

- Python
- LangChain
- LCEL
- Ollama
- Qwen2.5:3b
- Unittest

## Arquitectura

Texto de entrada → Prompt → Modelo → Parser → Resumen

La cadena se construye mediante el operador de composición
de LCEL:

```python
cadena = prompt | modelo | parser
```

## Funcionalidades

- Generación de resúmenes mediante un modelo local gratuito.
- Validación de exactamente tres viñetas.
- Normalización de símbolos de viñetas.
- Reintentos automáticos ante respuestas incorrectas.
- Corrección dinámica del prompt.
- Medición del tiempo de ejecución.
- Pruebas unitarias del parser.

## Estructura del proyecto

- resumen.py: programa principal y cadena LCEL.
- parser.py: validación personalizada de las viñetas.
- test_parser.py: pruebas unitarias.
- requirements.txt: dependencias del proyecto.
- capturas/: evidencias de las ejecuciones.

## Instalación

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual en Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Instalar Ollama y descargar el modelo:

```bash
ollama pull qwen2.5:3b
```

## Ejecución

### Prueba 1 - Fibra óptica

```bash
python resumen.py --prueba 1
```

### Prueba 2 - Monitorización de baterías

```bash
python resumen.py --prueba 2
```

### Pruebas unitarias

```bash
python test_parser.py
```

## Resultados

| Prueba | Viñetas | Intentos | Tiempo | Resultado |
|---|---|---|---|---|
| Fibra óptica | 3 | 1 | 0,98 s | PASS |
| Monitorización de baterías | 3 | 1 | 4,81 s | PASS |
| Pruebas unitarias | - | - | 0,001 s | 5/5 PASS |

## Evidencias de ejecución

### Prueba 1

![Fibra óptica](capturas/prueba_1_fibra_optica.png)

### Prueba 2

![Monitorización de baterías](capturas/prueba_2_baterias.png)

### Pruebas unitarias

![Pruebas unitarias](capturas/pruebas_unitarias.png)

## Conclusiones

La implementación permite generar resúmenes mediante un
modelo de inteligencia artificial ejecutado localmente.

El parser personalizado garantiza que únicamente se aceptan
resúmenes que contienen exactamente tres viñetas.

Durante el desarrollo se detectaron errores de formato
en las respuestas del modelo, por lo que se incorporaron
instrucciones correctivas y un mecanismo de reintentos
automáticos.

Las dos ejecuciones finales y las cinco pruebas unitarias
se completaron satisfactoriamente.