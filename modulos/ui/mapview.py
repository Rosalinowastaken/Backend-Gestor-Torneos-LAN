import base64
from io import BytesIO
import tkinter as tk
from tkintermapview import AsyncTkinterMapView

from PIL import Image, ImageGrab


class MapView(tk.Frame):
    def __init__(self, parent, initial_position, initial_zoom=10):
        super().__init__(parent)

        self.map_widget = AsyncTkinterMapView(self, width=800, height=600)
        self.map_widget.pack(fill="both", expand=True)

        self.map_widget.set_tile_server("https://mt0.google.com/vt/lyrs=m&hl=en&x={x}&y={y}&z={z}&s=Ga", max_zoom=22)  # google normal

        if initial_position:
            self.map_widget.set_position(deg_x=initial_position['lat'], deg_y=initial_position['lon'])
        self.map_widget.set_zoom(initial_zoom)

    def set_position(self, latitude, longitude):
        self.map_widget.set_position(latitude, longitude)

    def set_zoom(self, zoom):
        self.map_widget.set_zoom(zoom)

    def add_marker(self, latitude, longitude, text=None):
        self.map_widget.set_marker(latitude, longitude, text=text)

    def bind_click(self, command):
        self.map_widget.add_left_click_map_command(command)

    # No funciona
    def generate_map_image(self):
        try:
            self.map_widget.set_zoom(15)

            x = self.winfo_rootx()
            y = self.winfo_rooty()
            x1 = x + self.winfo_width()
            y1 = y + self.winfo_height()
            image = ImageGrab.grab().crop((x, y, x1, y1))

            buffered = BytesIO()
            image.save(buffered, format="PNG")
            encoded_image = base64.b64encode(buffered.getvalue()).decode('utf-8')

            return encoded_image

        except Exception as e:
            print(f"Error generating map image: {e}")
            return None, None