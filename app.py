# Importa as funções necessárias do Flask
from flask import Flask, render_template, request, redirect, url_for

# Importanto a biblioteca do mysql
import mysql.connector

# Cria o aplicativo Flask
app = Flask(__name__)

# Configurando a conexão do banco de dados MySQL
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        port="3306",
        user="root",
        password="senai",
        database="bdprodutos"
    )


# --------------------------------------------------------
# Rotas da nossa aplicação
# --------------------------------------------------------
@app.route('/')
def index():    
    return render_template("index.html")
# --------------------------------------------------------
# Rotas de produtos
# --------------------------------------------------------

@app.route('/produtos/cadastrar', methods=["GET", "POST"])
def cadastarProduto():
    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        preco = request.form["preco"]
        fabricante = request.form["fabricante"]

        try:
            conn = get_connection()
            cursor = conn.cursor()

            sql = """
                INSERT INTO tbprodutos (nome, descricao, preco, fabricante)
                VALUES (%s, %s, %s, %s)
            """

            valores = (nome, descricao, preco, fabricante)

            cursor.execute(sql, valores)
            conn.commit()
            conn.close()

            #Exibe alert e redireciona via JavaScript
            return """
                <script>
                    alert("Produto cadastrado com sucesso!");
                    window.location.href = "/produtos/cadastrar";
                </script>
            """
        
        except Exception as e:
            return f"""
                <script>
                    alert("Erro ao cadastrar produto: {str(e)}");
                    window.ihistory.back();
                </script>
            """
        
    else: 
        # Exibe o formulário normalmente
       return render_template("produtos/cadastrar.html")
        

    #-----------------------------------------------------------
    # Inicia o servidor Flask se rodar o arquivo direto
    # -----------------------------------------------------------
if __name__ == "__main__":
    app.run(port=80,debug=True)
