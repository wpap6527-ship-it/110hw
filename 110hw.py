import os

shutdown=input("do you want to shut down the computer :")
if shutdown == 'no':
    exit()
else:
    os.system("shutdown /s /t 2")    
    