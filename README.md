# Bank Market Cap ETL Project

## Descripción general

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) para analizar y convertir la capitalización de mercado de los bancos más grandes del mundo. El flujo extrae datos desde una fuente web pública, transforma los valores a distintas monedas y los guarda en archivos CSV y una base de datos SQLite para su posterior análisis.

El proyecto está diseñado como una demostración práctica de conceptos fundamentales de ingeniería de datos: recopilación de datos, transformación, almacenamiento y registro de eventos.

---

## Objetivos del proyecto

### Objetivo principal
Desarrollar una aplicación simple pero efectiva que permita:

- extraer información sobre los principales bancos desde una fuente confiable,
- convertir sus valores de capitalización a diferentes monedas,
- almacenar los resultados en formatos útiles para análisis,
- registrar el progreso del proceso mediante un archivo de logs.

### Objetivos específicos
1. Automatizar la recolección de datos financieros.
2. Aplicar transformaciones de datos con Python y pandas.
3. Generar un archivo CSV con los resultados procesados.
4. Cargar los datos en una base de datos SQLite.
5. Documentar el flujo ETL para fines académicos y de presentación.

---

## ¿Qué hace el proyecto?

El sistema sigue una secuencia ETL clara:

### 1. Extract (Extracción)
El programa obtiene datos de una página web que contiene la lista de los bancos con mayor capitalización de mercado.

### 2. Transform (Transformación)
Los valores de capitalización se limpian y convierten a otras monedas mediante un archivo de tasas de cambio:

- USD a EUR
- USD a GBP
- USD a INR

### 3. Load (Carga)
Los datos transformados se almacenan en:

- un archivo CSV: Largest_banks_data.csv
- una base de datos SQLite: Banks.db

Además, se registra cada etapa del proceso en code_log.txt.

---

## Tecnologías utilizadas

- Python
- pandas
- NumPy
- BeautifulSoup
- requests
- sqlite3
- CSV / SQLite

---

## Estructura del proyecto

- banks_project.py: script principal del pipeline ETL
- exchange_rate.csv: tasas de cambio utilizadas en la transformación
- Largest_banks_data.csv: salida en formato CSV
- Banks.db: base de datos SQLite con la tabla Largest_banks
- code_log.txt: registro del progreso del proceso

---

## Resultado esperado

Al ejecutar el proyecto, el usuario obtiene una tabla con información como:

- nombre del banco,
- capitalización en USD,
- capitalización equivalente en EUR,
- capitalización equivalente en GBP,
- capitalización equivalente en INR.

Esto permite visualizar y analizar el peso financiero de cada banco de una forma más completa.

---

## Cómo ejecutar el proyecto

1. Asegúrate de tener Python instalado.
2. Instala las dependencias necesarias:

   pip install pandas numpy requests beautifulsoup4

3. Ejecuta el archivo principal:

   python banks_project.py

4. Revisa los resultados generados en:
   - Largest_banks_data.csv
   - Banks.db
   - code_log.txt

---

## Valor académico y profesional

Este proyecto refleja habilidades clave de un perfil de Data Engineer, como:

- manejo de datos desde fuentes externas,
- limpieza y transformación de información,
- integración de archivos y bases de datos,
- automatización de procesos ETL,
- documentación técnica básica de un proyecto real.

---

## Ideas de nombres para el proyecto

Aquí tienes opciones de nombres profesionales y atractivos para tu proyecto:

### Nombres formales
- Bank Market Cap ETL
- Global Banks Data Pipeline
- Financial Data ETL Project
- Bank Capitalization Analysis
- International Bank Metrics Pipeline

### Nombres más modernos / profesionales
- BankFlow ETL
- CapitalView
- FinDataBridge
- BankInsight Hub
- MarketCap Tracker

### Nombres académicos / de portfolio
- BankMetrics Pipeline
- Data Engineering Bank Analytics
- ETL for Global Banking Data
- Financial Data Processing Project
- Banking Data Transformation Suite

### Recomendación personal
Si buscas un nombre que suene profesional y claro para presentaciones o GitHub, te recomiendo:

- Bank Market Cap ETL
- Financial Data ETL Project
- BankMetrics Pipeline

---

## Conclusión

Este proyecto demuestra una forma práctica y aplicada de trabajar con datos financieros usando Python. No solo recopila información, sino que también la transforma y la prepara para su uso en análisis, reportes o futuras integraciones con sistemas más grandes.

---

## Nota

Este README está pensado para que puedas usarlo como base en tu entrega final, en GitHub o en una presentación académica. Si deseas, también puedo ayudarte a convertirlo en una versión aún más elegante con secciones de badges, captura de arquitectura y un estilo tipo portfolio.
