# Práctica 4 - LangChain Fundamentos Prácticos

## 1. Objetivo

Desarrollar una cadena LCEL (LangChain Expression Language)
capaz de recibir un texto largo y generar un resumen
compuesto exactamente por tres viñetas.

El sistema incorpora memoria persistente entre turnos
de conversación y una herramienta de análisis de textos.

## 2. Tecnologías utilizadas

- Python
- LangChain
- LCEL
- Ollama
- Qwen2.5:3b
- SQLite
- Unittest
- Git y GitHub

## 3. Arquitectura del sistema

```mermaid
flowchart TD
    A[Texto de entrada] --> B[Herramienta de análisis]
    A --> C[Recuperación de memoria SQLite]
    B --> D[Prompt]
    C --> D
    A --> D
    D --> E[Modelo Qwen2.5:3b]
    E --> F[Parser de salida]
    F --> G{¿Tres viñetas válidas?}
    G -->|Sí| H[Resumen validado]
    G -->|No, quedan intentos| I[Corrección del prompt]
    I --> D
    G -->|No, tercer intento| K[FAIL]
    H --> J[Almacenamiento en SQLite]
```

La cadena LCEL se construye siguiendo el patrón:

```python
cadena = prompt | modelo | parser
```

## 4. Componentes del sistema

### 4.1. Prompt

Se utiliza ChatPromptTemplate para establecer las
instrucciones que debe seguir el modelo.

El prompt incorpora el texto original, el historial
de conversación, los resultados de la herramienta
y las instrucciones correctivas cuando se produce
un error de formato.

### 4.2. Modelo de inteligencia artificial

Se utiliza Qwen2.5:3b mediante Ollama, ejecutado
localmente y sin necesidad de contratar una API.

La temperatura se establece en 0 para reducir
la aleatoriedad de las respuestas.

### 4.3. Parser de salida

Se utiliza StrOutputParser junto con RunnableLambda
para extraer el contenido textual y ejecutar una
función personalizada de validación.

El parser comprueba que la respuesta contiene
exactamente tres viñetas, normaliza sus símbolos
y rechaza cualquier formato incorrecto.

En caso de error, el sistema incorpora instrucciones
correctivas y realiza hasta tres intentos.

### 4.4. Memoria persistente

Se utiliza SQLite para almacenar las interacciones
entre el usuario y el asistente.

La base de datos historial.db conserva los textos
originales, los resúmenes generados y el identificador
de cada sesión.

El historial se recupera en las siguientes ejecuciones
y se incorpora al prompt, permitiendo al modelo
comprender referencias a conversaciones anteriores.

Se recuperan las tres últimas interacciones de la sesión
y únicamente se almacenan los resúmenes que superan
la validación del parser.

### 4.5. Herramienta integrada

Se ha desarrollado una herramienta denominada
analizar_texto mediante el decorador @tool de LangChain.

La herramienta calcula:

- Número de palabras.
- Número de caracteres.
- Tiempo estimado de lectura.

La herramienta se ejecuta de forma determinista antes
de invocar la cadena LCEL y sus resultados se incorporan
al contexto del prompt.

## 5. Estructura del proyecto

```text
practica-4-langchain-lcel/
├── capturas/
│   ├── prueba_1_fibra_optica.png
│   ├── prueba_2_baterias.png
│   ├── prueba_3_memoria.png
│   └── pruebas_unitarias.png
├── resumen.py
├── parser.py
├── memoria.py
├── herramientas.py
├── test_parser.py
├── requirements.txt
├── readme.md
└── .gitignore
```

La base de datos historial.db se genera automáticamente
durante la ejecución y no se incluye en el repositorio.

## 6. Instalación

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

## 7. Ejecución de las pruebas

Las tres pruebas deben ejecutarse utilizando el mismo
identificador de sesión para verificar la persistencia
del historial de conversación.

Utilizar un identificador nuevo permite comenzar
con una sesión sin interacciones anteriores.

### Prueba 1 - Fibra óptica

```bash
python resumen.py --prueba 1 --sesion entrega-final
```

### Prueba 2 - Monitorización de baterías

```bash
python resumen.py --prueba 2 --sesion entrega-final
```

### Prueba 3 - Memoria persistente

```bash
python resumen.py --prueba 3 --sesion entrega-final
```

En esta prueba no se proporciona ningún texto nuevo.
El modelo debe recuperar el último texto desde el
historial almacenado en SQLite.

### Pruebas unitarias

```bash
python test_parser.py
```

## 8. Resultados obtenidos

| Prueba | Viñetas | Historial recuperado | Intentos | Tiempo | Resultado |
|---|---:|---:|---:|---:|---|
| Fibra óptica | 3 | 0 | 1 | 6,75 s | PASS |
| Monitorización de baterías | 3 | 1 | 1 | 4,78 s | PASS |
| Memoria persistente | 3 | 2 | 1 | 1,53 s | PASS |

Pass Rate de validación del formato: 100 %.

Tiempo medio de ejecución: 4,35 segundos.

El tiempo de la primera ejecución incluye la carga
del modelo en memoria por parte de Ollama.

En la tercera prueba, el modelo recupera el contexto
del texto sobre baterías sin necesidad de que el
usuario vuelva a introducirlo.

## 9. Pruebas unitarias del parser

| Prueba | Resultado |
|---|---|
| Aceptación de tres viñetas | PASS |
| Rechazo de dos viñetas | PASS |
| Rechazo de cuatro viñetas | PASS |
| Rechazo de texto adicional | PASS |
| Normalización de símbolos | PASS |

Total de pruebas unitarias superadas: 5/5.

## 10. Evidencias de ejecución

### Prueba 1 - Fibra óptica

![Prueba 1](capturas/prueba_1_fibra_optica.png)

### Prueba 2 - Monitorización de baterías

![Prueba 2](capturas/prueba_2_baterias.png)

### Prueba 3 - Memoria persistente

![Prueba 3](capturas/prueba_3_memoria.png)

### Pruebas unitarias

![Pruebas unitarias](capturas/pruebas_unitarias.png)

## 11. Cumplimiento de requisitos

- [x] Prompt con instrucciones claras.
- [x] Modelo gratuito ejecutado mediante Ollama.
- [x] Parser que exige exactamente tres viñetas.
- [x] Implementación del patrón prompt | modelo | parser.
- [x] Ejecución con dos textos diferentes.
- [x] Memoria persistente entre turnos.
- [x] Integración de una herramienta de LangChain.
- [x] Ejecución completa sin errores en las pruebas finales.

## 12. Conclusiones

Se ha desarrollado una cadena LCEL capaz de generar
resúmenes mediante un modelo de inteligencia artificial
ejecutado localmente.

Durante el desarrollo se detectaron incumplimientos
del formato de salida, por lo que se incorporó un
parser personalizado y un mecanismo de reintentos
con instrucciones correctivas.

La incorporación de SQLite permite mantener el historial
de conversación entre ejecuciones independientes.

Asimismo, la herramienta de análisis de textos permite
realizar cálculos mediante código Python, sin depender
de la capacidad matemática del modelo.

Las tres ejecuciones finales han superado la validación
del formato en el primer intento.

El parser garantiza la estructura del resumen, aunque
no evalúa automáticamente su calidad semántica.
