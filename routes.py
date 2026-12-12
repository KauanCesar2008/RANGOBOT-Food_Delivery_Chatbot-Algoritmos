
from Main import app, db,request
from flask import render_template, session, redirect, url_for

from models import User

#*rotas
@app.route('/')
def homepage():
    if 'user' in session:
        return redirect(url_for('/dashboard'))
    return render_template('homepageindex.html')

#*Login route
@app.route("/login", methods=['GET', 'POST'])
def login():
    #*coletar as informações do formulário de login
    if request.method == 'POST':
        username = request.form.get('nome')
        password = request.form.get('senha')
        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            session["username"] = username
            return redirect(url_for('dashboard'))
        else:
            return render_template('homepageindex.html', error='Usuário ou senha inválidos')
    return render_template('homepageindex.html')

#*register route    
    #*verificar se esta no bd
@app.route("/register", methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('nome').strip()
        password = request.form.get('senha')
        if not username or not password:
            return render_template('homepageindex.html', error='Por favor, preencha todos os campos')
        user = User.query.filter_by(username=username).first()
        if user:
            return render_template('homepageindex.html', error='Usuário já existe')
        else:
            new_user = User(username=username)
            new_user.set_password(password)
            db.session.add(new_user)
            db.session.commit()
            session["username"] = username
            return redirect(url_for('dashboard'))
    return render_template('homepageindex.html')


    #*caso contrário, redirecionar para a página de login com uma mensagem de erro,pois não existe o usuário no bd



#*Painel route
@app.route('/dashboard')
def dashboard():
    if 'username' in session:
        user = User.query.filter_by(username=session["username"]).first()
        return render_template('dashboard.html', username=session["username"], user=user)
    return redirect(url_for("login"))
#*Logout route
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))
