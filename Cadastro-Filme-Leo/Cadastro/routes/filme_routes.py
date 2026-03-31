from flask import Blueprint, request  
from controllers.filme_controllers import get_filmes, create_filme, get_filme_by_id

# Define um Blueprint para as rotas de "Carro"
filme_routes = Blueprint('filme_routes', __name__)  

# Rota para listar todos os carros (GET)
@filme_routes.route('/Filme', methods=['GET'])
def filmes_get():
    return get_filmes()

# Rota para criar um novo carro (POST)
@filme_routes.route('/Filme', methods=['POST'])
def filmes_post():
    return create_filme(request.json)