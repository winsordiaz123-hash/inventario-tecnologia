from flask import Flask, render_template, request, redirect, url_for, flash
from models import get_db_connection

app = Flask(__name__)
app.secret_key = 'mi_clave_secreta_123'

# Ruta principal - Listar productos
@app.route('/')
def index():
    conn = get_db_connection()
    productos = conn.execute('SELECT * FROM productos ORDER BY id').fetchall()
    conn.close()
    return render_template('index.html', productos=productos)

# Mostrar formulario para registrar nuevo producto
@app.route('/registrar')
def registrar_form():
    return render_template('registrar.html')

# Procesar guardado de nuevo producto
@app.route('/guardar', methods=['POST'])
def guardar_producto():
    nombre = request.form['nombre']
    categoria = request.form['categoria']
    precio = float(request.form['precio'])
    stock = int(request.form['stock'])
    
    conn = get_db_connection()
    conn.execute('''
        INSERT INTO productos (nombre, categoria, precio, stock)
        VALUES (?, ?, ?, ?)
    ''', (nombre, categoria, precio, stock))
    conn.commit()
    conn.close()
    
    flash('Producto registrado exitosamente', 'success')
    return redirect(url_for('index'))

# Mostrar formulario para editar producto
@app.route('/editar/<int:id>')
def editar_form(id):
    conn = get_db_connection()
    producto = conn.execute('SELECT * FROM productos WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('editar.html', producto=producto)

# Procesar actualización de producto
@app.route('/actualizar/<int:id>', methods=['POST'])
def actualizar_producto(id):
    nombre = request.form['nombre']
    categoria = request.form['categoria']
    precio = float(request.form['precio'])
    stock = int(request.form['stock'])
    
    conn = get_db_connection()
    conn.execute('''
        UPDATE productos 
        SET nombre = ?, categoria = ?, precio = ?, stock = ?
        WHERE id = ?
    ''', (nombre, categoria, precio, stock, id))
    conn.commit()
    conn.close()
    
    flash('Producto actualizado exitosamente', 'success')
    return redirect(url_for('index'))

# Eliminar producto
@app.route('/eliminar/<int:id>')
def eliminar_producto(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM productos WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    flash('Producto eliminado exitosamente', 'danger')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)