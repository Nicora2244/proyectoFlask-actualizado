from flask import Blueprint, request, jsonify, current_app
from flask_mysqldb import MySQL

productos_bp = Blueprint('productos', __name__)

def init_app(app):
    """Inicializa la extensión MySQL y la guarda en app.mysql."""
    mysql = MySQL(app)
    app.mysql = mysql

# Listar todos los productos
@productos_bp.route('/productos', methods=['GET'])
def listar_productos():
    cur = current_app.mysql.connection.cursor()
    cur.execute("SELECT * FROM productos")
    productos = cur.fetchall()
    cur.close()
    return jsonify(productos), 200

# Obtener un producto por ID
@productos_bp.route('/productos/<int:producto_id>', methods=['GET'])
def obtener_producto(producto_id):
    cur = current_app.mysql.connection.cursor()
    cur.execute("SELECT * FROM productos WHERE id = %s", (producto_id,))
    producto = cur.fetchone()
    cur.close()
    if producto:
        return jsonify(producto), 200
    else:
        return jsonify({'error': 'Producto no encontrado'}), 404

# Crear un nuevo producto
@productos_bp.route('/productos', methods=['POST'])
def crear_producto():
    data = request.get_json()
    nombre = data.get('nombre')
    descripcion = data.get('descripcion')
    precio = data.get('precio')
    stock = data.get('stock')
    # Validación básica
    if not nombre or precio is None or stock is None:
        return jsonify({'error': 'Faltan campos obligatorios'}), 400
    cur = current_app.mysql.connection.cursor()
    cur.execute(
        "INSERT INTO productos (nombre, descripcion, precio, stock) VALUES (%s, %s, %s, %s)",
        (nombre, descripcion, precio, stock)
    )
    current_app.mysql.connection.commit()
    nuevo_id = cur.lastrowid
    cur.close()
    return jsonify({'mensaje': 'Producto creado', 'id': nuevo_id}), 201

# Actualizar un producto existente
@productos_bp.route('/productos/<int:producto_id>', methods=['PUT'])
def actualizar_producto(producto_id):
    data = request.get_json()
    nombre = data.get('nombre')
    descripcion = data.get('descripcion')
    precio = data.get('precio')
    stock = data.get('stock')
    cur = current_app.mysql.connection.cursor()
    cur.execute("SELECT * FROM productos WHERE id = %s", (producto_id,))
    producto = cur.fetchone()
    if not producto:
        cur.close()
        return jsonify({'error': 'Producto no encontrado'}), 404
    cur.execute(
        "UPDATE productos SET nombre=%s, descripcion=%s, precio=%s, stock=%s WHERE id=%s",
        (nombre, descripcion, precio, stock, producto_id)
    )
    current_app.mysql.connection.commit()
    cur.close()
    return jsonify({'mensaje': 'Producto actualizado'}), 200

# Eliminar un producto
@productos_bp.route('/productos/<int:producto_id>', methods=['DELETE'])
def eliminar_producto(producto_id):
    cur = current_app.mysql.connection.cursor()
    cur.execute("SELECT * FROM productos WHERE id = %s", (producto_id,))
    producto = cur.fetchone()
    if not producto:
        cur.close()
        return jsonify({'error': 'Producto no encontrado'}), 404
    cur.execute("DELETE FROM productos WHERE id = %s", (producto_id,))
    current_app.mysql.connection.commit()
    cur.close()
    return jsonify({'mensaje': 'Producto eliminado'}), 200

# Revisar estado del servicio
@productos_bp.route('/health', methods=['GET'])
def health():
    # Aquí puedes agregar chequeos reales (DB ping, etc.)
    return jsonify({"status": "ok", "service": "microProducts"}), 200
