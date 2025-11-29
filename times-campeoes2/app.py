from flask import Flask, request, jsonify

# --- Classes POO (Mantidas do código anterior) ---

class Campeao:
    """Representa um time campeão em uma edição específica."""
    def __init__(self, ano, time, campeonato):
        self.ano = ano
        self.time = time
        self.campeonato = campeonato

    def to_dict(self):
        """Retorna os dados do campeão como um dicionário (para JSON)."""
        return {
            'ano': self.ano,
            'time': self.time,
            'campeonato': self.campeonato
        }

class Campeonato:
    """Gerencia uma lista de campeões com métodos CRUD."""
    def __init__(self, nome, dados_iniciais):
        self.nome = nome
        self.campeoes = {}
        # Carrega dados iniciais
        for ano, time, camp in dados_iniciais:
            self.campeoes[ano] = Campeao(ano, time, camp)

    # O método POST agora retorna o objeto ou uma mensagem de erro
    def POST(self, ano, time, campeonato):
        if ano in self.campeoes:
            return {"erro": f"Já existe um campeão registrado para o ano {ano}."}, 409 # Código 409 Conflict
        
        novo_campeao = Campeao(ano, time, campeonato)
        self.campeoes[ano] = novo_campeao
        return novo_campeao.to_dict(), 201 # Código 201 Created

    # O método GET agora retorna a lista ou um único objeto
    def GET(self, ano=None):
        if ano is None:
            # Retorna todos, ordenados por ano
            lista_ordenada = sorted([c.to_dict() for c in self.campeoes.values()], key=lambda c: c['ano'], reverse=True)
            return lista_ordenada, 200 # Código 200 OK
        else:
            campeao = self.campeoes.get(ano)
            if campeao:
                return campeao.to_dict(), 200
            else:
                return {"erro": f"Campeão do ano {ano} não encontrado."}, 404 # Código 404 Not Found

    # O método PUT agora retorna o objeto atualizado ou erro
    def PUT(self, ano, novo_time):
        if ano in self.campeoes:
            self.campeoes[ano].time = novo_time
            return self.campeoes[ano].to_dict(), 200
        else:
            return {"erro": f"Não é possível atualizar. Campeão do ano {ano} não encontrado."}, 404

    # O método DELETE agora retorna sucesso ou erro
    def DELETE(self, ano):
        if ano in self.campeoes:
            self.campeoes.pop(ano)
            return {"mensagem": f"Campeão do ano {ano} removido com sucesso."}, 200
        else:
            return {"erro": f"Não é possível remover. Campeão do ano {ano} não encontrado."}, 404

# --- Dados dos Últimos 10 Campeões (Carregamento) ---

dados_libertadores = [
    (2024, "Botafogo (BRA)", "Libertadores"), (2023, "Fluminense (BRA)", "Libertadores"), 
    (2022, "Flamengo (BRA)", "Libertadores"), (2021, "Palmeiras (BRA)", "Libertadores"),
    (2020, "Palmeiras (BRA)", "Libertadores"), (2019, "Flamengo (BRA)", "Libertadores"),
    (2018, "River Plate (ARG)", "Libertadores"), (2017, "Grêmio (BRA)", "Libertadores"),
    (2016, "Atlético Nacional (COL)", "Libertadores"), (2015, "River Plate (ARG)", "Libertadores"),
]

dados_champions = [
    (2025, "Real Madrid (ESP)", "Champions League"), (2024, "Real Madrid (ESP)", "Champions League"), 
    (2023, "Manchester City (ING)", "Champions League"), (2022, "Real Madrid (ESP)", "Champions League"),
    (2021, "Chelsea (ING)", "Champions League"), (2020, "Bayern de Munique (ALE)", "Champions League"),
    (2019, "Liverpool (ING)", "Champions League"), (2018, "Real Madrid (ESP)", "Champions League"),
    (2017, "Real Madrid (ESP)", "Champions League"), (2016, "Real Madrid (ESP)", "Champions League"),
]

# Instanciando os objetos (repositórios de dados)
libertadores_repo = Campeonato("Copa Libertadores da América", dados_libertadores)
champions_repo = Campeonato("UEFA Champions League", dados_champions)

# --- Configuração do Flask (Endpoints da API) ---

app = Flask(__name__)

# Função auxiliar para manipular as requisições
def manipular_campeonato(repo):
    ano = request.view_args.get('ano', None)
    metodo = request.method

    if metodo == 'GET':
        resultado, status = repo.GET(ano)
    elif metodo == 'POST':
        if not request.json or 'time' not in request.json:
            return jsonify({"erro": "Dados inválidos ou incompletos no corpo da requisição."}), 400 # 400 Bad Request
        
        # O ano é fornecido no corpo do POST (ou no URL para RESTful estrito, mas simplificamos aqui)
        data = request.json
        # Para POST, precisamos do ano, time e o campeonato (que já está no objeto repo)
        resultado, status = repo.POST(data.get('ano', None), data['time'], repo.nome)
        
    elif metodo == 'PUT':
        if not request.json or 'time' not in request.json:
            return jsonify({"erro": "Dados inválidos ou incompletos no corpo da requisição (precisa de 'time')."}), 400
        
        # PUT só funciona se o ano for fornecido no URL
        if ano is None:
             return jsonify({"erro": "PUT requer que o ano seja especificado na URL."}), 405 # 405 Method Not Allowed
             
        resultado, status = repo.PUT(ano, request.json['time'])
        
    elif metodo == 'DELETE':
        # DELETE só funciona se o ano for fornecido no URL
        if ano is None:
             return jsonify({"erro": "DELETE requer que o ano seja especificado na URL."}), 405
             
        resultado, status = repo.DELETE(ano)

    return jsonify(resultado), status

# Definição das Rotas

# Rotas para Libertadores
@app.route('/libertadores/', defaults={'ano': None}, methods=['GET', 'POST'])
@app.route('/libertadores/<int:ano>', methods=['GET', 'PUT', 'DELETE'])
def libertadores_endpoint(ano):
    # Passamos o objeto 'libertadores_repo' para a função manipuladora
    return manipular_campeonato(libertadores_repo)

# Rotas para Champions League
@app.route('/champions/', defaults={'ano': None}, methods=['GET', 'POST'])
@app.route('/champions/<int:ano>', methods=['GET', 'PUT', 'DELETE'])
def champions_endpoint(ano):
    # Passamos o objeto 'champions_repo' para a função manipuladora
    return manipular_campeonato(champions_repo)

# --- Execução do Servidor ---

if __name__ == '__main__':
    print("\n🚀 Servidor Flask iniciado! Acesse http://127.0.0.1:5000/ no seu navegador.")
    print("----------------------------------------------------------------------")
    print("Instruções de uso:")
    print("GET (Todos): Acesse http://127.0.0.1:5000/libertadores/")
    print("GET (Um): Acesse http://127.0.0.1:5000/libertadores/2024")
    print("POST, PUT e DELETE devem ser feitos via terminal (cURL) ou ferramenta específica.")
    print("----------------------------------------------------------------------")
    app.run(debug=True)