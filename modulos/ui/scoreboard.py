import tkinter as tk
from modules.db.db import DBConnection
from modules.ui.utils import crear_etiqueta, crear_boton, COLORES, FUENTES


class ScoreboardTab(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORES["fondo"])

        content_frame = tk.Frame(self, bg=COLORES["fondo"])
        content_frame.pack(fill="both", expand=True)

        crear_etiqueta(content_frame, "Scoreboard de Torneos", fuente=FUENTES["titulo"])

        # Tabla para mostrar los torneos y puntuaciones
        self.torneo_list = tk.Listbox(content_frame, width=80, height=15, font=FUENTES["etiqueta"])
        self.torneo_list.pack(pady=10)

        # Botones de acción
        crear_boton(content_frame, "Actualizar Scoreboard", comando=self.actualizar_scoreboard)

        # Mostrar los torneos cuando se inicia
        self.mostrar_torneos()

    def mostrar_torneos(self):
        """Muestra todos los torneos en el Listbox."""
        self.torneo_list.delete(0, tk.END)

        # Llamar a la función de base de datos para obtener todos los torneos
        torneos = DBConnection().tournaments.list()

        if torneos:
            for torneo in torneos:
                # Insertar los torneos en el Listbox con su nombre, fecha y ubicación
                self.torneo_list.insert(tk.END, f"Torneo: {torneo.name} | Fecha: {torneo.date} | Ubicación: {torneo.location}")
        else:
            self.torneo_list.insert(tk.END, "No hay torneos disponibles.")

    def actualizar_scoreboard(self):
        """Actualiza el marcador mostrando todos los torneos de la base de datos."""
        self.mostrar_torneos()
