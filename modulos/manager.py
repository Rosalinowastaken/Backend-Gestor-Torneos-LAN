from datetime import date
import os
from threading import Thread
import requests

from modules.db.db import DBConnection
from modules.db.model.tournament import Tournament
from modules.db.model.user import User
from modules.mail import MailClient
from modules.pdf.pdf import PdfCreator
from modules.singleton import ThreadSafeSingleton



class AppManager(metaclass=ThreadSafeSingleton):

    def register_user(self, name: str, surname: str, email: str, birthdate: date):
        user = User(name=name, surname=surname, email=email, birthdate=birthdate)

        register_thread = Thread(target=self._register_user, args=(user,))
        register_thread.start()

    def _register_user(self, user: User):
        DBConnection().users.create(user=user)

        pdf = PdfCreator().generate_from_dict(template_name='user_registration', info_dict=user.__dict__)

        MailClient().send_mail(subject=f"Bienvenido a Lan Party Organizer {user.name}!", body=f"Gracias por registrarte!", to=user.email, pdfs=[{'registration.pdf': pdf}])

    def create_tournament(self, name: str, date: date, coords: str, game_id: int, image):
        tournament = Tournament(name=name, date=date, location=coords, game_id=game_id)

        tournament_thread = Thread(target=self._create_tournament, args=(tournament, image))
        tournament_thread.start()

    def _create_tournament(self, tournament: Tournament, image):
        DBConnection().tournaments.create(tournament=tournament)

        pdf = PdfCreator().generate_from_dict(template_name='tournament_created', info_dict={ 'tournament': tournament.__dict__, 'map_image': image })

        for user in DBConnection().users.get_all():
            MailClient().send_mail(subject=f"Nuevo torneo disponible, {user.name}!", body=f"Aquí tienes la información sobre el torneo!", to=user.email, pdfs=[{'tournament.pdf': pdf}])

        