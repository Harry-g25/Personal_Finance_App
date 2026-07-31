import customtkinter as ctk

class AccountsScreen(ctk.CTkFrame):
    """ Builds the accounts screen """
    def __init__(self, parent, controller):
            super().__init__(parent)
            self.controller = controller