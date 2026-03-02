import tkinter as tk

from modules.db.db import DBConnection
from modules.ui.utils import COLORES, FUENTES, crear_boton, crear_etiqueta



class BuscadorTorneo(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORES["fondo"])

        content_frame = tk.Frame(self, bg=COLORES["fondo"])
        content_frame.pack(fill="both", expand=True)

        crear_etiqueta(content_frame, "Buscador de Torneos", fuente=FUENTES["titulo"])

        self.input_busqueda = tk.Entry(content_frame, font=FUENTES["etiqueta"], bg="white", fg=COLORES["texto"])
        self.input_busqueda.pack(pady=10)

        crear_boton(content_frame, "Buscar Torneo", comando=self.buscar_torneo)

        self.resultado_label = tk.Label(content_frame, text="", font=FUENTES["etiqueta"], bg=COLORES["fondo"])
        self.resultado_label.pack(pady=10)

    def buscar_torneo(self):
        texto = self.input_busqueda.get().strip()

        if texto:
            # Llamar a la función de búsqueda en la base de datos
            torneos_filtrados = DBConnection().tournaments.search_by_name(texto)

            if torneos_filtrados:
                resultado = "\n".join([f"Torneo: {t.name} | Fecha: {t.date} | Ubicación: {t.location}" for t in torneos_filtrados])
            else:
                resultado = "No se encontraron torneos con ese nombre."

            self.resultado_label.config(text=resultado)
        else:
            self.resultado_label.config(text="Por favor, ingresa un nombre de torneo.")