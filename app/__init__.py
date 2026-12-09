from flask import Flask

def create_app():

    app = Flask(__name__)

    from app.routes.moedas import moedas_bp
    from app.routes.acoes import acoes_bp

    app.register_blueprint(moedas_bp, url_prefix="/api/moedas")

    app.register_blueprint(acoes_bp, url_prefix="/api/acoes")

    return app