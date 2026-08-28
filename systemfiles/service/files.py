# ApexOS v1-alpha-3 -> desktop.py
# Manages deleting, creating, and managing files in the system

import os
def createUserFolders(Username):
       currentdir=os.getcwd()
       homePath=os.path.join(currentdir, 'systemfiles', 'assets' ,'home')
       os.makedirs(homePath, exist_ok=True)
       userPath=os.path.join(homePath, Username)
       folderCreate= os.mkdir(userPath)

       desktopPath=os.path.join(userPath, 'Desktop')
       downloadsPath=os.path.join(userPath, 'Downloads')
       documentsPath=os.path.join(userPath,'Documents' )
       picturesPath=os.path.join(userPath, 'Pictures')
       musicPath=os.path.join(userPath, 'Music')
       videosPath=os.path.join(userPath, 'Videos')
       
       os.makedirs(desktopPath)  
       os.makedirs(downloadsPath)  
       os.makedirs(documentsPath)  
       os.makedirs(picturesPath)  
       os.makedirs(musicPath)  
       os.makedirs(videosPath)  
       print ('[System@ApexOS ~ ]$ User Folders Created Successfully')