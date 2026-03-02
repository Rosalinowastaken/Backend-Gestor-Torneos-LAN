from dataclasses import dataclass
from ast import Match
import json
import os
from dotenv import load_dotenv
import mysql.connector


from modules.db.model.tournament import Tournament
from modules.db.model.user import User
from modules.singleton import ThreadSafeSingleton


@dataclass
class DBLoginData():
    host: str
    port: str
    user: str
    password: str
    database: str


class DBConnection(metaclass=ThreadSafeSingleton):

    def __init__(self, login_data: DBLoginData=None):
        if not login_data:
            login_data = DBLoginData(
                host = os.getenv('MYSQL_HOST'),
                port = os.getenv('MYSQL_PORT'),
                user = os.getenv('MYSQL_USER'),
                password = os.getenv('MYSQL_PASSWORD'),
                database = os.getenv('MYSQL_DATABASE')
            )

        self.conn = None
        self.conn = mysql.connector.connect(
            port=login_data.port,
            host=login_data.host,
            user=login_data.user,
            password=login_data.password,
            database=login_data.database,
        )

        if self.conn:
            print('Connected!')
        else:
            print('Error connecting!')

        
        self.users = self.Users(self)
        self.tournaments = self.Tournaments(self)
        self.matches = self.Matches(self)

    class Users:
        def __init__(self, db_connection):
            self.db_connection = db_connection

        def exists(self, email):
            try:
                cursor = self.db_connection.conn.cursor()
                sql = "SELECT 1 FROM Users WHERE email = %s"
                cursor.execute(sql, (email,))
                result = cursor.fetchone()
                return result is not None
            except mysql.connector.Error as err:
                print(f"Error checking user existence: {err}")
                return False
            finally:
                if cursor:
                    cursor.close()

        def create(self, user: User):
            if self.exists(user.email):
                return False

            try:
                cursor = self.db_connection.conn.cursor()

                sql = """
                    INSERT INTO Users (name, surname, email, birthdate)
                    VALUES (%s, %s, %s, %s)
                """
                values = (user.name, user.surname, user.email, user.birthdate)

                cursor.execute(sql, values)
                self.db_connection.conn.commit()

                user.id = cursor.lastrowid
                return True

            except mysql.connector.Error as err:
                self.db_connection.conn.rollback()
                print(f"Error creating user: {err}")
                raise  # Re-raise after rollback
            finally:
                if cursor:
                    cursor.close()

        def get(self, user_id):
            try:
                cursor = self.db_connection.conn.cursor(dictionary=True)
                sql = "SELECT * FROM Users WHERE id = %s"
                cursor.execute(sql, (user_id,))
                user_data = cursor.fetchone()
                return User.from_dict(user_data)  # Handle None case
            finally:
                if cursor:
                    cursor.close()

        def get_all(self):
            try:
                cursor = self.db_connection.conn.cursor(dictionary=True)
                cursor.execute("SELECT * FROM Users")
                users = []
                for user_data in cursor.fetchall():
                    user = User.from_dict(user_data)
                    if user:
                        users.append(user)
                return users
            finally:
                if cursor:
                    cursor.close()


        
        def get_summary(self, user_id):
            try:
                user = self.get_user(user_id)
                if not user:
                    print(f"User with ID {user_id} not found.")
                    return None
                
                victories = self.get_victories(user_id)

                user_summary_data = {
                    "user": {
                        "name": user.name,
                        "surname": user.surname,
                        "email": user.email,
                        "birthdate": user.birthdate.strftime("%Y-%m-%d") if user.birthdate else "N/A"
                    },
                    "victories": victories
                }

                return user_summary_data

            except Exception as e:
                print(f"Error gathering user summary data: {e}")
                return None


        def get_victories(self, user_id):
            victories = []
            try:
                cursor = self.db_connection.conn.cursor(dictionary=True)

                sql = """
                    SELECT 
                        T.name AS tournament_name,
                        M.id AS match_id,
                        M.team1_ids,
                        M.team2_ids,
                        M.result AS result
                    FROM Matches AS M
                    JOIN Tournaments AS T ON M.tournament_id = T.id
                    WHERE JSON_CONTAINS(M.team1_ids, CAST(%s AS JSON))  -- Check if user is in team1
                       OR JSON_CONTAINS(M.team2_ids, CAST(%s AS JSON))  -- Check if user is in team2
                """
                cursor.execute(sql, (user_id, user_id))

                for row in cursor.fetchall():
                    team1_ids = json.loads(row["team1_ids"])
                    team2_ids = json.loads(row["team2_ids"])

                    user_team = "team1" if user_id in team1_ids else "team2"

                    if user_team == "team1":
                        teammates = [self.get_user_name(id) for id in team1_ids if id!= user_id]
                        opponents = [self.get_user_name(id) for id in team2_ids]
                    else:
                        teammates = [self.get_user_name(id) for id in team2_ids if id!= user_id]
                        opponents = [self.get_user_name(id) for id in team1_ids]

                    victory = {
                        "tournament_name": row["tournament_name"],
                        "match_id": row["match_id"],
                        "teammates": teammates,
                        "opponents": opponents,
                        "result": row["result"]
                    }
                    victories.append(victory)

                return victories

            except Exception as e:
                print(f"Error fetching user victories: {e}")
                return


        def get_user_name(self, user_id):
            try:
                user = self.db_connection.get_user(user_id)
                if user:
                    return f"{user.name} {user.surname}"
                else:
                    return None

            except Exception as e:
                print(f"Error getting user name: {e}")
                return None

    class Tournaments:
        def __init__(self, db_connection):
            self.db_connection = db_connection

        def create(self, tournament: Tournament):
            try:
                cursor = self.db_connection.conn.cursor()
                sql = """
                    INSERT INTO Tournaments (name, date, location, game_id)
                    VALUES (%s, %s, %s, %s)
                """
                values = (tournament.name, tournament.date, str(tournament.location), tournament.game_id)
                print(values)
                cursor.execute(sql, values)
                self.db_connection.conn.commit()

                tournament.id = cursor.lastrowid
                return True

            except mysql.connector.Error as err:
                self.db_connection.conn.rollback()
                print(f"Error creating tournament: {err}")
                return False
            finally:
                if cursor:
                    cursor.close()

        def get(self, tournament_id):
            try:
                cursor = self.db_connection.conn.cursor(dictionary=True)
                sql = "SELECT * FROM Tournaments WHERE id = %s"
                cursor.execute(sql, (tournament_id,))
                tournament_data = cursor.fetchone()
                return Tournament.from_dict(tournament_data)
            finally:
                if cursor:
                    cursor.close()

        def list(self):
            try:
                cursor = self.db_connection.conn.cursor(dictionary=True)
                cursor.execute("SELECT * FROM Tournaments")
                tournaments = []
                for tournament_data in cursor.fetchall():
                    tournament = Tournament.from_dict(tournament_data)
                    if tournament:
                        tournaments.append(tournament)
                return tournaments
            finally:
                if cursor:
                    cursor.close()


        def search_by_name(self, name):
            try:
                cursor = self.db_connection.conn.cursor(dictionary=True)
                sql = "SELECT * FROM Tournaments WHERE name LIKE %s"
                cursor.execute(sql, ('%' + name + '%',))  # Usamos % para buscar cualquier coincidencia parcial
                tournaments_data = cursor.fetchall()

                tournaments = []
                for tournament_data in tournaments_data:
                    tournament = Tournament.from_dict(tournament_data)
                    tournaments.append(tournament)

                return tournaments
            except mysql.connector.Error as err:
                print(f"Error searching tournaments: {err}")
                return []
            finally:
                if cursor:
                    cursor.close()

    class Matches:
        def __init__(self, db_connection):
            self.db_connection = db_connection

        def create(self, match: Match):
            try:
                cursor = self.db_connection.conn.cursor()
                sql = """
                    INSERT INTO Matches (tournament_id, team1_ids, team2_ids, result)
                    VALUES (%s, %s, %s, %s)
                """

                team1_ids_json = json.dumps(match.team1_ids)
                team2_ids_json = json.dumps(match.team2_ids)

                values = (match.tournament_id, team1_ids_json, team2_ids_json, match.result)

                cursor.execute(sql, values)
                self.db_connection.conn.commit()
                match.id = cursor.lastrowid
                return True

            except mysql.connector.Error as err:
                self.db_connection.conn.rollback()
                print(f"Error creating match: {err}")
                return False
            finally:
                if cursor:
                    cursor.close()

        def get(self, match_id):
            try:
                cursor = self.db_connection.conn.cursor(dictionary=True)
                sql = "SELECT * FROM Matches WHERE id = %s"
                cursor.execute(sql, (match_id,))
                match_data = cursor.fetchone()
                return Match.from_dict(match_data)
            finally:
                if cursor:
                    cursor.close()

        def list(self, tournament_id=None):
            try:
                cursor = self.db_connection.conn.cursor(dictionary=True)
                sql = "SELECT * FROM Matches"
                if tournament_id:
                    sql += " WHERE tournament_id = %s"
                    cursor.execute(sql, (tournament_id,))
                else:
                    cursor.execute(sql)
                matches = []
                for match_data in cursor.fetchall():
                    match = Match.from_dict(match_data)
                    if match:
                        matches.append(match)
                return matches
            finally:
                if cursor:
                    cursor.close()

    def close(self):
        if self.conn:
            self.conn.close()

    def __del__(self):
        self.close()