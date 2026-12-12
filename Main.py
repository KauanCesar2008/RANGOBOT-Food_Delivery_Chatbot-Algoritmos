from flask import Flask, render_template, session, redirect, request
from werkzeug.security import generate_password_hash, check_password_hash
from models import db

app = Flask(__name__)
app.secret_key = 'Kezia_ajude_esse_grupo_a_tirar10_por_favor'
# * configuração do banco de dados SQLite com Flask
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///marketplace.db'
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False  
db.init_app(app)

# *importando as rotas do arquivo models.py, que contém os bancos de dados do site
from models import *


# * Rotas, (de preferência, criar um arquivo separado para as rotas,aqui é o modelo do corpo de um flask importado)
#@app.route('/')
#def homepage():
 #   return 'Bem-vindo ao Marketplace Ifood'
# * importando as rotas do arquivo routes.py, que contém as rotas do site
from routes import * 
# * este arquivo importa o flask e cria as bases para o site:criar sist. de autenticação,criar o banco de dados,...
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # *cria as tabelas do banco de dados se não existirem
    app.run(debug=True)
# * veja TUDO SOBRE FLASK E FÉ ,TMJ BOA NOITE! 