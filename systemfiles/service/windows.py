# ApexOS v1-alpha-3 -> desktop.py
# Manages opening and closing various windows 

import os
import sqlite3
from service.database import connectDatabase

def openDesktop(root):
    from app.desktop import desktopWindow
    root.withdraw()
    desktopWindow(root) 

def openNewUser(root):
    from app.dm import newUserGUI
    newUserGUI(root)  
 

def openLogin(root):
    from app.dm import loginGUI
    loginGUI(root)

def openNewUser(root):
    from app.dm import newUserGUI
    newUserGUI(root)

def openTerminal(root):
    from app.terminal import terminalWindow
    terminalWindow(root)

def closeWindow(root):
    root.withdraw() 

def reopenWindow(root):
    root.deiconify()  
 
def poweroff(root):
    from service.database import baseDir
    os.chdir(baseDir)
    connectDatabase(root,'poweroff')
    root.destroy() 
