user_list = [102, 105, 'N/A', 108 ,'STOP', 110]


# this function work convert number to integer and check number even or odd and handle error 
def process_id(user_id):
    try:
       convert_user_id = int(user_id)
       if convert_user_id % 2 == 0:
           print("Processing Even ID")
           return True

       elif convert_user_id % 2 == 1:
           print("Processing Odd ID")
           return True

    except ValueError:
        print("Invalid ID forma")
        return False
        

    
#this loop iteration in user_list and print all item but item equal stop loop is stop iteration and 
# function return false this loop continue work
for item in user_list: 
    if item == "STOP":
        break
    elif not process_id(item):
        continue

    

