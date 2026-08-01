import customtkinter as ctk
from PIL import Image
from pathlib import Path
import app.config.settings as settings
from app.ui.components import create_input, create_checkbox, create_combobox, create_button
from app.data import currencies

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
            size=(100, 100)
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
        label_2.pack(pady=(40,10))
        
        self.inputs_frame_2 = ctk.CTkFrame(self.right_frame,
                                                fg_color=settings.PRIMARY,
                                                )
        self.inputs_frame_2.pack()
        
        
        self.components = {}
        
        #* Left Side Components
        
        self.components["username"] = create_input(self.inputs_frame, "Username", "username")
        self.components["password"] = create_input(self.inputs_frame, "Password", "password")
        self.components["check_1"] = create_checkbox(self.inputs_frame, "Show Password")
        self.components["repeat_password"] = create_input(self.inputs_frame, "Repeat Password", "repeat password")
        self.components["check_2"] = create_checkbox(self.inputs_frame, "Show Password")
        
        #* Right Side Components
        
        self.components["theme"] = create_combobox(self.inputs_frame_2, "Choose Theme", ["dark", "light", "system"])
        self.components["countries"] = create_combobox(self.inputs_frame_2, "Choose Country", currencies.COUNTRIES)
        self.components["currency"] = create_combobox(self.inputs_frame_2, "Choose Currency", currencies.CURRENCY_NAMES)
        self.components["download_button"] = create_button(self.inputs_frame_2, "Download Template CSV", settings.BACKGROUND, settings.SECONDARY, (20, 5))
        self.components["import_button"] = create_button(self.inputs_frame_2, "Import CSV", settings.BACKGROUND, settings.SECONDARY, 5)
        self.components["enter_button"] = create_button(self.inputs_frame_2, "Enter Hub", settings.SECONDARY, settings.BACKGROUND, (40,0))
    
    def _handle_enter(self):
        """ Handles logic for enter button """
