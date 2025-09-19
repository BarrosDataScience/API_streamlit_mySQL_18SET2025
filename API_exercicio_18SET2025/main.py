# pip install flask_sqlalchemy
# Permite a conexao da API com o banco de dados
# Flask - permite a criação de API com Python
# Response e Request -> Requisição
from flask import Flask, Response, request
from flask_sqlalchemy import SQLAlchemy
import json

app = Flask('carros')

# Rastrear as modificações realizadas 
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True

# Configuração de conexão com o banco
# %40 -> faz o papel do @
# 1 - Usuario (root) 2- Senha (senai%40134) 3 - localhost (127.0.0.1) 4- nome do banco
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Senai%40134@127.0.0.1/db_carro'
# pip install pymysql
mybd = SQLAlchemy(app)

# Classe para definir o modelo dos dados que correspondem a tabela do banco de dados
class Carros(mybd.Model):
    __tablename__ = 'tb_carro'
    id_carro = mybd.Column(mybd.Integer, primary_key=True)
    marca = mybd.Column(mybd.String(255))
    modelo = mybd.Column(mybd.String(255))
    ano = mybd.Column(mybd.String(255))
    cor = mybd.Column(mybd.String(255))
    valor = mybd.Column(mybd.String(255))
    numero_Vendas = mybd.Column(mybd.String(255))

# Esse metodo to_json vai ser usado para converter o objeto em json
    def to_json(self):
        return {
            "id_carro": self.id_carro,
            "marca": self.marca,
            "modelo": self.modelo,
            "ano": self.ano,
            "valor": float(self.valor),
            "cor": self.cor,
            "numero_Vendas": self.numero_Vendas
        }
        
#  ----------------------------------------------
# METODO 1 - GET
@app.route('/carros', methods=['GET'])
def seleciona_carro():
    carro_selecionado = Carros.query.all()
    # Executa uma consulta no banco de dados (SELECT * FROM tb_carros)
    carro_json = [carro.to_json() 
                  for carro in carro_selecionado]
    
    return gera_resposta(200, carro_json, 'Carros Retornados!')

# ------------------------------------------------
# METODO 2 - GET (POR ID)
@app.route('/carros/<id_carro_pam>', methods=['GET'])
def seleciona_carro_id(id_carro_pam):
    carro_selecionado = Carros.query.filter_by(id_carro = id_carro_pam).first()
    # SELECT * FROM tb_carro WHERE id_carro = 5
    carro_json = carro_selecionado.to_json()

    return gera_resposta(200, carro_json, 'Carro encontrado!')

#----------------------------------
# MÉTODO 3 - POST
@app.route('/carro', methods = ['POST'])
def criar_carro():
    requisicao = request.get_json()

    try:
        carro = Carros(
            id_carro = requisicao['id_carro'],
            marca = requisicao['marca'],
            modelo = requisicao['modelo'],
            ano = requisicao['ano'],
            cor = requisicao['cor'],
            valor = requisicao['valor'],
            numero_Vendas = requisicao['numero_Vendas']
        )

        mybd.session.add(carro)
        # Adiciona ao banco de dados

        mybd.session.commit()
        # Salva as alterações no banco de dados

        return gera_resposta(201, carro.to_json(), 'Criado com Sucesso!')
    
    except Exception as e:
        print('Erro', e)
        return gera_resposta(400, {}, 'Erro ao Cadastrar!')




        #-----------------------------
# RESPOSTA PADRÃO
    # - status (200,201)
    # nome do conteudo
    # conteudo
    # mensagem (opcional)
def gera_resposta(status,conteudo, mensagem=False):
    body = {}
    body['Lista de Carro'] = conteudo

    if(mensagem):
        body['Recadinho'] = mensagem

    return Response(json.dumps(body), status=status, mimetype='application/json')
# Dumps - Converste o dicionario criado (body) em Json (json.dumps)


app.run(port=5000, host='localhost', debug=True)

