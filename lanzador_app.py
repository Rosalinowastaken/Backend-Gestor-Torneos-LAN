from dotenv import load_dotenv

import tkinter as tk
from async_tkinter_loop import async_mainloop

from modules.pdf.pdf import PdfCreator
from modules.ui.interfaz import Interfaz


class LanApp(tk.Tk):

    def __init__(self):
        print("Starting Lan Organizer!")
        super().__init__()

        load_dotenv(override=True)

        # UI setup
        self.title("Organizador de torneos LAN")
        self.geometry("800x600")

        # Configura la ventana para que se redimensione
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.interfaz_tab = Interfaz(self)
        self.interfaz_tab.grid(row=0, column=0, sticky="nsew")  # Esto asegura que el Frame ocupe toda la ventana


    def run(self):
        async_mainloop(self)

    
    def send_user_summary(self, user_id):
        # user_data = gather_user_summary_data(, user_id)
        # self.pdf_creator.generate_from_dict('user_summary', user_data, 'user_summary')
        # self.mail_client.send_mail('Results', 'Hola', user_data['email'], ['user_summary.pdf'])
        pass
        

if __name__ == "__main__":
    app = LanApp()
    app.run()