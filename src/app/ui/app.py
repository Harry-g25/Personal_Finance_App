""" Creates Main Application Graphical User Interface. And handles frame switching """
from pathlib import Path
import customtkinter as ctk
from app.ui.pages.login_page import LoginScreen
from app.ui.pages.dashboard_page import DashBoard
from app.ui.pages.accounts_page import AccountsScreen
from app.ui.pages.transactions_page import TransactionsScreen
from app.ui.pages.budgets_page import BudgetsScreen
from app.ui.pages.reports_page import ReportsScreen
from app.ui.pages.forecasting_page import ForecastingScreen
from app.ui.pages.settings_page import SettingsScreen
from app.ui.pages.startup_page import StartUp
import app.config.settings as settings
import app.utils.json_helpers as json_helper

PROJECT_ROOT = Path(__file__).resolve().parents[3]
APP_ICON_PATH = PROJECT_ROOT / "assets" / "icons" / "favicon.ico"

class App(ctk.CTk):
    """ Builds the main GUI window """
    def __init__(self):
        super().__init__()
        
        user_settings = json_helper.load_json_file(settings.user_settings_path)
        username = user_settings["logged_in_user"]
        theme = user_settings["theme"]
        
        self.title(f"{settings.APP_NAME} | {username}")
        self.iconbitmap(str(APP_ICON_PATH))
        
        width = settings.WINDOW_WIDTH
        height = settings.WINDOW_HEIGHT
        
        self.geometry(f"{width}x{height}")
        
        ctk.set_appearance_mode(theme)
        
        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        
        screens = {
            "startscreen": StartUp,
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
        
        initial_login = user_settings["first_login"]
        
        if initial_login == True:
            self.show_frame("startscreen")
        else: 
            self.show_frame("login")
    
    def show_frame(self, screen_name):
        frame = self.frames[screen_name]
        frame.tkraise()
