# ApexOS v1-alpha-3 -> desktop.py
# Desktop for ApexOS

# -> Imports <-
import customtkinter as ctk
import datetime
from time import strftime

from service.users import Logout
from service.windows import poweroff, openTerminal, openLogin
from service.logs import printError, printInfo, printWarn

# ->Colours <-
darkGrey=('#404040')
lightGrey=('#7F7F7F')

#  -> Functions <-
print ('-------------------------------------------------')
class desktopWindow(ctk.CTkToplevel):
    printInfo('desktop.py: Starting Desktop Window')
    def __init__(self, master):
        super().__init__(master)
        self.geometry('1920x1080')
        print('[System@ApexOS ~ ]$ desktop.py: Setting geometry of window to 1920x1080')
        self.config (bg=darkGrey)
        print ('[System@ApexOS ~ ]$ desktop.py: Setting background color to dark grey')
        self.title('ApexOS Desktop')
        print ('[System@ApexOS ~ ]$ desktop.py: Setting title of window to ApexOS Desktop')
        self.attributes('-fullscreen', True)#Makes sure the window is full screen
        print ('[System@ApexOS ~ ]$ desktop.py: Setting window to fullscreen')
           
           
        #------------> topBar <------------------    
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
        
        #-> Date and Time <-
        def time():
            timeString = strftime('%A %d %B | %I:%M %p').lstrip('0')
            dateTime.configure(text=timeString)
            dateTime.after(1000,time) 
        time()

        #Bottombar / Taskbar
        Taskbar= ctk.CTkFrame(self, 
                            corner_radius=80, 
                            height=60, 
                            bg_color=darkGrey, 
                            fg_color=lightGrey)
        
        Taskbar.pack(side='bottom', fill='x', pady=20, padx=10, anchor='n' )

       

        Button=ctk.CTkButton(self,
                             text='Logout',
                            
                             command=lambda: Logout(self))        
        Button.pack()


        Button2=ctk.CTkButton(self,
                             text='Power Off',
                             command=lambda: poweroff(self))
        Button2.pack()


        Button3=ctk.CTkButton(self,
                             text='Terminal',
                             command=lambda: openTerminal(self))
        Button3.pack()