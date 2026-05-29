from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('estoque.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db()
    produtos = conn.execute("SELECT * FROM produtos").fetchall()
    conn.close()
    return render_template('index.html', produtos=produtos)

@app.route('/adicionar', methods=['POST'])
def adicionar():
    conn = get_db()
    conn.execute("INSERT INTO produtos (nome, descricao, quantidade) VALUES (?, ?, ?)",
                 (request.form['nome'], request.form['descricao'], request.form['quantidade']))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/remover/<int:id>')
def remover(id):
    conn = get_db()
    conn.execute("DELETE FROM produtos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
