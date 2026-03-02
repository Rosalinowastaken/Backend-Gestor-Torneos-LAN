import re
import tkinter as tk

from modules.mail import validate_email

COLORES = {
    "primario": "#685f97",
    "secundario": "#ad9fea",
    "fondo_notebook": "#2d2645",
    "fondo": "#f1d9ed",
    "texto": "#120907"
}


FUENTES = {
    "titulo": ("Arial", 22, "bold"),
    "etiqueta": ("Arial", 18),
    "boton": ("Arial", 18, "bold")
}

def crear_etiqueta(padre, texto, fuente=FUENTES["etiqueta"], color=COLORES["texto"]):
    etiqueta = tk.Label(padre, text=texto, font=fuente, fg=color, bg=COLORES["fondo"])
    etiqueta.pack(fill="x", padx=10, pady=5)
    return etiqueta

def crear_boton(padre, texto, comando, fuente=FUENTES["boton"], color=COLORES["primario"]):
    boton = tk.Button(padre, text=texto, font=fuente, fg="white", bg=color, command=comando)
    boton.pack(padx=10, pady=10)
    return boton


def crear_entrada(padre, required=False, fuente=FUENTES["etiqueta"], color=COLORES["primario"]):
    entrada = tk.Entry(padre, font=fuente)
    entrada.pack(pady=5)

    if required:
        def validate_empty(event=None):
            if not entrada.get():
                entrada.config(bg="red")
            else:
                entrada.config(bg="white")

        entrada.bind("<FocusOut>", validate_empty)
        entrada.bind("<KeyRelease>", validate_empty)

    return entrada

def crear_mail_input(padre, fuente=FUENTES["etiqueta"], color=COLORES["primario"]):
    email_input = tk.Entry(padre, font=fuente)
    email_input.pack(padx=10, pady=10)

    email_hint = tk.Label(padre, text="", fg="gray", bg=COLORES["fondo"], font=("Arial", 12))
    email_hint.pack(padx=10, pady=5)

    email_valid = tk.BooleanVar(value=False)

    def validate_email_input(event=None):
        email = email_input.get()
        if validate_email(email):
            email_input.config(bg="white")
            email_hint.config(text="Correo electrónico válido")
            email_valid.set(True)
        else:
            email_input.config(bg="red")
            email_hint.config(text="Formato inválido")
            email_valid.set(False)

    email_input.bind("<FocusOut>", validate_email_input)
    email_input.bind("<KeyRelease>", validate_email_input)

    return email_input, email_valid