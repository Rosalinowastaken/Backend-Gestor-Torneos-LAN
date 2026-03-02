
from tkcalendar import Calendar
from datetime import date
import tkinter as tk
from tkinter import ttk

from modules.manager import AppManager
from modules.ui.mapview import MapView
from modules.ui.utils import crear_entrada, crear_etiqueta, crear_boton, COLORES, FUENTES
from modules.rawg import RawgIO

class CreacionTorneo(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORES["fondo"])

        self.coord = None
        self.game_id = None

        content_frame = tk.Frame(self, bg=COLORES["fondo"])
        content_frame.pack(fill="both", expand=True)

        crear_etiqueta(content_frame, "Crear Torneo", fuente=FUENTES["titulo"])

        self.nombre_label = crear_etiqueta(content_frame, "Nombre del Torneo:")
        self.nombre_input = crear_entrada(content_frame)

        crear_etiqueta(content_frame, "Fecha:")

        today = date.today()

        # Calendario con fecha minima de hoy
        self.cal = Calendar(
            content_frame, 
            selectmode='day',
            year=today.year,
            month=today.month,
            day=today.day,
            mindate=today
        )
        self.cal.pack(pady=20)

        self.search_term = tk.StringVar()
        self.search_entry = tk.Entry(content_frame, textvariable=self.search_term, font=FUENTES["etiqueta"])
        self.search_entry.pack(pady=5)

        self.search_results = tk.Listbox(content_frame, font=FUENTES["etiqueta"])
        self.search_results.pack(pady=5)

        self.searched_games = []

        self.search_term.trace_add("write", callback=self.update_game_list)

        self.search_results.bind("<<ListboxSelect>>", self.on_game_selection)

        crear_boton(content_frame, "Crear Torneo", comando=self.crear_torneo)

        # Coordenadas del IES Villablanca
        self.map = MapView(self, initial_position={'lat': 40.40588121941523, 'lon': -3.6003892448025945})
        self.map.pack()

        self.map.bind_click(command=self.on_map_click)

    def update_game_list(self, var_name, index, mode):
        search_term = self.search_term.get()
        if search_term:
            results = RawgIO().search_games(search_term)
            self.search_results.delete(0, tk.END)
            self.searched_games = []
            if results:
                for result in results:
                    self.search_results.insert(tk.END, result["name"])
                    self.searched_games.append(result['id'])
            else:
                self.search_results.insert(tk.END, "No se encontraron resultados.")

    def on_game_selection(self, event):
            selection = self.search_results.curselection()
            if selection:
                self.game_id = self.searched_games[selection[0]]

    def on_map_click(self, coordinates):
        self.coord = coordinates

    def crear_torneo(self):
        nombre = self.nombre_input.get()
        date = self.cal.selection_get()

        image = self.map.generate_map_image()

        if nombre and self.coord and self.game_id and date:
            print(f"Torneo '{nombre}' creado exitosamente. Coordenadas: {self.coord}. ID del juego: {self.game_id}")
            AppManager().create_tournament(nombre, date, self.coord, self.game_id, image)
        else:
            if not self.coord:
                print("Error: No se han seleccionado coordenadas para el torneo.")
            if not self.game_id:
                print("Error: No se ha seleccionado un juego para el torneo.")