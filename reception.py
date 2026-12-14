#Online Hotel Booking System
#_____Reception_____
#take person's information
#take person's preference
#generate receipt 
print("_____Continental Hotel_____")
print("__online booking......__")
print("\n\t----------Please fill the form below")
booker={
    'firstname':input("Firstname: "),
    'surname':input("Surname: "),
    'othernames':input("Othernames: "),
    'gender':input("Gender(M=male/F=female): "),#if-else statement
    'email':input("Email: "),
    'contact':input("Contact: "),
}
#The program below runs if the user chooses gender as Male 'M'.
if booker['gender']=="M":
    prompt=f"\n\n\n\n----------Hello, Mr.{booker['firstname'].title()} {booker['surname'].title()}, welcome to the Continental Hotel."
    prompt+=f"\n----------Please tell us your preference, Mr.{booker['surname'].title()}"
    print(prompt)
    print("Rooms Available...")
    rooms=['Classic Room','Scandinavian Room','Luxury Room','Royal Room']
    print(f"1.{rooms[0].upper()}-$500/night")
    print(f"2.{rooms[1].upper()}-$700/night")
    print(f"3.{rooms[2].upper()}-$900/night")
    print(f"4.{rooms[3].upper()}-$1200/night")
    
    prompt2=input("----------Please select a room____1,2,3,4____: ")
    if prompt2=="1":
        print(f"You have selected {rooms[0]}.")
        roomAddress="Classic Room"
    elif prompt2=="2":
        print(f"You have selected {rooms[1]}.")
        roomAddress="Scandinavian Room"
    elif prompt2=="3":
        print(f"You have selected {rooms[2]}.")
        roomAddress="Luxury Room"
    elif prompt2=="4":
        print(f"You have selected {rooms[3]}.")
        roomAddress="Royal Room"
    else:
        prompt2="Invalid room selected"
        prompt2+="\n----------select either 1,2,3,4 from Rooms Available"
        invalidRoomPrompt=input(prompt)
        
    mealprompt="----------Would you prefer any meal during your stay"
    mealprompt+="\n----------Enter Y=yes/N=no: "
    meal=input(mealprompt)
    if meal=="Y":
        foods="----------Enter prefered meal schedule"
        foods+="\n-For Breakfast, enter 1"
        foods+="\n-For Lunch, enter 2"
        foods+="\n-For supper, enter 3"
        foods+="\n-For Breakfast and Lunch, enter 4"
        foods+="\n-For Breakfast and Supper, enter 5"
        foods+="\n-For Lunch and supper, enter 6"
        foods+="\n-For Breakfast, Lunch and supper, enter 7"
        foods+="\n-Enter prefered meal schedule: "
        
        mealPrefered=input(foods)

        if mealPrefered=="1":
            mealSelected="Breakfast"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="2":
            mealSelected="Lunch"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="3":
            mealSelected="Supper"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="4":
            mealSelected="Breakfast and Lunch"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="5":
            mealSelected="Breakfast and Supper"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="6":
            mealSelected="Lunch and Supper"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="7":
            mealSelected="Breakfast, Lunch and Supper"
            print(f"----------You have chosen to have {mealSelected}.")
        
    elif meal=="N":
        print("----------No meals added.")

    nights=f"----------How long do you wish to live in the Continental; Mr.{booker['surname'].title()}?: "
    ngts=int(input(f"{nights}(nights)"))
    print(f"{ngts} nights indeed, Mr.{booker['surname'].title()}.")

    
    freemiumService=f"----------Mr.{booker['surname'].title()}, you can request these services freely...."
    print(freemiumService)
    freemiumServiceList={'serviceOne':'laundry','serviceTwo':'room service'}
    print(f"-{freemiumServiceList['serviceOne'].title()}")
    print(f"-{freemiumServiceList['serviceTwo'].title()}")

    premiumService="----------Services that require extra fees..."
    print(premiumService)
    premiumServiceList={'serviceOne':'errand','serviceTwo':'car rental'}
    print(f"-{premiumServiceList['serviceOne'].title()}")
    print(f"-{premiumServiceList['serviceTwo'].title()}")


    confirm=input("Do you wish to process this booking? Y=yes/N=no: ")     #bill=cost of room*number of nights
    if confirm=='Y':                                                       #Calculating person's bill
        if prompt2=="1":
            bill=ngts*500
        elif prompt2=="2":
            bill=ngts*700
        elif prompt2=="3":
            bill=ngts*900
        elif prompt2=="4":
            bill=ngts*1200
        
                
        print("\nprocessing booking.......\n\n-------------------------")
        print(f"Total Cost: ${bill}.00")
        print("-------------------------")
        if booker['gender']=='M': #Generating Receipt
            genderaddress="Mr"
        else: 
            genderaddress="Mrs"
        print("_______RECEIPT_______")
        print(f"Name: {genderaddress}. {booker['firstname']} {booker['othernames']} {booker['surname']}")
        print(f"Room: {roomAddress}")
        print(f"Meal Schedule: {mealSelected}")
        print(f"Nights: {ngts} nights")
        print(F"Bill: {bill}.00 cedis")
    elif confirm=='N':
        print(".....Booking cancelled")
    else:
        print("Invalid Response")




    #Room number generation will come soon



    
    
