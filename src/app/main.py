""" Application entry point. """
import sys
#from pathlib import Path

#if __package__ in {None, ""}:
#    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.ui.app import App

def main():
    """ Start the application. """
    app = App()
    app.mainloop()

if __name__ == "__main__":
    main()
