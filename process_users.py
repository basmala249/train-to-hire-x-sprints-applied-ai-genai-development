# List containing user_ids to process
user_list1 = [102, 105, 'N/A', 108, 'STOP', 110]  

# Csv File data
user_list2 = [84920, 84921, 84925, 'N/A', 84930, 84933, 'NULL', 84942, 84944, 84951, 84960, 84963, 'ERROR_READ', 84972, 'STOP', 84980, 84985, 84992, 84999, 85002]


# to display result to user based on type Even or Odd
def displayScreen(user_id , numberType , nodeType) :
    print(f"Processing {numberType.capitalize()} ID")
    print(f"Establishing secure connection to ML Node {nodeType}...")
    print("Validating user metrics...")
    print(f"Saving user ID {user_id} to Node {nodeType}.")
    print(f"Finished processing {user_id} user.")
    print("========================================")
    
    
    
# check each ID, if valid or not, also if Even or odd
def process_id(user_id) :
    """     function to process users id and check if it is valid or not, also check
            if all IDs are numbers not text
    """
    try :
      # try convert ID to Integer to check if it is number or not
      
      convert_ID_to_Number = int(user_id)
      
      # Even, if no remainder, divisble by 2 ; Odd, Otherwise
      if convert_ID_to_Number % 2 == 0 : # '%' Check if ID is Even OR Odd, if no remindar 
          displayScreen(user_id , "even" , 'A')
          
      else :
          displayScreen(user_id , "odd" , 'B')
          
      return True
  
    except ValueError: 
      # Catch error, so that program not crash ,if convert ID to Integer fails
      
      print("Invalid ID format, IDs should be Numbers")
      
      return False
  
  
  
# Try different Inputs on Process Function
def process_different_Input(user_list) :
    # iterate over each ID in user_list
    for user_id in user_list : 
        print(f"Currently Processing ID: {user_id}")
        
        if user_id == 'STOP' : # Exit loop if STOP found (break used)
            print("Oops! Terminate Looping")
            break
        
        if process_id(user_id) != True: # if current ID is string, skip this iteration (continue used)
            print("Invalid user_ID, Skipped\n")
            continue 
        


# TestCase 1 
print("Processing testcase 1:- \n")
process_different_Input(user_list1)


# TestCase 2
print("\nProcessing testcase 2:- \n")
process_different_Input(user_list2)