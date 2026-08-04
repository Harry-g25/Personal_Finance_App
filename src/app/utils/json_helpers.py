""" This file contains helper functions for json actions """
import json

def load_json_file(file_path: str):
    """ Helper Function for loading json files """
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)

def write_json_file(file_path: str, data):
    """ Helper Function for writing to json files """
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def update_json(file_path: str, key: str, value: str): 
    """ Helper Function to add to and update json files """
    settings = load_json_file(file_path)
    settings[key] = value
    write_json_file(file_path, settings)

def reset_first_login(): 
    """ Resets the user setting 'first login' back to true """
    update_json("src/app/config/user_settings.json", "first_login", True)

if __name__ == "__main__":
    reset_first_login()
