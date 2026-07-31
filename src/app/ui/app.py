""" This file creates and handles the main GUI of the application """
from pathlib import Path
import os
import customtkinter as ctk
from app.ui.pages.login_page import LoginScreen
from app.ui.pages.dashboard_page import DashBoard
from app.ui.pages.accounts_page import AccountsScreen
from app.ui.pages.transactions_page import TransactionsScreen
from app.ui.pages.budgets_page import BudgetsScreen
from app.ui.pages.reports_page import ReportsScreen
from app.ui.pages.forecasting_page import ForecastingScreen
from app.ui.pages.settings_page import SettingsScreen
import app.config.settings as settings

PROJECT_ROOT = Path(__file__).resolve().parents[3]
APP_ICON_PATH = PROJECT_ROOT / "assets" / "icons" / "favicon.ico"

class App(ctk.CTk):
    """ Builds the main GUI window """
    def __init__(self):
        super().__init__()
        
        username = "Harry"
        
        self.title(f"Personal Finance Hub | {username}")
        self.iconbitmap(str(APP_ICON_PATH))
        
        width = settings.WINDOW_WIDTH
        height = settings.WINDOW_HEIGHT
        
        self.geometry(f"{width}x{height}")
        
        ctk.set_appearance_mode(settings.DEFAULT_THEME)
        
        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        
        screens = {
            "login": LoginScreen,
            "dashboard": DashBoard, 
            "accounts": AccountsScreen, 
            "transactions": TransactionsScreen, 
            "budgets": BudgetsScreen,
            "forecasting": ForecastingScreen, 
            "reports": ReportsScreen,
            "settings": SettingsScreen, 
        }
        
        for name, screen_class in screens.items():
            frame = screen_class(self.container, self)
            self.frames[name] = frame
            frame.grid(row=0, column=0, sticky="nsew")
            
        self.show_frame("login")
    
    def show_frame(self, screen_name):
        frame = self.frames[screen_name]
        frame.tkraise()