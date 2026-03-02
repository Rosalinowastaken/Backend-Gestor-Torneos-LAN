from datetime import date


class Tournament:
    def __init__(self, name: str, date: date, location: str, game_id: int, id: int = None):
        self.id = id
        self.name = name
        self.date = date
        self.location = location
        self.game_id = game_id

    @classmethod
    def from_dict(cls, tournament_dict):
        if tournament_dict is None:
            return None

        try:
            id = tournament_dict.get('id')
            name = tournament_dict.get('name')
            date = tournament_dict.get('date')
            location = tournament_dict.get('location')
            game_id = tournament_dict.get('game_id')

            return cls(name, date, location, game_id, id)
        except (ValueError, TypeError) as e:
            print(f"Error creating Tournament from dictionary: {e}")
            return None