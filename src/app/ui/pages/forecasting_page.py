import customtkinter as ctk

class ForecastingScreen(ctk.CTkFrame):
    """ Builds the forecasting screen """
    def __init__(self, parent, controller):
            super().__init__(parent)
            self.controller = controller