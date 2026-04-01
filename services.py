from models import User
from db import SessionLocal
from sqlalchemy import select

def create_user(name: str, email: str):

    with SessionLocal() as session:

        user = User(name=name, email=email)
        session.add(user)
        session.commit()



def get_single_user(user_id: int):
    with SessionLocal() as session:
        user = session.get(User, user_id)
        return user
    

def get_all_users():

    with SessionLocal() as session:

        stmt = select(User)
        users = session.scalars(stmt).all()
        return users
    

def update_user(user_id:int, new_email:str):

    with SessionLocal() as session:

        user = session.get(User, user_id)

        if user:
            user.email = new_email
            session.commit()
            return user
        else:
            return None


def delete_user(user_id:int):

    with SessionLocal() as session:

        user = session.get(User, user_id)

        if user:
            session.delete(user)
            session.commit()
            return True
        else:
            return False