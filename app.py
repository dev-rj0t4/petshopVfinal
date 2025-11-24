from flask import Flask, request, render_template
import mysql.connector

app = Flask(__name__)

# CONEXÃO COM O BANCO
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="483699",
    database="petshop2"
)
cursor = conexao.cursor()

cursor.execute("SHOW TABLES;")
print("Tabelas vistas pelo Flask:", cursor.fetchall())

# HOME
@app.route('/')
def home():
    return render_template("index.html")

# PRODUTOS
@app.route('/produtos')
def produtos():
    return render_template("produtos.html")

# CONTATO
@app.route('/contato')
def contato():
    return render_template("contato.html")

@app.route('/galeria')
def galeria():
    return render_template('galeria.html')

@app.route('/tosa')
def tosa():
    return render_template('tosa.html')

@app.route('/racao')
def racao():
    return render_template('racao.html')

@app.route('/limpeza')
def limpeza():
    return render_template('limpeza.html')

@app.route('/cadastrar_newsletter', methods=['POST'])
def cadastrar_newsletter():
    email = request.form['email_news']
    cursor.execute("INSERT INTO newsletter (email) VALUES (%s)", (email,))
    conexao.commit()
    return "Cadastro realizado com sucesso!"


# RECEBER FORMULÁRIO
@app.route('/enviar', methods=['POST'])
def enviar():
    nome = request.form['nome']
    email = request.form['email']
    telefone = request.form['telefone']
    mensagem = request.form['mensagem']

    sql = "INSERT INTO contatos (nome, email, telefone, mensagem) VALUES (%s, %s, %s, %s)"
    valores = (nome, email, telefone, mensagem)

    cursor.execute(sql, valores)
    conexao.commit()

    return "<h2>Mensagem enviada com sucesso!</h2>"

if __name__ == "__main__":
    app.run(debug=True)
