import csv, sys
class Participant:
    def __init__(self, user_id, name, bday, zip_postal, city, state_or_province, country, choice1, choice2, choice3, scholarship):
        self.user_id = user_id
        self.name = name
        self.bday = bday
        self.zip_postal = zip_postal
        self.city = city
        self.state_or_province = state_or_province
        self.country = country
        self.choice1 = choice1
        self.choice2 = choice2
        self.choice3 = choice3
        self.scholarship = scholarship

    print("Participant class initialized")
    
