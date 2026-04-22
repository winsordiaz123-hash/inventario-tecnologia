import sqlite3

def get_db_connection():
    conn = sqlite3.connect('inventario.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL
        )
    ''')
    
    # Insertar datos de ejemplo
    cursor.execute('SELECT COUNT(*) FROM productos')
    if cursor.fetchone()[0] == 0:
        productos_ejemplo = [
            ('Laptop Dell XPS 13', 'Computadoras', 1299.99, 10),
            ('Mouse Logitech MX Master', 'Periféricos', 89.99, 25),
            ('Teclado Mecánico Redragon', 'Periféricos', 59.99, 15),
            ('Monitor Samsung 24"', 'Monitores', 199.99, 8),
            ('Disco SSD 1TB', 'Almacenamiento', 89.99, 20)
        ]
        cursor.executemany('''
            INSERT INTO productos (nombre, categoria, precio, stock)
            VALUES (?, ?, ?, ?)
        ''', productos_ejemplo)
    
    conn.commit()
    conn.close()
    print("Base de datos creada exitosamente")

if __name__ == '__main__':
    init_db()