import customtkinter as ctk
from PIL import Image
from pathlib import Path
from tkinter import messagebox
import app.config.settings as settings
import app.utils.json_helpers as json_helpers 
from app.ui.components.components import create_input, create_button, create_checkbox
from app.utils.micro_helpers import show_password
from app.utils.password_hash import check_password
from app.repositories.account_repository import get_password

class LoginScreen(ctk.CTkFrame):
    """ Builds the Login Screen """
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        self.configure(
            fg_color=settings.BACKGROUND
        )
        
        project_root = Path(__file__).resolve().parents[4]
        image_path = project_root / "assets" / "images" / "logo.png"

        image = Image.open(image_path)
        
        self.logo = ctk.CTkImage(
            light_image=image,
            dark_image=image,
            size=(150, 150)
        )

        self.frame = ctk.CTkFrame(self, 
                                fg_color=settings.PRIMARY,
                                )
        self.frame.place(relx=0.5, rely=0.5, anchor="c")
        self.frame.propagate(True)
        
        self.image_label = ctk.CTkLabel(
                    self.frame,
                    image=self.logo,
                    text=""
                )
        self.image_label.pack(pady=(20,10))
        
        self.title_label = ctk.CTkLabel(self.frame, 
                                        text="Personal Finance Hub", 
                                        font=(settings.FONT, 24, "bold"),
                                        text_color=settings.TEXT,
                                        )
        self.title_label.pack(pady=(10,20), padx=20)
        
        self.inputs_frame = ctk.CTkFrame(self.frame,
                                        fg_color=settings.PRIMARY,
                                        )
        self.inputs_frame.pack()
        
        self.components = {}
        
        self.components["password"] = create_input(self.inputs_frame, "Password", "password", show="*")
        self.components["check_password"] = create_checkbox(self.inputs_frame, "Show Password", pack_kwargs={"pady":10}, command=lambda: show_password(self.components["check_password"], self.components["password"]))
        self.components["enter_button"] = create_button(self.inputs_frame, text="Login", command=self._handle_login)
        self.components["quick_login"] = create_button(self.inputs_frame, text="Quick Login", command=lambda: self.controller.show_frame("dashboard"), fg_color="green")

        self.components["enter_button"].pack(anchor="c", pady=20)
        self.components["quick_login"].pack(anchor="c", pady=(0, 20))
        

    def _handle_login(self):
        """ A method to handle login process for login page """
        password = self.components["password"].get().strip()
        
        file_path = "src/app/config/user_settings.json"
        
        load_settings = json_helpers.load_json_file(file_path)
        
        logged_in_user = load_settings.get("logged_in_user")
        
        stored_password = get_password(logged_in_user)
        
        if stored_password is None: 
            messagebox.showerror("Login Error", "Invalid username or password.")
            return
        
        if not check_password(stored_password,password):
            messagebox.showerror("Login Error", "Invalid username or password.")
            return
        
        self.controller.show_frame("dashboard")
    