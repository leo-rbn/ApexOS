# ApexOS v1-alpha-3 -> main.py
# Manages the startup of the ApexOS system and launches the inital window

# --------------------> Imports <--------------------
import os, sqlite3, customtkinter as ctk, tkinter.messagebox as mbox
from service.database import connectDatabase
from service.logs import printInfo
# ----------------------------------------------------------------------------------


def StartUp():
    # Start up prompts
    print("-------------------------------------------------")
    print('Welcome to ApexOS! You are running v1-alpha-3')
    print("-------------------------------------------------")
    printInfo('main.py: Starting up now')
    
    
    root = ctk.CTk() # Creates the root window
    root.withdraw() # Hides the root window 
    printInfo('main.py: Root intiatied successfully')

    printInfo('Connection request recieved, handing over to database service')
    connectDatabase(root, "startup") # Executes connectDatabase start up procedure in service.database
    

    root.mainloop() # Allows the GUI to exist persistently

    return root

    
StartUp()