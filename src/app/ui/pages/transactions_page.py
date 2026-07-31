import customtkinter as ctk

class TransactionsScreen(ctk.CTkFrame):
    """ Builds the transactions screen """
    def __init__(self, parent, controller):
            super().__init__(parent)
            self.controller = controller