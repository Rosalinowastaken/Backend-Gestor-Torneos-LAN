


from datetime import date, datetime


class User():

    def __init__(self, name: str, surname: str, email: str, birthdate: date, id: int = None, created_at: datetime = None):
        self.id = id
        self.name = name
        self.surname = surname
        self.email = email
        self.birthdate = birthdate
        self.created_at = created_at

    @classmethod
    def from_dict(cls, user_dict):
        if user_dict is None:
            return None

        id = user_dict.get('id')
        name = user_dict.get('name')
        surname = user_dict.get('surname')
        email = user_dict.get('email')
        birthdate = user_dict.get('birthdate')
        created_at = user_dict.get('created_at')

        return cls(name, surname, email, birthdate, id, created_at)