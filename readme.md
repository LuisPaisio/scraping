# Scraping Cabañas Brangus

Este proyecto es un **web scraper en Python** que extrae nombres de cabañas y correos electrónicos publicados en el sitio [criadores-brangus.brangus.org.ar](https://criadores-brangus.brangus.org.ar/centro/).

## 🚀 Funcionalidad
- Recorre automáticamente todas las cabañas listadas en la página principal.
- Ingresa al detalle de cada cabaña.
- Extrae correos electrónicos válidos usando expresiones regulares.
- Genera un archivo CSV con el formato:

```bash
Nombre,Correos
10 DE NOVIEMBRE 81,"diez-de-noviembre@hotmail.com, diegolafuente01@gmail.com"
AGUAS CLARAS 889,camposieteorillas@gmail.com
ALEJO DEL CARMEN 888,"alejodelcarmen@gmail.com, becerrafrancisco@aol.com"
DON ANTONIO 1033,
```

## 📦 Instalación

Cloná el repositorio y creá un entorno virtual:

```bash
git clone https://github.com/tuusuario/scraping-cabanas-brangus.git
cd scraping-cabanas-brangus
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

Instalá las dependencias:

```bash
pip install -r requirements.txt
```
## ▶️ Uso

Ejecutá el script:

```bash
python scraper.py
```

Esto generará un archivo cabanas.csv en la carpeta del proyecto.

## 🛠️ Requisitos

Python 3.9+

Librerías: requests, beautifulsoup4, pandas

## 📌 Notas

El scraper recorre todas las cabañas (~180), por lo que puede tardar unos minutos.

Si una cabaña no tiene correo publicado, la celda queda vacía.

## ✍️ Autor: Luis
Este proyecto fue creado a partir de una solicitud de un cliente; y como práctica de scraping en Python y para mostrar habilidades adquiridas en regex, manejo de datos y buenas prácticas con GitHub.
