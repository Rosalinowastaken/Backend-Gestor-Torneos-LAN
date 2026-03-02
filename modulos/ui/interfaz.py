import tkinter as tk
from tkinter import ttk

from modules.ui.buscador import BuscadorTorneo
from modules.ui.creador import CreacionTorneo
from modules.ui.registro import RegistroUsuario
from modules.ui.scoreboard import ScoreboardTab



class Interfaz(ttk.Notebook):
    def __init__(self, parent):
        super().__init__(parent)

        self.pack(fill="both", expand=True)
        
        self.scoreboard_tab = ScoreboardTab(self)
        self.add(self.scoreboard_tab, text="Scoreboard")

        self.buscador_torneo_tab = BuscadorTorneo(self)
        self.add(self.buscador_torneo_tab, text="Buscador de Torneos")

        self.creacion_torneo_tab = CreacionTorneo(self)
        self.add(self.creacion_torneo_tab, text="Crear Torneo")

        self.registro_usuario_tab = RegistroUsuario(self)
        self.add(self.registro_usuario_tab, text="Registro de Usuario")