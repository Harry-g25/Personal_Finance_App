import customtkinter as ctk
from PIL import Image
from pathlib import Path
import app.config.settings as settings

class LoginScreen(ctk.CTkFrame):
    """ Builds the Login Screen """
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        project_root = Path(__file__).resolve().parents[4]
        image_path = project_root / "assets" / "images" / "logo.png"

        image = Image.open(image_path)

        self.logo = ctk.CTkImage(
            light_image=image,
            dark_image=image,
            size=(150, 150)
        )

        self.image_label = ctk.CTkLabel(
            self,
            image=self.logo,
            text=""
        )
        self.image_label.pack(pady=10)
        
        self.title_label = ctk.CTkLabel(self, 
                                        text="Personal Finance Hub", 
                                        font=(settings.FONT, 28, "bold"),
                                        text_color="lightblue"
                                        )
        self.title_label.pack(pady=10)
        
        self.password_label = ctk.CTkLabel(self, 
                                        text="Password", 
                                        font=(settings.FONT, 14),
                                        )
        self.password_label.pack(anchor="c")
        
        self.password_entry = ctk.CTkEntry(self, 
                                        placeholder_text="password",
                                        )
        self.password_entry.pack()
        
        self.checkbox = ctk.CTkCheckBox(self, 
                                        text="Show Password",
                                        checkbox_height= 16,
                                        checkbox_width= 16,
                                        )
        self.checkbox.pack(pady=10)
        
        self.button = ctk.CTkButton(self, 
                                    text="Enter",
                                    font=(settings.FONT, 12, "bold"),
                                    )
        self.button.pack(pady=10)
        
        self.button2 = ctk.CTkButton(self, 
                                    text="Quick Enter",
                                    fg_color="green", 
                                    font=(settings.FONT, 12, "bold"),
                                    command=lambda: self.controller.show_frame("dashboard"),
                                    )
        self.button2.pack(pady=10)