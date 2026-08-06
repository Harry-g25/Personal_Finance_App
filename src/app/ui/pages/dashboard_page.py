import customtkinter as ctk
from app.config import settings
from app.ui.components.components import create_button, create_label

class DashBoard(ctk.CTkFrame):
    """ Builds the Dashboard screen """
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        self.configure(fg_color=settings.BACKGROUND)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        self.header = ctk.CTkFrame(self, 
                            fg_color=settings.PRIMARY, 
                            )
        self.header.grid_columnconfigure(0, weight=1)
        self.header.grid(row=0, column=0, sticky="ew", pady=(12,0), padx=10)
        
        ctk.CTkLabel(self.header, 
                            text="My Dashboard",
                            font=(settings.FONT, 20, "bold"),
                            text_color=settings.TEXT,
                            
                            ).grid(row=0, column=0, sticky="w", pady=12, padx=16)
        
        ctk.CTkButton(self.header, 
                    text="Settings",
                    fg_color=settings.SECONDARY, 
                    hover_color=settings.BACKGROUND,
                    font=(settings.FONT, 14, "bold"),
                    text_color=settings.TEXT,
                    width=110,
                    height=32,
                    ).grid(row=0, column=1, pady=12, padx=16)
        
        self.body = ctk.CTkFrame(self,
                            fg_color=settings.BACKGROUND, 
                            width=200,
                            )
        self.body.grid(row=1, column=0, sticky="nsew", pady=10, padx=10)
        self.body.grid_columnconfigure(0, weight=1)
        self.body.grid_columnconfigure(0, weight=0, minsize=160)
        self.body.grid_rowconfigure(0, weight=1)
        
        self.sidebar = ctk.CTkFrame(self.body,
                            fg_color=settings.PRIMARY,
                            )
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=(0,8), pady=0)
        
        ctk.CTkLabel(self.sidebar,
                    text="Navigation",
                    font=(settings.FONT, 12, "bold"),
                    text_color=settings.TEXT,
                    ).pack(padx=16, pady=(20,12), anchor="w")
        
        contents = ctk.CTkFrame(self.body, 
                            fg_color=settings.BACKGROUND, 
                            
                            )
        contents.grid(row=0, column=1, sticky="nsew", padx=(8,0), pady=0)
        contents.grid_columnconfigure(0, weight=1)
        contents.grid_rowconfigure(0, weight=1)
        
        self.components = {}
        
        #* Sidebar Components 
        self.components["sidebar_label"] = create
        self.components["accounts_button"] = create_button(self.sidebar, text="Accounts", command=None, width=160)
        self.components["accounts_button"].pack(pady=6, padx=10)
        self.components["transactions_button"] = create_button(self.sidebar, text="Transactions", command=None, width=160)
        self.components["transactions_button"].pack(pady=6, padx=10)
        
        