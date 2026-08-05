""" This file contains all 'Micro Helpers' methods """

def show_password(checkbox, target):
    """ Shows and un-shows the password entries """
    target.configure(
        show="" if checkbox.get() else "*"
    )