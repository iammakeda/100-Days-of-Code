# Criteria:
# Prints username and email (@fakecorp.com) for all five people
# jordan LEE comes out as jordan.lee 
# uses a for loop, not 5 copied lines

new_hires = ["Amara Okafor", "jordan LEE", "Priya Patel", "Mateo Garcia", "Sam Lee"]

#create updated list that replaces the space in the elements with a "."

updated_new_hires_list = [new_hire.replace(" ", ".") for new_hire in new_hires]
#test
#print(updated_new_hires_list)
#use for loop to ensure all elements are in lower case 

lower_case_new_hires = [_.lower() for _ in updated_new_hires_list]

#test 
#print(lower_case_new_hires)

#for loop to print created user name and email
for new_user in lower_case_new_hires:
    print(f"Username: {new_user} \nEmail : {new_user}@fakecorp.com")