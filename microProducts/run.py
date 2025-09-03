# microProducts/run.py
from flask import Flask, jsonify
from config import Config
from productos import productos_bp, init_app
from flask_cors import CORS
from flask_consulate import Consul

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Configuración de Consul para flask-consulate
    app.config['CONSUL_HOST'] = '127.0.0.1'
    app.config['CONSUL_PORT'] = 8500

    CORS(app, resources={r"/*": {"origins": "*"}})

    # Inicialización DB + rutas
    init_app(app)
    app.register_blueprint(productos_bp)

    # Integración Consul (KV y cliente)
    consul = Consul(app)

    @app.route('/health', methods=['GET'])
    def health():
        # (Opcional) Escribir algo en KV para demostrar integración
        try:
            consul.kv['microProducts/status'] = 'ok'
        except Exception as e:
            # Si Consul no está disponible, devolvemos OK de todas formas
            return jsonify({"status": "ok", "service": "microProducts", "consul": f"kv_error: {e}"}), 200
        return jsonify({"status": "ok", "service": "microProducts"}), 200

    return app

if __name__ == '__main__':
    app = create_app()
    # Corre en 5003
    app.run(host='0.0.0.0', port=5003, debug=True)

