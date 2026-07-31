import customtkinter as ctk

class SettingsScreen(ctk.CTkFrame):
    """ Builds the settings screen """
    def __init__(self, parent, controller):
            super().__init__(parent)
            self.controller = controller