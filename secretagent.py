#Part 1
name= input ("What is your real name?")
gadget= input ("What is your favourite gadget?")
# Part 2
agent_number= 7 #INTERGER
speed_rating= 4.5 #FLOAT
mission_count= 4 #INTERGER
height= 169.5 #FLOAT
active_status= True #BOOLEAN
# Part 3
print("Agent name is" , name , type(name)) 
print("Gadget is" , gadget , type(gadget))
print("Agent number=", agent_number , type(agent_number))
print("Speed rating=", speed_rating , type(speed_rating))
print("Mission count=" , mission_count , type(mission_count))
print ("Height=" , height , type(height))
print ("Active status=", active_status , type(active_status))
# Part 4
agent_number_text= str(agent_number)
speed_rating_text= str(speed_rating)
mission_count_text= str(mission_count)
height_text=str(height)
active_status_text=str(active_status)

print(type(agent_number_text))
print(type(speed_rating_text))
print(type(mission_count_text))
print(type(height_text))
print(type(active_status_text))
# Part 5
first_letters= name[0:3]
last_letter= name[-1]
code_name= first_letters+ last_letter
print ("First three letters of name", first_letters  )
print('Last letter of name', last_letter)
print('Secret code name:' , code_name)