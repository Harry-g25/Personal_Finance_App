import customtkinter as ctk
import app.config.settings as settings
from CTkScrollableDropdownPP import CTkScrollableDropdown

def create_input(master, label_name, placeholder, **kwargs):
    """ Creates a styled label and entry widget """
    
    frame = ctk.CTkFrame(master,
                        fg_color=settings.PRIMARY,
                        )
    frame.pack(pady=0, padx=5) 
    
    label = ctk.CTkLabel(frame, 
                        text=label_name,
                        font=(settings.FONT, settings.FONT_SIZE, "bold"),
                        text_color=settings.TEXT, 
                        )
    label.pack(anchor="w")
    
    entry = ctk.CTkEntry(frame, 
                        placeholder_text=placeholder, 
                        fg_color=settings.BACKGROUND,
                        placeholder_text_color=settings.TEXT, 
                        text_color=settings.TEXT,
                        border_width=1, 
                        border_color=settings.SECONDARY,
                        width=200,
                        height=30,
                        **kwargs,
                        )
    entry.pack(pady=(0,5))  
    
    return entry

def create_checkbox(master, text, pack_kwargs=None, **kwargs):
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
                            **kwargs,
                            )
    
    pack_options = {
        "anchor": "w",
        "pady": 5,
        "padx": (5,0)
    }
    
    if pack_kwargs:
        pack_options.update(pack_kwargs)
    
    checkbox.pack(**pack_options)
    
    return checkbox

def create_combobox(master, label_name, values, items_per_page, height, command=None, pack_kwargs= None, **kwargs):
    """ Create a styled combobox widget """
    
    label = ctk.CTkLabel(master, 
                            text=label_name,
                            font=(settings.FONT, settings.FONT_SIZE, "bold"),
                            text_color=settings.TEXT, 
                            )
    label.pack(anchor="w")
    
    combobox = ctk.CTkComboBox(master, 
                            values=[], 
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
                            **kwargs,
                            )
    
    pack_options = {
        "pady":(0,5), 
        "fill": "x"
    }
    
    if pack_kwargs: 
        pack_options.update(pack_kwargs)
    
    combobox.pack(**pack_options)

    combobox.set("")

    def on_select(value):
        combobox.set(value)
        if command is not None:
            command(value)
    
    dropdown = CTkScrollableDropdown(
        attach=combobox,
        values=values, 
        command=on_select,
        height=height,
        width=220,
        items_per_page=items_per_page,
        pagination=False,
        scrollbar=True,
        fg_color=settings.BACKGROUND,
        button_color=settings.BACKGROUND,
        hover_color=settings.PRIMARY,
        text_color=settings.TEXT,
        font=(settings.FONT, settings.FONT_SIZE),
        frame_border_width=1,
        frame_border_color=settings.SECONDARY,
        frame_corner_radius=10,
        scrollbar_button_color=settings.SECONDARY,
        scrollbar_button_hover_color=settings.PRIMARY,
    )
    combobox.dropdown = dropdown
    return combobox

def create_button(master, **kwargs): 
    """ Creates a styled button widget """
    options = {
        "fg_color": settings.SECONDARY, 
        "hover_color": settings.BACKGROUND, 
        "font": (settings.FONT, 12, "bold"), 
        "width": 200, 
        "height": 30
    }
    options.update(kwargs)
    return ctk.CTkButton(master, **options)

def create_label(master, **kwargs): 
    """ Creates a styled label widget """
    options = {
        
    }
    options.update(kwargs)
    return ctk.CTkLabel(master, **options)

def create_frame(master, **kwargs): 
    """ Creates a styled frame widget """
    options = {
        "fg_color": settings.BACKGROUND
    }
    options.update(kwargs)
    return ctk.CTkFrame(master, **options)