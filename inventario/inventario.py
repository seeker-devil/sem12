import os
import json
import csv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')

TXT_FILE = os.path.join(DATA_DIR, 'datos.txt')
JSON_FILE = os.path.join(DATA_DIR, 'datos.json')
CSV_FILE = os.path.join(DATA_DIR, 'datos.csv')

# Crear la carpeta data si no existe
os.makedirs(DATA_DIR, exist_ok=True)


def guardar_txt(datos):
    with open(TXT_FILE, 'a', encoding='utf-8') as file:
        file.write(f"Nombre: {datos['nombre']}, Precio: {datos['precio']}, Cantidad: {datos['cantidad']}\n")


def leer_txt():
    if not os.path.exists(TXT_FILE):
        return []

    with open(TXT_FILE, 'r', encoding='utf-8') as file:
        return file.readlines()


def guardar_json(datos):
    registros = []

    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, 'r', encoding='utf-8') as file:
            try:
                registros = json.load(file)
            except json.JSONDecodeError:
                registros = []

    registros.append(datos)

    with open(JSON_FILE, 'w', encoding='utf-8') as file:
        json.dump(registros, file, indent=4, ensure_ascii=False)


def leer_json():
    if not os.path.exists(JSON_FILE):
        return []

    with open(JSON_FILE, 'r', encoding='utf-8') as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def guardar_csv(datos):
    archivo_existe = os.path.exists(CSV_FILE)

    with open(CSV_FILE, 'a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)

        if not archivo_existe:
            writer.writerow(['nombre', 'precio', 'cantidad'])

        writer.writerow([datos['nombre'], datos['precio'], datos['cantidad']])


def leer_csv():
    if not os.path.exists(CSV_FILE):
        return []

    with open(CSV_FILE, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        return list(reader)