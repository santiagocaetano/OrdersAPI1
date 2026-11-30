from models import db
from sqlalchemy.orm import sessionmaker

def get_session():
    # Abrir uma sessão
    Session = sessionmaker(bind=db)
    session = Session()
    return session
    session.close()
    