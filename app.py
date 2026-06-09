from flask import Flask

app = Flask(__name__)

@app.route("/enviar", methods=["POST"])
def enviar():
    nome = request.form["nome"]
    email = request.form["email"] 
    return f"Recebido: {nome}, {email}"





app.run(debug=True)
