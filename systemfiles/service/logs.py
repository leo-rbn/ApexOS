from colorama import Fore

systemOuputPrefix= ("[System@ApexOS ~ ]$")

def printWarn(message):
       print(Fore.YELLOW + '[WARNING]', message, Fore.RESET)

def printError(message):
       print(Fore.RED + '[ERROR]', message, Fore.RESET)

def printInfo(message):
         print(Fore.GREEN +'[INFO]', message, Fore.RESET)
 
