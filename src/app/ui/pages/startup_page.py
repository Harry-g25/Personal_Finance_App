import customtkinter as ctk
from PIL import Image
from pathlib import Path
import pyperclip
from tkinter import messagebox
import app.config.settings as settings
from app.ui.components import create_input, create_checkbox, create_combobox, create_button
from app.data import currencies
import app.utils.password_hash as pass_hash
import app.utils.json_helpers as json_helper
from app.utils.recovery_code_gen import create_recovery_codes, hashed_codes
from app.repositories.account_repository import insert_user
from app.utils.micro_helpers import show_password

class StartUp(ctk.CTkFrame):
    """ Builds the start up screen """
    
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        self.frame = ctk.CTkFrame(self, 
                                fg_color=settings.BACKGROUND,
                                )
        self.frame.pack(anchor="center", fill="both", expand=True)
        
        self.frames_container = ctk.CTkFrame(self.frame,
                                            fg_color=settings.PRIMARY,
                                            )
        self.frames_container.place(relx=0.5, rely=0.5, anchor="center")
        
        frame_width = 450
        frame_height = 500
        
        self.left_frame =ctk.CTkFrame(self.frames_container,
                                    fg_color=settings.PRIMARY,
                                    width=frame_width, 
                                    height=frame_height,
                                    )
        self.left_frame.pack(pady=10, padx=5, side="left")
        self.left_frame.pack_propagate(False)
        
        vertical_border = ctk.CTkFrame(self.frames_container, 
                                    fg_color=settings.SECONDARY,
                                    width=3, 
                                    )
        vertical_border.pack(fill="y", expand=True, side="left", pady=20)
        
        self.right_frame =ctk.CTkFrame(self.frames_container,
                                    fg_color=settings.PRIMARY,
                                    width=frame_width, 
                                    height=frame_height,
                                    )
        self.right_frame.pack(pady=10, padx=5, side="right")
        self.right_frame.pack_propagate(False)
        
        project_root = Path(__file__).resolve().parents[4]
        image_path = project_root / "assets" / "images" / "logo.png"

        image = Image.open(image_path)

        self.logo = ctk.CTkImage(
            light_image=image,
            dark_image=image,
            size=(60, 60)
        )

        self.image_label = ctk.CTkLabel(
            self.left_frame,
            image=self.logo,
            text="", 
        )
        self.image_label.pack(pady=(20,5)) 
        
        self.label = ctk.CTkLabel(self.left_frame, 
                                    text="Welcome, to you're personal finance hub!", 
                                    font=(settings.FONT, 18, "bold"),
                                    text_color=settings.TEXT,
                                    )
        self.label.pack(pady=10)
        
        self.inputs_frame = ctk.CTkFrame(self.left_frame,
                                        fg_color=settings.PRIMARY,
                                        )
        self.inputs_frame.pack()
        
        label_2 = ctk.CTkLabel(self.right_frame, 
                                    text="Default Settings", 
                                    text_color=settings.TEXT, 
                                    font=(settings.FONT, 18, "bold"),
                                    )
        label_2.pack(pady=(20,5))
        
        self.inputs_frame_2 = ctk.CTkFrame(self.right_frame,
                                                fg_color=settings.PRIMARY,
                                                )
        self.inputs_frame_2.pack()
        
        
        self.components = {}
        
        #* Left Side Components
        
        self.components["username"] = create_input(self.inputs_frame, "Username", "username")
        self.components["password"] = create_input(self.inputs_frame, "Password", "password", show="*")
        self.components["check_1"] = create_checkbox(self.inputs_frame, "Show Password", command=lambda: show_password(self.components["check_1"], self.components["password"]))
        self.components["repeat_password"] = create_input(self.inputs_frame, "Repeat Password", "repeat password", show="*")
        self.components["check_2"] = create_checkbox(self.inputs_frame, "Show Password", command=lambda: show_password(self.components["check_2"], self.components["repeat_password"]))
        self.components["create_user"] = create_button(self.inputs_frame, text="Create User", command=self._create_user)
        self.components["create_user"].pack(anchor="c", pady=(40,20))
        
        #* Right Side Components
        
        self.components["theme"] = create_combobox(self.inputs_frame_2, "Choose Theme", ["dark", "light", "system"], 6, 100, None, state="readonly")
        self.components["countries"] = create_combobox(self.inputs_frame_2, "Choose Country", currencies.COUNTRIES, 16, 300, None, state="readonly")
        self.components["currency"] = create_combobox(self.inputs_frame_2, "Choose Currency", currencies.CURRENCY_NAMES, 16, 300, None, state="readonly")
        
        self.codes_label = ctk.CTkLabel(self.inputs_frame_2, 
                                text="Recovery Codes:",
                                font=(settings.FONT, 13, "bold"),
                                text_color=settings.TEXT,
                                )
        self.codes_label.pack(anchor="w")
        
        self.codes_warning_label = ctk.CTkLabel(self.inputs_frame_2, 
                                        text="Warning! Ensure you keep these codes in a safe place.",
                                        font=(settings.FONT, 11),
                                        text_color="red",
                                        width=100,
                                        )
        self.codes_warning_label.pack(anchor="w")
        
        self.components["copy_button"] = create_button(self.inputs_frame_2, text="Copy", width=100, command=self._copy)
        self.components["copy_button"].pack(anchor="e")
        
        self.codes_box = ctk.CTkTextbox(self.inputs_frame_2,
                                        fg_color=settings.BACKGROUND,
                                        height=80,
                                        font=(settings.FONT, 10),
                                        text_color=settings.TEXT,
                                        )
        self.codes_box.pack(fill="x", pady=5)
        self.components["enter_button"] = create_button(self.inputs_frame_2, text="Enter", command=self._handle_enter)
        self.components["enter_button"].pack(anchor="c", pady=(12,20))
    
    def _create_user(self):
        """ Creates user and generate recovery codes """
        username = self.components["username"].get().strip()
        password = self.components["password"].get().strip()
        repeat_password = self.components["repeat_password"].get().strip()
        
        hashed_password = pass_hash.hash_password(password)
        
        if not username: 
            return self._show_error("Username is required.")
        
        if not password: 
            return self._show_error("Password is required.")
        
        if password != repeat_password:
            return self._show_error("Passwords do not match.")
        
        codes = create_recovery_codes()
        hash_codes = hashed_codes(codes)
        self.codes_box.insert("1.0", codes)
        
        insert_user(username, hashed_password, hash_codes)
    
    def _handle_enter(self):
        """ Handles logic for enter button """
        username = self.components["username"].get().strip()
        theme = self.components["theme"].get()
        country = self.components["countries"].get()
        currency = self.components["currency"].get()
        
        if not theme: 
            return self._show_error("You must select a theme")
        
        if not country: 
            return self._show_error("You must select a country")
            
        if not currency: 
            return self._show_error("You must select a currency")
        
        file_path = "src/app/config/user_settings.json"
        
        json_helper.update_json(file_path, "first_login", False)
        json_helper.update_json(file_path, "logged_in_user", username)
        json_helper.update_json(file_path, "theme", theme)
        json_helper.update_json(file_path, "country", country)
        json_helper.update_json(file_path, "currency", currency)
        
        self.controller.show_frame("dashboard")

    def _copy(self):
        """ Copies code box """
        content = self.codes_box.get("1.0", "end-1c")
        if content.strip():
            pyperclip.copy(content)
            self.components["copy_button"].configure(fg_color="green", text="Copied!")

    def _show_error(self, message: str):
        """ Shows a message in a messagebox """
        messagebox.showerror("Setup Error", message, parent=self)