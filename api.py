from flask import Flask, jsonify, request
import json

app = Flask(__name__)


def carregar():
    with open('animais.json', 'r') as f:
        return json.load(f)


def salvar(animais):
    with open('animais.json', 'w') as f:
        json.dump(animais, f, indent=4)


@app.get('/animais/<int:id>') #localhost/animais/1
def get_animais_pr_id(id):
    animais = carregar()


    for animal in animais:
        if animal.get('id') == id:
            return jsonify(animal), 200
    return jsonify({"mensagem": "Animal não encontrado"}),


@app.post("/animais")
def criar_animais():
    dados = request.json


    if not dados.get('nome'):
        return jsonify({"mensagem": "Campo nome Obrigatorio"}), 400
   
    if not dados.get('especies'):
        return jsonify({"mensagem": "Campo especies Obrigatorio"}), 400
   
    tipos_validos = ['cachorro', 'gato', 'peixe', 'passaro']
    if dados.get('especies') not in tipos_validos:
            return jsonify({"mensagem": "Especie do animal inválido"}), 422
   
    if not dados.get('idade'):
        return jsonify({"mensagem": "Campo idade Obrigatorio"}), 400
   
    if not dados.get('abrigo'):
        return jsonify({"mensagem": "Campo abrigo Obrigatorio"}), 400




    with open("animais.json", "r") as f: #puxar os arquivos json
        animais = json.load(f)




        animais.append(dados)
       
    with open("animais.json", "w") as f:
        json.dump(animais, f, indent=4)




    resposta = {
        "mensagem": "animais cadastrados com sucesso!"
    }
    return jsonify(resposta)












@app.get("/")
def home():                             # metodo get
    return "API de adoção de animais"  #Retorna uma mensagem inicial da API








@app.get("/animais")                   #Lista todos os animais disponíveis para adoção
def listar_animais():  
    with open("animais.json", "r") as f: #puxar os arquivos json
        animais = json.load(f)
                       # metodo get
    return jsonify(animais)








@app.get("/animais/<int:id>")           #Retorna os dados de um animal específico com base no ID
def ver_animal(id):              
    with open("animais.json", "r") as f: #puxar os arquivos json
        animais = json.load(f)           # metodo get




    for animal in animais:
        if animal["id"] == id:  
            return jsonify(animal)




    return {"erro": "Animal não encontrado"}         #caso o id seja invalido, dai aparece essa mensagem




app.run(debug=True)




[
    {
        "id": 1,
        "nome": "Thor",
        "especies": "cachorro",
        "idade": 2,
        "abrigo": "1"
    },
    {
        "id": 2,
        "nome": "Mimi",
        "especies": "gato",
        "idade": 1,
        "abrigo": "2"
    },
    {
        "id": 3,
        "nome": "Pingo",
        "especies": "passaro",
        "idade": 1,
        "abrigo": "3"
    },
    {
        "id": 4,
        "nome": "Nemo",
        "especies": "peixe",
        "idade": 2,
        "abrigo": "4"


    }
]




from flask import Flask, jsonify, request
import json




app = Flask(__name__)


def carregar_animais():
    with open('animais.json', 'r') as f:
        return json.load(f)


def salvar_animais(animais):
    with open('animais.json', 'w') as f:
        json.dump(animais, f, indent=4)


@app.get('/animais/<int:id>') #localhost/animais/1
def get_animais_pr_id(id):
    animais = carregar_animais()


    for animal in animais:
        if animal.get('id') == id:
            return jsonify(animal), 200
    return jsonify({"mensagem": "Animal não encontrado"}),


def carregar_usuarios():
    with open('usuarios.json', 'r') as f:
        return json.load(f)


def salvar_usuarios(usuarios):
    with open('usuarios.json', 'w') as f:
        json.dump(usuarios, f, indent=4)


@app.get('/usuarios/<int:id>') #localhost/animais/1
def get_usuarios_pr_id(id):
    usuarios = carregar_usuarios()


    for usuario in usuarios:
        if usuario.get('id') == id:
            return jsonify(usuario), 200
    return jsonify({"mensagem": "Usuario não encontrado"}),




@app.post("/animais")
def criar_animais():
    dados = request.json


    if not dados.get('nome'):
        return jsonify({"mensagem": "Campo nome Obrigatorio"}), 400
   
    if not dados.get('especies'):
        return jsonify({"mensagem": "Campo especies Obrigatorio"}), 400
   
    tipos_validos = ['cachorro', 'gato', 'peixe', 'passaro']
    if dados.get('especies') not in tipos_validos:
            return jsonify({"mensagem": "Especie do animal inválido"}), 422
   
    if not dados.get('idade'):
        return jsonify({"mensagem": "Campo idade Obrigatorio"}), 400
   
    if not dados.get('abrigo'):
        return jsonify({"mensagem": "Campo abrigo Obrigatorio"}), 400




    with open("animais.json", "r") as f: #puxar os arquivos json
        animais = json.load(f)




        animais.append(dados)
       
    with open("animais.json", "w") as f:
        json.dump(animais, f, indent=4)




    resposta = {
        "mensagem": "animais cadastrados com sucesso!"
    }
    return jsonify(resposta)












@app.get("/")
def home():                             # metodo get
    return "API de adoção de animais"  #Retorna uma mensagem inicial da API








@app.get("/animais")                   #Lista todos os animais disponíveis para adoção
def listar_animais():  
    with open("animais.json", "r") as f: #puxar os arquivos json
        animais = json.load(f)
                       # metodo get
    return jsonify(animais)








@app.get("/animais/<int:id>")           #Retorna os dados de um animal específico com base no ID
def ver_animal(id):              
    with open("animais.json", "r") as f: #puxar os arquivos json
        animais = json.load(f)           # metodo get




    for animal in animais:
        if animal["id"] == id:  
            return jsonify(animal)




    return {"erro": "Animal não encontrado"}         #caso o id seja invalido, dai aparece essa mensagem




@app.get("/animais")           
def ver_animal():               
        animais = carregar()

        tipo = request.args.get("tipo")  #http://localhost..../animais?tipo=A
        urgencia = request.args.get("urgencia")

        resultado = []
    
        for animal in animais:
            if tipo and animais.get("tipo") != tipo:
                continue
            resultado.append(animal)
        return jsonify(resultado), 200


app.run(debug=True)