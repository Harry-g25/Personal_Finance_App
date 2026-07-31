import customtkinter as ctk

class StartUp(ctk.CTkFrame):
    """ Builds the start up screen """
    def __init__(self, parent, controller):
            super().__init__(parent)
            self.controller = controller
            
            label = ctk.CTkLabel(self, 
                                text="Start Up Screen!"
                                )
            label.pack()