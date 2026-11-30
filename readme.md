# bibliotecas de aplicação
pip install fastapi uvicorn sqlalchemy passlib[crypt] python-jose[cryptography] python-dotenv python-multipart

# Executar a aplicação
uvicorn main:app --reload

# Modulo para migrar classes para a base de dados
pip install alembic
alembic init alembic

# Configurações alembic
No ficheiro alembic.ini, alterar o caminho da base de dados (sqlalchemy.url)
No ficheiro env.py, importar a variavel base
import sys
import os
sys.path.append(os.path.abspath(os,patg.join(os.path.dirname(__file__,)"..")))

Ainda no ficheiro env.py, antes da linha target_metadata:
from models import base
target_metadata = Base.metadata

# Criar o ficheiro de migração
alembic revision --autogenerate -m "nome_migracao"

# Executar a migração
alembic upgrade head

# Dependências
# É uma função que vai ser passada com parâmetro  
# para outra função  