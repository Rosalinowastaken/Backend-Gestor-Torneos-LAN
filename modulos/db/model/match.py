


import json


class Match:
    def __init__(self, tournament_id: int, team1_ids: list, team2_ids: list, result: str = None, id: int = None):
        self.id = id
        self.tournament_id = tournament_id
        self.team1_ids = team1_ids
        self.team2_ids = team2_ids
        self.result = result

    @classmethod
    def from_dict(cls, match_dict):
        if match_dict is None:
            return None

        try:
            id = match_dict.get('id')
            tournament_id = match_dict.get('tournament_id')
            team1_ids_json = match_dict.get('team1_ids')
            team2_ids_json = match_dict.get('team2_ids')
            result = match_dict.get('result')

            team1_ids = json.loads(team1_ids_json) if team1_ids_json else None
            team2_ids = json.loads(team2_ids_json) if team2_ids_json else None

            return cls(tournament_id, team1_ids, team2_ids, result, id)
        except (json.JSONDecodeError, TypeError) as e:
            print(f"Error creating Match from dictionary: {e}")
            return None
