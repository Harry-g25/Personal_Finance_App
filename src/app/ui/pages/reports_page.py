import customtkinter as ctk

class ReportsScreen(ctk.CTkFrame):
    """ Builds the reports screen """
    def __init__(self, parent, controller):
            super().__init__(parent)
            self.controller = controller