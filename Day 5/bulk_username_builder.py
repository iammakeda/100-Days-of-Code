# Criteria:
# Prints username and email (@fakecorp.com) for all five people
# jordan LEE comes out as jordan.lee 
# uses a for loop, not 5 copied lines

new_hires = ["Amara Okafor", "jordan LEE", "Priya Patel", "Mateo Garcia", "Sam Lee"]

for new_hire in new_hires:
    #holds the value of the current user, with all lower case spelling and a dot where the space is between first and last name
    username = new_hire.lower().replace(" ", ".")
    print(f"Username: {username}\nEmail: {username}@fakecorp.com")

    # TODO: Research how to handle when someone has the same name
    # TODO: Research how this would work for someone with a middle name/two part first name 