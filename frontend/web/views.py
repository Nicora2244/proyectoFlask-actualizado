# frontend/web/views.py
from flask import Flask, render_template
from flask_cors import CORS
from flask_consulate import Consul

app = Flask(__name__)
CORS(app)
app.config.from_object('config.Config')

# === Añadir configuración Consul para flask-consulate ===
app.config['CONSUL_HOST'] = '127.0.0.1'
app.config['CONSUL_PORT'] = 8500
consul = Consul(app)

@app.route('/health')
def health_frontend():
    # (Opcional) demostración KV
    try:
        consul.kv['frontend/status'] = 'ok'
    except Exception as e:
        return {"status": "ok", "service": "frontend", "consul": f"kv_error: {e}"}, 200
    return {"status": "ok", "service": "frontend"}, 200

# Ruta para renderizar el template index.html
@app.route('/')
def index():
    return render_template('index.html')

# Ruta para renderizar el template users.html
@app.route('/users')
def users():
    return render_template('users.html')

@app.route('/editUser/<string:id>')
def edit_user(id):
    print("id recibido",id)
    return render_template('editUser.html', id=id)

@app.route('/products')
def products_list():
    return render_template('list_products.html')

@app.route('/products/create')
def products_create():
    return render_template('crear_producto.html')

@app.route('/products/edit')
def products_edit_qs():
    # La plantilla leerá el ?id=... con JS (URLSearchParams)
    return render_template('editar_producto.html')

if __name__ == '__main__':
    app.run()
