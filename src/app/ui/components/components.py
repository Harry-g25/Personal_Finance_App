import customtkinter as ctk
import app.config.settings as settings

def create_input(master, label_name, placeholder, **kwargs):
    """ Creates a styled label and entry widget """
    
    label = ctk.CTkLabel(master, 
                        text=label_name,
                        font=(settings.FONT, settings.FONT_SIZE, "bold"),
                        text_color=settings.TEXT, 
                        )
    label.pack(anchor="w")
    
    entry = ctk.CTkEntry(master, 
                        placeholder_text=placeholder, 
                        fg_color=settings.BACKGROUND,
                        placeholder_text_color=settings.TEXT, 
                        text_color=settings.TEXT,
                        border_width=1, 
                        border_color=settings.SECONDARY,
                        width=200,
                        height=30,
                        )
    entry.pack(pady=(0,5))
    
    return entry

def create_checkbox(master, text):
    """ Creates a styled checkbox widget """

    checkbox = ctk.CTkCheckBox(master, 
                            text=str(text),
                            checkbox_height=16,
                            checkbox_width=16,
                            corner_radius=100,
                            border_width=1,
                            fg_color=settings.SECONDARY, 
                            hover_color=settings.SECONDARY,
                            border_color=settings.SECONDARY,
                            text_color=settings.TEXT,
                            )
    checkbox.pack(anchor="w", pady=(5,5), padx=(5,0))
    
    return checkbox

def create_combobox(master, label_name, values):
    """ Create a styled combobox widget """
    
    label = ctk.CTkLabel(master, 
                            text=label_name,
                            font=(settings.FONT, settings.FONT_SIZE, "bold"),
                            text_color=settings.TEXT, 
                            )
    label.pack(anchor="w")
    
    combobox = ctk.CTkComboBox(master, 
                            values=values, 
                            fg_color=settings.BACKGROUND,
                            border_color=settings.SECONDARY,
                            border_width=1, 
                            dropdown_fg_color=settings.BACKGROUND, 
                            button_color=settings.SECONDARY, 
                            dropdown_hover_color=settings.PRIMARY,
                            button_hover_color=settings.BACKGROUND, 
                            font=(settings.FONT, settings.FONT_SIZE),
                            dropdown_font=(settings.FONT, settings.FONT_SIZE),
                            text_color=settings.TEXT, 
                            width=200, 
                            height=30,
                            )
    combobox.pack(pady=(0,5), fill="x")
    
    return combobox

def create_button(master, text, fg_color, hover_color, width, pady=None, command=None, anchor=None): 
    """ Creates a styled button widget """
    
    button = ctk.CTkButton(master, 
                        text=text,
                        fg_color=fg_color,
                        hover_color=hover_color,
                        font=(settings.FONT, 12, "bold"),
                        width=width, 
                        height=30,
                        command=command, 
                        )
    button.pack(pady=pady, anchor=anchor)
    
    return button