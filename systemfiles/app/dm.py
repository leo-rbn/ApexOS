# ApexOS v1-alpha.3 -> display_manager.py
# Manages the user logging in with their username and password and its GUI

# -> Imports <-
import customtkinter as ctk 
import datetime
from time import strftime
import os
from PIL import Image, ImageTk

from service.users import Login
from service.windows import openNewUser, closeWindow, poweroff, openLogin
from service.logs import printInfo, printWarn, printError

#import cairosvg
# --------------------> Main Display Manager Window <--------------------

# ----------> Colours <----------
darkGrey=('#404040')
lightGrey=('#7F7F7F')

#  -> Functions <-
print('-------------------------------------------------')
printInfo('display_manager.py: Starting Display Manager Window')

class loginGUI(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        #----------> Inital configuration <----------
        self.geometry('1920x1080')
        printInfo('display_manager.py: Setting resolution')
        
        self .config (bg=darkGrey)
        printInfo('display_manager.py: Setting background color to dark grey')
        
        self. title('ApexOS Login')
        printInfo('display_manager.py: Setting title of window to ApexOS Login')
       
        self .attributes('-fullscreen', True) # Makes sure the window is full screen
        printInfo('display_manager.py: Setting window to fullscreen')
        


        #----------> Topbar <----------    
        from service.windows import openLogin, closeWindow

        topBar= ctk.CTkFrame(self, 
                             corner_radius=80, 
                             height=60, 
                             bg_color=darkGrey, 
                             fg_color=lightGrey)
        topBar.pack(side='top', fill='x', pady=20, padx=10, anchor='n' ) # Defines the topBar and places the it within the GUI


        #-> Date & Time
        dateTime=ctk.CTkLabel(topBar,
                              bg_color=lightGrey,
                              text_color='black',  
                              font=('Aptos', 30, 'bold')) 
        
        dateTime.place(relx=0.5, rely=0.5, anchor='center')
    
        def time():
            timeString = strftime('%A %d %B | %I:%M %p').lstrip('0')
            dateTime.configure(text=timeString)
            dateTime.after(1000,time) 
        time()


         # -> Circle and Logo <-
        self.Circle=ctk.CTkCanvas (self,
                                    width=500, 
                                    height=500, 
                                    bg=darkGrey, 
                                    bd=0, 
                                    highlightthickness=0)
        
        self.Circle.create_oval(50, 59, 450, 450)
        self.Circle.pack (pady=50, anchor='center')


        currentdir= os.getcwd() #gets current directory
        try:
          LogoPath= os.path.join(currentdir,'systemfiles', 'assets','ApexOSLogo.jpeg') #Looks for the logo jpeg in the current directory
          LoginLogo=Image.open(LogoPath)
          LoginLogo=LoginLogo.resize((400, 400))
          
          self.tkLoginLogo = ImageTk.PhotoImage(LoginLogo)

          def place_logo():
              self.Circle.create_image(250, 250, image=self.tkLoginLogo)
              self.Circle.image = self.tkLoginLogo  # Keep reference

          self.after(100, place_logo)

        except:
          LogoPath= os.path.join(currentdir,'assets','ApexOSLogo.jpeg') #Looks for the logo jpeg in the current directory
          LoginLogo=Image.open(LogoPath)
          LoginLogo=LoginLogo.resize((400, 400))
          
          self.tkLoginLogo = ImageTk.PhotoImage(LoginLogo)

          def place_logo():
              self.Circle.create_image(250, 250, image=self.tkLoginLogo)
              self.Circle.image = self.tkLoginLogo  # Keep reference

          self.after(100, place_logo)
            

        # -> Username and Password Entry <-
        UsernameBar=ctk.CTkFrame(self, 
                                 corner_radius=80, 
                                 height=50,width=350, 
                                 bg_color=darkGrey, 
                                 fg_color=lightGrey)
        
        UsernameBar.pack(anchor='center', padx=5)
        

        UsernameEntry=ctk.CTkEntry(UsernameBar,
                                   placeholder_text='USERNAME',
                                     height=45, width=300, 
                                     fg_color=lightGrey, bg_color=lightGrey,
                                       border_width=0, 
                                       corner_radius=10, 
                                       placeholder_text_color='black',
                                       font=('Aptos', 20, 'bold'))
        
        UsernameEntry.place(relx=0.5, rely=0.5, anchor='center')



        PasswordBar=ctk.CTkFrame(self,
                                  corner_radius=80,
                                    height=50,width=350, 
                                    bg_color=darkGrey, 
                                    fg_color=lightGrey)
        
        PasswordBar.pack(anchor='center', padx=0, pady=20)
        

        PasswordEntry=ctk.CTkEntry(PasswordBar, 
                                   placeholder_text='PASSWORD',
                                     show='*' ,height=45,
                                     fg_color=lightGrey,
                                     width=300, 
                                     bg_color=lightGrey, 
                                     border_width=0, 
                                     placeholder_text_color='black', 
                                     font=('Aptos', 20, 'bold'))
        
        PasswordEntry.place(relx=0.5, rely=0.5, anchor='center')
        
        
       # powerIcon=lucide_icon("settings", cls="icon icon-settings")
       # powerIcon=ImageTk.powerIcon
       # powerIcon=powerIcon.resize((60 , 60))
        


        powerButton=ctk.CTkButton(topBar,
                             text='Power Off',
                             border_width=0,
                             fg_color=lightGrey,
                             hover_color=lightGrey,
                             bg_color=lightGrey,
                             #image=powerIcon,
                             command=lambda: poweroff(self))        
        powerButton.place(anchor='nw', rely=-0.05, relx=0.013)



        currentdir=os.getcwd() # Gets Current Directory
        NewUserIconPath=os.path.join(currentdir,'systemfiles', 'assets', 'lucide', 'icons', 'user-plus.svg')
        #newUserIcon= cairosvg.svg2png(url=NewUserIconPath, write_to='output.png')
        newUserButton=ctk.CTkButton(topBar,
                                    text='New User',
                                    #image=NewUserIcon,
                                    border_width=0,
                                    fg_color=lightGrey,
                                    hover_color=lightGrey,
                                    bg_color=lightGrey,
                                    #image=NewUserIconPath,
                                    command=lambda: (closeWindow(self), openNewUser(self)))        
        
        newUserButton.place(anchor='ne',rely=-0.05, relx=0.977 )
       
        self.bind('<Return>', lambda event: Login(self, UsernameEntry.get(), PasswordEntry.get())) # Binds the return key to the login function




















class newUserGUI(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.geometry('1920x1080') # Sets the resolution
        self .config (bg=darkGrey)
        self. title('ApexOS New User') # Sets the title of the window
        self .attributes('-fullscreen', True) # Makes sure the window is full screen # Looks for the icon in the current directory

        def myTime():
            timeString = strftime('%A %d %B | %I:%M %p').lstrip('0')
            dateTime.configure(text=timeString)
            dateTime.after(1000,myTime) 

        #-> topBar and Date and Time <-    
        topBar= ctk.CTkFrame(self, 
                             corner_radius=80, 
                             height=60, 
                             bg_color=darkGrey, 
                             fg_color=lightGrey)
        
        topBar.pack(side='top', fill='x', pady=20, padx=10, anchor='n' )


        dateTime=ctk.CTkLabel(topBar,
                               bg_color=lightGrey,
                               text_color='black', 
                               font=('Aptos', 30, 'bold'))
        
        dateTime.place(relx=0.5, rely=0.5, anchor='center')
        myTime()

        # -> Circle and Logo <-
        self.Circle=ctk.CTkCanvas (self , 
                                   width=500, 
                                   height=500, 
                                   bg=darkGrey, 
                                   bd=0, 
                                   highlightthickness=0)
        
        self.Circle.create_oval(50, 59, 450, 450)
        self.Circle.pack (pady=50, anchor='center')

        currentdir= os.getcwd() #gets current direcotry
        LogoPath= os.path.join(currentdir,'systemfiles', 'assets', 'ApexOSLogo.jpeg') #Looks for the logo jpeg in the current directory
        LoginLogo=Image.open(LogoPath)
        LoginLogo=LoginLogo.resize((400, 400))
        print(LogoPath)
        
        self.tkLoginLogo = ImageTk.PhotoImage(LoginLogo)

        def place_logo():
            self.Circle.create_image(250, 250, image=self.tkLoginLogo)
            self.Circle.image = self.tkLoginLogo  # Keep reference

        self.after(100, place_logo)
        

      
        # -> Username and Password Entry <-
        UsernameBar=ctk.CTkFrame(self, 
                                 corner_radius=80,
                                 height=50,
                                 width=350, 
                                 bg_color=darkGrey,
                                 fg_color=lightGrey)
        
        UsernameBar.pack(anchor='center', padx=5)
    
    
        UsernameEntry=ctk.CTkEntry(UsernameBar,
                                    placeholder_text='USERNAME', 
                                    height=45, width=300, 
                                    fg_color=lightGrey, 
                                    bg_color=lightGrey,
                                    border_width=0, 
                                    corner_radius=10, 
                                    placeholder_text_color='black',
                                    font=('Aptos', 20, 'bold'))
        
        UsernameEntry.place(relx=0.5, rely=0.5, anchor='center')


        PasswordBar=ctk.CTkFrame(self, 
                                 corner_radius=80, 
                                 height=50,
                                 width=350, 
                                 bg_color=darkGrey, 
                                 fg_color=lightGrey)
        
        PasswordBar.pack(anchor='center', padx=0, pady=20)
        
        PasswordEntry=ctk.CTkEntry(PasswordBar, 
                                   placeholder_text='PASSWORD', 
                                   show='*' ,
                                   height=45,
                                   fg_color=lightGrey,width=300,
                                   bg_color=lightGrey, 
                                   border_width=0, 
                                   placeholder_text_color='black', 
                                   font=('Aptos', 20, 'bold'))
        
        PasswordEntry.place(relx=0.5, rely=0.5, anchor='center')

        Button=ctk.CTkButton(self,
                             text='Power Off',
                             command=lambda: poweroff(self))      
        Button.pack()


        def cancel(root):
            closeWindow(root)
            openLogin(root)
        
        Button2=ctk.CTkButton(self,
                             text='Cancel',
                             command=lambda: cancel(self))      
        Button2.pack()

        from service.users import newUser
        root=self
        self.bind('<Return>', lambda event: newUser(root, UsernameEntry.get(), PasswordEntry.get())) # Binds the enter key to execute the authenticate function with the parameters of the text of the usernameentry and password entry


