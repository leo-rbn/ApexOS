# ApexOS v1-beta-3 -> user_manager.py
# Manages user login, logout, deletion and creation


#-> Imports <-
import bcrypt, sqlite3, os, tkinter.messagebox as mbox
from service.files import createUserFolders
from service.database import connectDatabase

# -> Main Program <-
Authenticated=False
LoggedIn=False
CurrentUser=()
salt=bcrypt.gensalt()


def Login(root, Username, Password):
     print ('-------------------------------------------------')
     # CHECK IF USERNAME AND PASSWORD ARE CORRECT
    
     # Creating base connection
     from service.database import baseDir
     print ("[System@ApexOS ~ ]$ database_manager.py: Establishing base connection")
     
     try:
        dbPath = os.path.join(baseDir, "systemfiles", 'assets', "ApexOSDatabase.db")
        
        conn = sqlite3.connect(
            dbPath
        )  # Creates/Connects to the Database in that directory

        cursor = conn.cursor()

     except:
        dbPath = os.path.join(baseDir, 'assets', "ApexOSDatabase.db")

        conn = sqlite3.connect(
            dbPath
        )  # Creates/Connects to the Database in that directory

        cursor = conn.cursor()

     else:
         from service.logs import printError
         printError("user_manager.py: Error connecting to database, try alternate path")

     print ('[System@ApexOS ~ ]$ user_manager.py: Attempting to login', Username)
     cursor.execute("SELECT * FROM Users WHERE Username = ?", (Username,))
     Found = cursor.fetchone()
     
     if not Found:
          print ('[System@ApexOS ~ ]$ user_manager.py: Username not found, showing message box to user')
          mbox.showinfo("ApexOS", "Username not found")
          
     if Found:
        print ('[System@ApexOS ~ ]$ user_manager.py: Username found, checking password')
        hashed_password = Found[2]
        Bytes= Password.encode('utf-8')
        CHECK= bcrypt.checkpw(Bytes,hashed_password)
       
        if CHECK:
           print ('[System@ApexOS ~ ]$ user_manager.py: Password correct, logging in user')
           print ('[System@ApexOS ~ ]$ user_manager.py: Updating database to set user as logged in')
           cursor.execute("UPDATE Users SET LoggedIn = 1 WHERE Username = ?", (Username,))
           conn.commit()

        if not CHECK:
            print ('[System@ApexOS ~ ]$ user_manager.py: Incorrect password, showing message box to user')
            mbox.showinfo("ApexOS", "Incorrect password")
            
 
        cursor.execute("SELECT * FROM Users WHERE Username = ? AND LoggedIn = 1", (Username,))
        result = cursor.fetchone()
        conn.close()
        print ('[System@ApexOS ~ ]$ user_manager.py: Connection to ApexOSDatabase closed')

        if result:
            print ('[System@ApexOS ~ ]$ user_manager.py: Closing Display Manager Window and launching Desktop')
            from service.windows import openDesktop
            from service.windows import closeWindow
            closeWindow(root) 
            openDesktop(root)
            
                
##        from database_manager import connectDatabase
##        connectDatabase(root, 'login')
##        return Username, Password
##        


def newUser(root, Username, Password):
    print ('-------------------------------------------------')
    print ('[System@ApexOS ~ ]$ Creating New User')
    print ('[System@ApexOS ~ ]$ Connecting to ApexOSDatabase')
    currentdir=os.getcwd() # Gets Current Directory
    db_path = os.path.join(currentdir, 'systemfiles', 'assets','ApexOSDatabase.db') # Adds 'ApexOSDatabase.db' to the end of the directory/path
    conn = sqlite3.connect(db_path) # Creates/Connects to the Database in that directory
    cursor = conn.cursor()
    print ('[System@ApexOS ~ ]$ Connected to ApexOSDatabase' )
    

    cursor.execute("SELECT * FROM Users WHERE Username = ?", (Username,))
    Found = cursor.fetchone()

    if Found:
        print ('[System@ApexOS ~ ]$ Username already taken, showing message box to user')
        mbox.showinfo("ApexOS", "Username already taken")

    if not Found:
         print ('[System@ApexOS ~ ]$ Username not found, creating new user')
         hashed_password = bcrypt.hashpw(Password.encode('utf-8'), bcrypt.gensalt())
         print ('[System@ApexOS ~ ]$ Password hashed successfully')
         cursor.execute("INSERT INTO Users (Username, Password) VALUES (?, ?)", 
                            (Username, hashed_password))
         print ('[System@ApexOS ~ ]$ Database updated with new user data')
         

         print ('[System@ApexOS ~ ]$ Creating User Folders')
         createUserFolders(Username)
         print ('[System@ApexOS ~ ]$ user_manager.py: User created successfully')
         from service.windows import openLogin, closeWindow
         print ('[System@ApexOS ~ ]$ user_manager.py: Closing New User Window and opening Display Manager Window')
         closeWindow(root) # Closes the New User Window
         openLogin(root)

         conn.commit()
         conn.close()


def Logout(root):
    from service.database import baseDir
    os.chdir(baseDir)
    connectDatabase(root, 'logout')
       
        

        

