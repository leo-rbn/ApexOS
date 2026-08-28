# Apex OS v1-alpha-3 -> terminal.py
# The terminal simulation for ApexOS, teaching basic terminal (bash) commands

# imports
import customtkinter as ctk
from service.windows import closeWindow, reopenWindow
import sqlite3
import os

class terminalWindow (ctk.CTkToplevel):
     def __init__(self, master):
        super().__init__(master) 
        self.attributes('-topmost', True)
        self.title('ApexOS Terminal')
        self.geometry('1920x1080')
        self.attributes("-fullscreen", False) # Ensure not fullscreen
        self.resizable(True, True) 
         
        Box = ctk.CTkTextbox(self,
                             width=1920, 
                             height=1080,
                             font=('Lucida Console', 12, 'bold'))
        Box.pack() 


        #Creating base connection
        # print ("[System@ApexOS ~ ]$ database_manager.py: Establishing base connection")
        currentdir = os.getcwd()

        try:
            db_path = os.path.join(currentdir, "systemfiles", 'assets', "ApexOSDatabase.db")
            
            conn = sqlite3.connect(
                db_path
            )  # Creates/Connects to the Database in that directory

            cursor = conn.cursor()

        except:
            db_path = os.path.join(currentdir, 'assets',  "ApexOSDatabase.db")

            conn = sqlite3.connect(
                db_path
            )  # Creates/Connects to the Database in that directory

            cursor = conn.cursor()

            
        cursor.execute("SELECT * FROM Users WHERE LoggedIn = 1")
        result = cursor.fetchone()
        Username=result[1] 
        conn.close()

        try:
            home_directory=(os.path.join('systemfiles', 'assets', 'home', Username))
            print(home_directory)
            os.chdir(home_directory)

        except:
            home_directory=(os.path.join('assets', 'home', Username))
            print(home_directory)
            os.chdir(home_directory)



        global index
        Box.insert(1.0, 'Welcome to the ApexOS terminal, please type help to see a list of commands and what they do. PLEASE TYPE exit TO EXIT THE TERMINAL OR YOULL HAVE TO RESTART IF YOU WANT TO OPEN IT AGAIN \n \n')

        def show_prompt(self):
            index = Box.index("end") 

            currentline=(int(index.split('.')[0])-2)
            user_input = Box.get(f"{currentline}.16", f"{currentline}.end") # Get the entire third line


            #--------------------------------------------> Commands <------------------------------------------------------------------
            
            #------------------> help <------------------
            if user_input=='help':
                command_exec=True
                Box.insert(index, 
                           "pwd: Prints your current (working) directory/folder \n"
                           "ls: Lists the content of your working director\n\n")
                           


            #------------------> pwd <------------------
            if user_input=='pwd':
                cwd=os.getcwd()
                output=(cwd+'\n \n')
                print(output)
                Box.insert(index, output)



            #------------------> ls <------------------
            if user_input=='ls':
                ls=str(os.listdir())
                output=(ls+'\n \n')
                Box.insert(index, output)
            


            #------------------> cd <------------------
            if 'cd' in user_input:
                if '..' in user_input:
                    os.chdir('..')

                else:
                    directory = Box.get(f"{currentline}.19", f"{currentline}.end")
                    cd=os.path.join(directory)

                    try:
                        os.chdir(cd)
                    except:
                        Box.insert(index, (cd),'is not a valid directory')
           


           #------------------> exit <------------------
            if 'exit' in user_input:
                from service.windows import closeWindow
                print ('CLOSE WINDOW')
                closeWindow(self)
                print('CHDIR')
                os.chdir(currentdir)



    #-----------------------------------------------------------------------------------------------------------
            index = Box.index("end") 
            prompt = (Username + "@ApexOS ~ ]$ ")
            Box.insert(index, prompt)
        
        show_prompt(self) 
        self.bind("<Return>", lambda event: show_prompt(self))

