import customtkinter as ctk

class BudgetsScreen(ctk.CTkFrame):
    """ Builds the budgets screen """
    def __init__(self, parent, controller):
            super().__init__(parent)
            self.controller = controller