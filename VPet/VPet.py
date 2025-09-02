import tkinter as tk
from random import uniform, choice
from win32api import GetMonitorInfo, MonitorFromPoint
import os
import json

monitor_info = GetMonitorInfo(MonitorFromPoint((0, 0)))
work_area = monitor_info.get('Work')
screen_width = work_area[2]
screen_height = work_area[3]

class VPet(tk.Toplevel):  # Änderung zu Toplevel, um mehrere Fenster zu unterstützen
    def __init__(self, petName):
        super().__init__()

        self.petName = petName
        self.categories = {}
        self.delay_data = self.load_delay_data()
        self.state_delays = {}

        folder_delay_mapping = self.get_folder_delay_mapping()
        for category in folder_delay_mapping:
            self.create_and_load_category(category, folder_delay_mapping[category])

        self.state = "idle"
        self.i_frame = 0
        
        self.label = tk.Label(self, image=self.categories[self.state][0], bg='green')
        self.label.pack()

        self.x = int(screen_width * uniform(0.1, 0.9))
        self.y = screen_height - 62

        self.resizable(False, False)
        self.overrideredirect(True)
        self.attributes('-topmost', True)
        self.wm_attributes('-transparentcolor', 'green')
        #self.bind("<F4>", self.close_window)

        self.geometry(f"84x64+{self.x}+{self.y}")
        self.after(1, self.update)

    def close_window(self):
        self.destroy()

    def load_delay_data(self):
        directory_path = os.path.join('assets', self.petName,'delay_config.json')
        # Lade die JSON-Datei und extrahiere die Delay-Werte
        with open(directory_path, 'r') as json_file:
            delay_data = json.load(json_file)
        return delay_data.get('Delay', {})
    
    def get_folder_delay_mapping(self):
        # Verzeichnis, das durchsucht werden soll
        directory_path = os.path.join('assets', self.petName)

        # Dictionary, um die Ordnernamen und ihre Delay-Werte zu speichern
        folder_delay_mapping = {}

        # Durchlaufen aller Einträge im Verzeichnis
        for entry in os.listdir(directory_path):
            entry_path = os.path.join(directory_path, entry)
            if os.path.isdir(entry_path):  # Überprüfen, ob der Eintrag ein Verzeichnis ist
                # Verzögerungswert für diesen Ordner aus der JSON-Datei abrufen
                delay_value = self.delay_data.get(entry, None)
                # Hinzufügen des Ordnernamens als Schlüssel und des Delay-Werts als Wert zum Dictionary
                if delay_value is not None:
                    folder_delay_mapping[entry] = delay_value

        return folder_delay_mapping

    def create_and_load_category(self, name, delay):
        path = os.path.join('assets', self.petName, name)
        if not os.path.exists(path):
            os.makedirs(path)
        
        images = []
        for filename in os.listdir(path):
            if filename.endswith(".png"):
                image_path = os.path.join(path, filename)
                image = tk.PhotoImage(file=image_path)
                images.append(image)
        
        self.categories[name] = images
        self.state_delays[name] = delay

    def get_random_state(self):
        return choice(list(self.categories.keys()))

    def animate(self):
        images = self.categories[self.state]
        if self.i_frame < len(images) - 1:
            self.i_frame += 1
        else:
            self.i_frame = 0
            self.state = self.get_random_state()
        return self.i_frame

    def update(self):
        self.i_frame = self.animate()
        
        if self.state == "walking_left" and self.x > 0:
            self.x -= 3
        elif self.state == "walking_right" and self.x < (screen_width - 72):
            self.x += 3

        self.geometry(f'88x64+{self.x}+{self.y}')
        self.label.configure(image=self.categories[self.state][self.i_frame])
        self.after(self.state_delays[self.state], self.update)
