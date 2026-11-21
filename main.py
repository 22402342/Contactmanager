import tkinter as tk
from gui import ContactManagerGUI

# Main function for starting
# the contact manager.

def main():
    root = tk.Tk()
    ContactManagerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()