#The program below runs if the user chooses gender as female 'F'.
    
        
if booker['gender']=="F":
    prompt=f"\n\n\n\n----------Hello, Mrs.{booker['firstname'].title()} {booker['surname'].title()}, welcome to the Continental Hotel."
    prompt+=f"\n----------Please tell us your preference, Mrs.{booker['surname'].title()}"
    print(prompt)
    print("Rooms Available...")
    rooms=['Classic Room','Scandinavian Room','Luxury Room','Royal Room']
    print(f"1.{rooms[0].upper()}-$500/night")
    print(f"2.{rooms[1].upper()}-$700/night")
    print(f"3.{rooms[2].upper()}-$900/night")
    print(f"4.{rooms[3].upper()}-$1200/night")
    
    prompt2=input("----------Please select a room____1,2,3,4____: ")
    if prompt2=="1":
        print(f"You have selected {rooms[0]}.")
        roomAddress="Claasic Room"
    elif prompt2=="2":
        print(f"You have selected {rooms[1]}.")
        roomAddress="Scandinavian Room"
    elif prompt2=="3":
        print(f"You have selected {rooms[2]}.")
        roomAddress="Luxury Room"
    elif prompt2=="4":
        print(f"You have selected {rooms[3]}.")
        roomAddress="Royal Room"
    else:
        prompt2="Invalid room selected"
        prompt2+="\n----------select either 1,2,3,4 from Rooms Available"
        invalidRoomPrompt=input(prompt)
        
    mealprompt="----------Would you prefer any meal during your stay?"
    mealprompt+="\n----------Enter Y=yes/N=no: "
    meal=input(mealprompt)
    if meal=="Y":
        foods="----------Enter prefered meal schedule"
        foods+="\n-For Breakfast, enter 1"
        foods+="\n-For Lunch, enter 2"
        foods+="\n-For supper, enter 3"
        foods+="\n-For Breakfast and Lunch, enter 4"
        foods+="\n-For Breakfast and Supper, enter 5"
        foods+="\n-For Lunch and supper, enter 6"
        foods+="\n-For Breakfast, Lunch and supper, enter 7"
        foods+="\n-Enter prefered meal schedule: "
        
        mealPrefered=input(foods)

        if mealPrefered=="1":
            mealSelected="Breakfast"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="2":
            mealSelected="Lunch"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="3":
            mealSelected="Supper"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="4":
            mealSelected="Breakfast and Lunch"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="5":
            mealSelected="Breakfast and Supper"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="6":
            mealSelected="Lunch and Supper"
            print(f"----------You have chosen to have {mealSelected}.")
        elif mealPrefered=="7":
            mealSelected="Breakfast, Lunch and Supper"
            print(f"----------You have chosen to have {mealSelected}.")
        
    elif meal=="N":
        print("----------No meals added.")

    nights=f"----------How long do you wish to live in the Continental; Mrs.{booker['surname'].title()}?: "
    ngts=int(input(f"{nights}(nights)"))
    print(f"{ngts} nights indeed, Mrs.{booker['surname'].title()}.")

    freemiumService=f"----------Mrs.{booker['surname'].title()}, you can request these services freely...."
    print(freemiumService)
    freemiumServiceList={'serviceOne':'laundry','serviceTwo':'room service'}
    print(f"-{freemiumServiceList['serviceOne'].title()}")
    print(f"-{freemiumServiceList['serviceTwo'].title()}")

    premiumService="----------Services that require extra fees..."
    print(premiumService)
    premiumServiceList={'serviceOne':'errand','serviceTwo':'car rental'}
    print(f"-{premiumServiceList['serviceOne'].title()}")
    print(f"-{premiumServiceList['serviceTwo'].title()}")


    confirm=input("Do you wish to process this booking? Y=yes/N=no: ")       #Calculating person's bill
    if confirm=='Y':                                                         #bill=cost of room*number of nights
        if prompt2=="1":
            bill=ngts*500
        elif prompt2=="2":
            bill=ngts*700
        elif prompt2=="3":
            bill=ngts*900
        elif prompt2=="4":
            bill=ngts*1200
             
                     
        print("\nprocessing booking.......\n\n-------------------------")
        print(f"Total Cost: ${bill}.00")
        print("-------------------------")
        if booker['gender']=='M':           #Printing out Receipt
            genderaddress="Mr"              #Fullname, room, meal schedule,, nights.
        else:
            genderaddress="Mrs"
        print("_______RECEIPT_______")
        print(f"Name: {genderaddress}. {booker['firstname']} {booker['othernames']} {booker['surname']}")
        print(f"Room: {roomAddress}")
        print(f"Meal Schedule: {mealSelected}")
        print(f"Nights: {ngts} nights")
        print(F"Bill: {bill}.00 cedis")
    elif confirm=='N':
        print(".....Booking cancelled")
    else:
        print("Invalid Response")
     
        
         

#Room number generation will come soon





