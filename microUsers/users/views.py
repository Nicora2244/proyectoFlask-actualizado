from flask import Flask
from users.controllers.user_controller import user_controller
from db.db import db
from flask_cors import CORS
from flask_consulate import Consul

app = Flask(__name__)
CORS(app)
app.config.from_object('config.Config')

# ---- Consul (flask-consulate) ----
app.config['CONSUL_HOST'] = '127.0.0.1'
app.config['CONSUL_PORT'] = 8500
consul = Consul(app)  # integra el cliente Consul a Flask

# ---- DB y rutas ----
db.init_app(app)
app.register_blueprint(user_controller)

# ---- Healthcheck para Consul ----
@app.route('/health', methods=['GET'])
def health_users():
    # (Opcional) Escribir algo en KV para demostrar integración
    try:
        consul.kv['microUsers/status'] = 'ok'
    except Exception as e:
        return {"status": "ok", "service": "microUsers", "consul": f"kv_error: {e}"}, 200
    return {"status": "ok", "service": "microUsers"}, 200

# Nota: no corras app.run() aquí si usas microUsers/run.py para arrancar.

