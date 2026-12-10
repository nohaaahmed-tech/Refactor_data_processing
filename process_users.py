user_list = [102, 105, 'N/A', 108 ,'STOP', 110]


# Convert user_id to an integer and check if it is even or odd.
# % 2 gives the remainder after dividing by 2; 0 means even and 1 means odd.
def process_id(user_id):
    try:
       convert_user_id = int(user_id)
       if convert_user_id % 2 == 0:
           print("Current ID: "+str(user_id)+" Processing Even ID")
           return True

       elif convert_user_id % 2 == 1:
           print("Current ID: "+str(user_id)+" Processing Odd ID")
           return True

    except ValueError:
        print("Current ID: "+str(user_id)+" Invalid ID format")
        return False
        

    
# Loop through each item until STOP or an invalid ID is skipped.
for item in user_list:
    # Stop the loop when the item is STOP.
    if item == "STOP":
        break
    # Skip invalid IDs when process_id returns False.
    elif not process_id(item):
        continue