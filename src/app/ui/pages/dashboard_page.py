import customtkinter as ctk

class DashBoard(ctk.CTkFrame):
    """ Builds the Dashboard screen """
    def __init__(self, parent, controller):
            super().__init__(parent)
            self.controller = controller