for i in range(10):
    if i%2==0:
        print(i)

# © alt 0 1 6 9
#import time
#symb='©'# ® alt 0 1 7 4
#i = 0
#step = 1
#while True:
    #print(' ' * i + symb, sep=' ', end='\n')
    #i += step
    #if i == 9 or i == 0:
        #step = step*(-1)
    #time.sleep(0.5)



# other version
import time

symb = '©'  # Symbol to display
i = 0       # Initial position
step = 1    # Step direction (1: right, -1: left)
line_length = 10  # Length of the bouncing area

while True:
    # Clear the line by filling it with spaces
    print(' ' * line_length, end='\r')  

    # Print the symbol at the current position
    print(' ' * i + symb, end='\r')  
    
    # Update position
    i += step  

    # Reverse direction when reaching the ends
    if i == line_length - 1 or i == 0:
        step = -step  

    time.sleep(0.1)  # Control speed


