import time
import os
print('WARNING! This app is able to shutdown your PC if it is on Windows OS! Please save all you unsaved files and close all important apps before run this app!')
command = input("Please enter 'y' if you are intended to shutdown PC, and any other input if you disagree : " )
if command.lower() == 'y':
    print("PC will shutdown in a 10 seconds...")
    time.sleep(10)
    os.system('shutdown /s /t 0')