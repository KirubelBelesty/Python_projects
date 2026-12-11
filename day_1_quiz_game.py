print("hi this is a quiz game lets play!")

playing = input("hey want to test you knowledge? ")

if playing != "yes":
    quit()

print("yeah mama raised no bitch! lets play ")

counter = 0

answer  = input("what does GPU stand for ")
if answer.lowercase == "graphics processing unit":
    print("correct") 
    counter +=1
else: print("nah dude! go study")

answer  = input("what does CPU stand for ")
if answer.lowercase == "central processing unit":
    print("correct") 
    counter +=1
else: print("nah dude! go study")

answer  = input("what does RAM stand for ")
if answer.lowercase == "random access memory":
    print("correct") 
    counter +=1
else: print("nah dude! go study")

answer  = input("what does PSU stand for ")
if answer.lowercase == "power supply unit":
    print("correct") 
    counter +=1
else: print("nah dude! go study")

answer  = input("what does SSD stand for ")
if answer.lowercase == "solid state drive":
    print("correct") 
    counter +=1
else: print("nah dude! go study")

print(f"nice dude your score is: {counter}/5")