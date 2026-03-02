import datetime
import re
import tkinter as tk
from tkcalendar import Calendar
from modules.manager import AppManager
from modules.ui.utils import crear_entrada, crear_etiqueta, crear_boton, COLORES, FUENTES, crear_mail_input

class RegistroUsuario(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORES["fondo"])

        content_frame = tk.Frame(self, bg=COLORES["fondo"])
        content_frame.pack(fill="both", expand=True)

        crear_etiqueta(content_frame, "Registro de Usuario", fuente=FUENTES["titulo"])

        crear_etiqueta(content_frame, "Nombre:")
        self.nombre_input = crear_entrada(content_frame, required=True)

        crear_etiqueta(content_frame, "Apellido:")
        self.apellido_input = crear_entrada(content_frame, required=True)

        crear_etiqueta(content_frame, "Correo electrónico:")
        (self.email_input, self.email_valido) = crear_mail_input(content_frame)

        today = datetime.date.today()
        min_18_years_ago = today.replace(year=today.year - 18)

        crear_etiqueta(content_frame, "Fecha de nacimiento:")

        # Calendario con fecha máxima de hace 18 años
        self.cal = Calendar(
            content_frame, 
            selectmode='day',
            year=min_18_years_ago.year,
            month=min_18_years_ago.month,
            day=min_18_years_ago.day,
            maxdate=min_18_years_ago
        )
        self.cal.pack(pady=20)

        crear_boton(content_frame, "Registrar Usuario", comando=self.registrar_usuario)

    def registrar_usuario(self):
        nombre = self.nombre_input.get()
        apellido = self.apellido_input.get()
        email = self.email_input.get()
        birthdate = self.cal.selection_get()

        if self.email_valido and nombre and apellido and birthdate:
            AppManager().register_user(name=nombre, surname=apellido, email=email, birthdate=birthdate)
        else:
            print("Error en el registro del usuario. Verifique los datos ingresados.")

        