from main import app
from flask import render_template

#Página Inicial
@app.route("/")
def homepage():
    return render_template("index.html")

# Círculo de Proporção
@app.route("/instrumentos/circulo-de-proporcao")
def circulo_proporcao():
    return render_template("circulo_proporcao.html")

#Promptuário
@app.route("/instrumentos/promptuario")
def promptuario():
    return render_template("promptuario.html")

# Quadrante de Figueiredo
@app.route("/instrumentos/quadrante-figueiredo")
def quadrante_figueiredo():
    return render_template("quadrante_figueiredo.html")

#Tabuleiro de Xadrez
@app.route("/instrumentos/tabuleiro_xadrez")
def tabuleiro_xadrez():
    return render_template("tabuleiro_xadrez.html")