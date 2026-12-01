
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, session
import re
import os




#Iniciação Flask
app = Flask(__name__)

from routes.perfil import perfil_registrar
from routes.home import home_registrar
from routes.usuarios import usuarios_registrar
from routes.produtos import produtos_registrar
from routes.carrinho import carrinho_registrar
from routes.admin import admin_registrar
from routes.pedidos import pedidos_registrar
from routes.contato import contato_registrar
from routes.api_cep import api_cep_registrar
from routes.recuperar_senha import recuperar_senha_registrar
from routes.promocoes import promocoes_registrar
from routes.meus_pedidos import meus_pedidos_registrar

app.secret_key = os.getenv("SECRET_KEY")
load_dotenv()  # Carrega as variáveis de ambiente do arquivo .env

home_registrar(app)
usuarios_registrar(app)
produtos_registrar(app)
carrinho_registrar(app)
admin_registrar(app)
pedidos_registrar(app)
contato_registrar(app)
perfil_registrar(app)
api_cep_registrar(app)
recuperar_senha_registrar(app)
promocoes_registrar(app)
meus_pedidos_registrar(app)



if __name__ == '__main__':
    app.run(debug=True)