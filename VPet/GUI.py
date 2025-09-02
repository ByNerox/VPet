import tkinter as tk
from tkinter import messagebox, ttk
from VPet import VPet
import os

class PetManager(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pet Manager")
        self.geometry("350x450")
        self.configure(bg="#f0f0f0")

        self.selected_pet = None
        self.all_active_pets = []

        # Titel Label
        title_label = tk.Label(self, text="Pet Manager", font=("Helvetica", 16, "bold"), bg="#f0f0f0")
        title_label.pack(pady=10)

        # Frame für die Pet-Liste und Scrollbar
        list_frame = tk.Frame(self, bg="#f0f0f0")
        list_frame.pack(pady=10, fill=tk.BOTH, expand=True)

        self.pet_listbox = tk.Listbox(list_frame, font=("Helvetica", 12))
        self.pet_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        self.pet_listbox.bind("<<ListboxSelect>>", self.on_pet_select)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.pet_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.pet_listbox.yview)

        # Lade alle Pets aus Assets
        self.load_pets()

        # Eingabefeld für neue Pets
        entry_frame = tk.Frame(self, bg="#f0f0f0")
        entry_frame.pack(pady=10)

        #new_pet_label = tk.Label(entry_frame, text="Neues Pet:", font=("Helvetica", 12), bg="#f0f0f0")
        #new_pet_label.pack(side=tk.LEFT, padx=5)
        
        #self.new_pet_entry = tk.Entry(entry_frame, font=("Helvetica", 12))
        #self.new_pet_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))

        # Buttons Frame
        button_frame = tk.Frame(self, bg="#f0f0f0")
        button_frame.pack(pady=10)

        self.show_button = tk.Button(button_frame, text="VPet Anzeigen", command=self.show_pet, font=("Helvetica", 12))
        self.show_button.pack(fill=tk.X, pady=5)

        self.close_pets_button = tk.Button(button_frame, text="Aktive VPets schließen", command=self.close_pets, font=("Helvetica", 12))
        self.close_pets_button.pack(fill=tk.X, pady=5)

        # self.add_button = tk.Button(button_frame, text="VPet Hinzufügen", command=self.add_pet, font=("Helvetica", 12))
        # self.add_button.pack(fill=tk.X, pady=5)
 
        # self.delete_button = tk.Button(button_frame, text="VPet Löschen", command=self.delete_pet, font=("Helvetica", 12))
        # self.delete_button.pack(fill=tk.X, pady=5)

        self.mainloop()

    # lädt die Pets aus assets
    def load_pets(self):
        self.pet_listbox.delete(0, tk.END)
        if not os.path.exists('assets'):
            os.makedirs('assets')
        for pet in os.listdir('assets'):
            self.pet_listbox.insert(tk.END, pet)

    # gibt das ausgewählte pet an
    def on_pet_select(self, event):
        selected_pet_index = self.pet_listbox.curselection()
        if selected_pet_index:
            self.selected_pet = self.pet_listbox.get(selected_pet_index)
        else:
            self.selected_pet = None

    # zeigt das ausgewählte pet an
    def show_pet(self):
        if self.selected_pet is None:
            messagebox.showerror("Error", "Wähle zuerst ein VPet aus!")
        else:
            self.all_active_pets.append(VPet(self.selected_pet))

    def close_pets(self):
        for pet in self.all_active_pets:
            pet.close_window()
        self.all_active_pets = []

    def add_pet(self):
        pet_name = self.new_pet_entry.get().strip()
        if pet_name:
            pet_path = os.path.join('assets', pet_name)
            if not os.path.exists(pet_path):
                os.makedirs(pet_path)
                self.pet_listbox.insert(tk.END, pet_name)
                self.new_pet_entry.delete(0, tk.END)
                messagebox.showinfo("Success", f"VPet '{pet_name}' wurde hinzugefügt!")
            else:
                messagebox.showerror("Error", f"VPet '{pet_name}' existiert bereits!")
        else:
            messagebox.showerror("Error", "Pet Name kann nicht leer sein!")

    def delete_pet(self):
        selected_pet_index = self.pet_listbox.curselection()
        if selected_pet_index:
            pet_name = self.pet_listbox.get(selected_pet_index)
            pet_path = os.path.join('assets', pet_name)
            if os.path.exists(pet_path):
                for root, dirs, files in os.walk(pet_path, topdown=False):
                    for name in files:
                        os.remove(os.path.join(root, name))
                    for name in dirs:
                        os.rmdir(os.path.join(root, name))
                os.rmdir(pet_path)
                self.pet_listbox.delete(selected_pet_index)
                messagebox.showinfo("Success", f"Pet '{pet_name}' deleted!")
            else:
                messagebox.showerror("Error", f"Pet '{pet_name}' does not exist!")
        else:
            messagebox.showerror("Error", "No pet selected!")

if __name__ == "__main__":
    PetManager()