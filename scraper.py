import requests
from bs4 import BeautifulSoup
import pandas as pd
import re   # Importamos regex

base_url = "https://criadores-brangus.brangus.org.ar/centro/"
resp = requests.get(base_url) # "Descargamos" el html de la página principal de la web.
soup = BeautifulSoup(resp.text, "html.parser") # Parseamos el html que "Descargamos" para poder obtener los datos.

data = []

# Buscar todos los títulos de cabañas
cabanas = soup.select("p.eael-entry-title a")

for cab in cabanas:
    nombre = cab.get_text(strip=True)
    detalle_url = cab["href"]
    correos = []

    # Entrar al detalle
    detalle_resp = requests.get(detalle_url) # "Descargamos" el html del "leer más" de la web.
    detalle_soup = BeautifulSoup(detalle_resp.text, "html.parser") # Parseamos el html que "Descargamos" para poder obtener los datos.

    # Buscar cualquier texto con @ y filtrar solo correos válidos
    for tag in detalle_soup.find_all(text=lambda t: "@" in t):
        matches = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", tag)
        correos.extend(matches)

    correos_unicos = list(set(correos))  # eliminar duplicados
    print("Procesando:", nombre, "→", correos_unicos)  # debug

    data.append({ # Creo un diccionario para ir guardando lo que voy obteniendo.
        "Nombre": nombre,
        "Correos": ", ".join(correos_unicos) if correos_unicos else None,
    })

# Exportar a CSV
df = pd.DataFrame(data) # Creo un dataframe de data.
df.to_csv("cabanas.csv", index=False) # Creo el csv en base al df.
print("Archivo cabanas.csv generado con", len(df), "registros") # Print final.
