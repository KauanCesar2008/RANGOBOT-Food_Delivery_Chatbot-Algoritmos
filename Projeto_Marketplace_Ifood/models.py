from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
# *lembre-se que isso é uma única linha,dentro do banco de dados
class User(db.Model):
    # *classe User representa os usuários do marketplace, com campos para id, username, email e password_hash
    # * id é a chave primária
    id = db.Column(db.Integer, primary_key=True)
    # * unique impede duas pessoas com mesmo username, nullable=False impede que o campo seja nulo
    username = db.Column(db.String(30), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)