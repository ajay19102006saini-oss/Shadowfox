justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]
print(len(justice_league)) # calculating the number of members in the list

justice_league.append("Batgirl") 
justice_league.append("Nightwing") 
print(justice_league) 

leader = justice_league.pop(2)
justice_league.insert(0, leader)
print(justice_league) # printing the updated list after rearranging the leader


mediator = justice_league.pop(justice_league.index("Green Lantern"))
justice_league.insert(justice_league.index("Aquaman"), mediator)
print(justice_league) # printing the updated list after rearranging the mediator

justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print(justice_league) # printing the new list of members


justice_league.sort()
print(justice_league) # printing the sorted list of members

print("New leader of the Justice League is:", justice_league[0]) 