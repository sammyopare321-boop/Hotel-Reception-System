# Hotel-Reception-System
# python pseudocode
A reception system for hotels to process in-person bookings.
 The program makes use of a python dictionary to store user information including user firstname, surname, othernames, gender, email and contact.
 booker={'firstname':input("Firstname: ")}
 Dictionary takes user information as input.
 The program addresses the user as 'Mr' or 'Mrs'+{firstname} based on whether the user chooses male or female as gender.
 A 'list' of 'rooms' is created with their costs allocated to them respectively.
 print(f"{rooms[0]}--$500/night")
 A multiline string displays all the meal schedules available to the user.
 foods="----------Enter prefered meal schedule"
  foods+="\n-For Breakfast, enter 1"
  foods+="\n-For Lunch, enter 2"
 The user is asked to Enter their preferred meal schedule during their stay in the hotel.
 The user Enters how many nights they want to book the hotel.
 A dictionary is created to store all premium services and all freemium services and displayed to the user with an f-string print statement. 
 print(f"-{premiumServiceList['serviceOne'].title()}")
 print(f"-{freemiumServiceList['serviceOne'].title()}")
 The user is prompted to confirm in an input if they want to confirm the booking.
 if yes, a calculation is done on their total cost of the booking and displayed to the user.
 if no, the booking is cancelled.
