import os, sqlite3
from service.logs import printInfo, printError, printWarn
baseDir = os.getcwd()

def connectDatabase(root, type):
    # Creating base connection
    printInfo('database_manager.py: Establishing base connection')
    os.chdir(baseDir)

    # Trys the default/ expected directory
    try:
        dbPath = os.path.join(baseDir, 'systemfiles', 'assets', 'ApexOSDatabase.db') # Creates path

        conn = sqlite3.connect(dbPath)  # Creates/Connects to the Database in that directory
        cursor = conn.cursor()     
    
    # Trys an alternate path
    except:
        try:
            printWarn('database_manager.py: Default path connection failed, attempting alternate path')
        
            dbPath = os.path.join(baseDir, 'assets', "ApexOSDatabase.db")
            conn = sqlite3.connect(dbPath)  # Creates/Connects to the Database in that directory
            cursor = conn.cursor()
   
        except:
                printError("database_manager.py: Error establishing database connection, check the path of the database and if it exists. Closing Down") 
                from service.windows import poweroff
                poweroff(root)
                
            
  
        


    #Futher types and configs
    if type == "startup":
        printInfo ("database_manager.py: Startup type request detected, executing")
        databaseOnStartup(root, cursor, conn)


    if type == "poweroff":
        printInfo ("database_manager.py: Poweroff type request detected, executing")
        databaseOnPoweroff(root, cursor, conn)

    if type == "logout":
        printInfo ("database_manager.py: Logout type request detected, executing")
        databaseOnLogout(root, cursor, conn)

    
#    if type == "login":
#        ("[System@ApexOS ~ ]$ database_manager.py: Login type request detected, executing")
#        databaseOnLogin(root, Username, Password, cursor, conn)





# ----------------------------------------------------------------------------------------------------
def databaseOnStartup(root, cursor, conn):
    from service.windows import openNewUser, openLogin

    # -----> Start up messages and checks <-----
    cursor.execute(
        """
                    CREATE TABLE IF NOT EXISTS Users 
                    (ID INTEGER PRIMARY KEY AUTOINCREMENT,  
                    Username TEXT 
                    NOT NULL UNIQUE, 
                    Password TEXT NOT NULL,
                    LoggedIn INTEGER DEFAULT 0)
        """
    )  # Creates the Users table if it doesn't exist

    conn.commit()
    printInfo ('database_manager.py: Users table found/created successfully')

    cursor.execute("SELECT COUNT(*) FROM Users")  # Checks number of users
    numOfUsers = cursor.fetchone()[0]
    conn.close() 

    printInfo("database_manager.py: Connection to ApexOSDatabase closed")

    message=("database_manager.py: Number of Users:", numOfUsers)
    printInfo(message)

    if numOfUsers == 0:
        printInfo("database_manager.py: No Users Found, Opening New User Window")
        openNewUser(root)  # If there aren't any users open a new user window

    else:
        printInfo("database_manager.py: Users found, Opening Display Manager Window")
        openLogin(root)  # Open loginGUI



#-------------------------------------------------------------------------------------------------
def databaseOnPoweroff(root,cursor, conn):
    cursor.execute("SELECT * FROM Users WHERE LoggedIn = 1")
    result = cursor.fetchone()

    if result:
        Username = result[1]

    cursor.execute(
         "UPDATE Users SET LoggedIn = 0 WHERE LoggedIn = 1"
          )  # Changes the user whos logged in LoggedIn database variable to 0

    conn.commit()
    conn.close()
    

    from service.windows import openLogin, closeWindow

    closeWindow(root)
    openLogin(root)



#-------------------------------------------------------------------------------------------------
def databaseOnLogout(root, cursor, conn):
    cursor.execute("SELECT * FROM Users WHERE LoggedIn = 1")
    result = cursor.fetchone() 

    if result:
        Username = result[1]

        cursor.execute( 
            "UPDATE Users SET LoggedIn = 0 WHERE Username = ?", (Username,))
    
    conn.commit()
    conn.close()

    from service.windows import openLogin, closeWindow

    from service.logs import printInfo, printError, printWarn

    closeWindow(root)
    openLogin(root)


#--------------------------------------------------------------------------------------------------
def databaseOnLogin(root, Username, Password, cursor, conn):
    from tkinter import messagebox as mbox
    import bcrypt

    message=('user_manager.py: Attempting to login', Username)
    printInfo(message)
    
    cursor.execute("SELECT * FROM Users WHERE Username = ?", (Username,))
    Found = cursor.fetchone()
    
    if not Found:
        printWarn('[user_manager.py: Username not found, showing message box to user')
        mbox.showinfo("ApexOS", "Username not found")
          
    if Found:
         printInfo('[System@ApexOS ~ ]$ user_manager.py: Username found, checking password')
         hashed_password = Found[2]
         Bytes= Password.encode('utf-8')
         CHECK= bcrypt.checkpw(Bytes,hashed_password)
       
         if CHECK:
            printInfo('[System@ApexOS ~ ]$ user_manager.py: Password correct, logging in user')
            printInfo('[System@ApexOS ~ ]$ user_manager.py: Updating database to set user as logged in')
            cursor.execute("UPDATE Users SET LoggedIn = 1 WHERE Username = ?", (Username,))
            conn.commit()

            printInfo('user_manager.py: Closing Display Manager Window and launching Desktop')
            from service.windows import openDesktop
            from service.windows import closeWindow
            closeWindow(root) 
            openDesktop(root)

         if not CHECK:
             printWarn('[System@ApexOS ~ ]$ user_manager.py: Incorrect password, showing message box to user')
             mbox.showinfo("ApexOS", "Incorrect password")
            
 
 