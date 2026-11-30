from models import db
from sqlalchemy.orm import sessionmaker

def get_db_session():
    Session = sessionmaker(bind=db)
    session = Session()
    return session
    
