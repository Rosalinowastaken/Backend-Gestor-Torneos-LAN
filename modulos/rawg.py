import os
import requests

from modules.singleton import ThreadSafeSingleton

RAWG_IO_API_URL = "https://api.rawg.io/api/"

class RawgIO(metaclass=ThreadSafeSingleton):

    def __init__(self, api_key=None):
        if not api_key:
            api_key = os.getenv('RAWG_IO_API_KEY')

        self.base_url = RAWG_IO_API_URL
        self.api_key = api_key

    def search_games(self, query, page_size=10, page=1):
        try:
            url = f"{self.base_url}games?key={self.api_key}&search={query}&page_size={page_size}&page={page}"
            response = requests.get(url)
            response.raise_for_status()

            data = response.json()
            return data.get("results")

        except requests.exceptions.RequestException as e:
            print(f"Error searching games: {e}")
            return None

    def get_game_by_id(self, game_id):
        try:
            url = f"{self.base_url}games/{game_id}?key={self.api_key}"
            response = requests.get(url)
            response.raise_for_status()

            return response.json()

        except requests.exceptions.RequestException as e:
            print(f"Error getting game details: {e}")
            return None