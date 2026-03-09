from flask import Flask, render_template, request, redirect, url_for
from inventario.bd import db
from inventario.productos import Producto
from inventario.inventario import (
    guardar_txt, leer_txt,
    guardar_json, leer_json,
    guardar_csv, leer_csv
)

app = Flask(__name__)

# Configuración de SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventario.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/contactos')
def contactos():
    return render_template('contactos.html')

@app.route('/productos')
def productos():
    lista_productos = Producto.query.all()
    return render_template('productos.html', productos=lista_productos)

@app.route('/producto/nuevo', methods=['GET', 'POST'])
def nuevo_producto():
    if request.method == 'POST':
        nombre = request.form['nombre']
        precio = request.form['precio']
        cantidad = request.form['cantidad']

        datos = {
            'nombre': nombre,
            'precio': precio,
            'cantidad': cantidad
        }

        # Guardar en archivos
        guardar_txt(datos)
        guardar_json(datos)
        guardar_csv(datos)

        # Guardar en SQLite
        producto = Producto(nombre=nombre, precio=float(precio), cantidad=int(cantidad))
        db.session.add(producto)
        db.session.commit()

        return redirect(url_for('productos'))

    return render_template('producto_form.html')

@app.route('/datos')
def ver_datos():
    datos_txt = leer_txt()
    datos_json = leer_json()
    datos_csv = leer_csv()
    datos_db = Producto.query.all()

    return render_template(
        'datos.html',
        datos_txt=datos_txt,
        datos_json=datos_json,
        datos_csv=datos_csv,
        datos_db=datos_db
    )

if __name__ == '__main__':
    app.run(debug=True)