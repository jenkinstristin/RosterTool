# Tool to provide a ranked choice roster of participants based on their top 3 options (from a list of 20 topics)
# requires path to cvs in the root folder

import csv, sys
from Project import Project
from Participant import Participant

projectsList = []
availableProjects = []
participantsList = []
availableParticipants = []

# Read csv and create array of Project.py objects
filename = 'Projects.csv'
with open(filename, newline='') as f:
    reader = csv.DictReader(f)
    try:
        for row in reader:
            curProject = Project(row['proj_id'],row['project_name'], row['subject_area'], row['mentor'], row['max_participants'])
            projectsList.append(curProject)
            print(f'ID: {curProject.proj_id} | Project Name: {curProject.project_name} | Subject Area: {curProject.subject_area} | Mentor: {curProject.mentor} | Max Participants: {curProject.max_participants}')

        print("Projects read from CSV and loaded")
        availableProjects = projectsList
    except csv.Error as e:
        sys.exit(f'file {filename}, line {reader.line_num}: {e}')

# Read csv and create array of Participant.py objects
filename = 'Participants.csv'
with open(filename, newline='') as f2:
    reader2 = csv.DictReader(f2)
    try:
        for row in reader2:
            curParticipant = Participant(row['user_id'],row['name'], row['bday'], row['zip_postal'], row['city'], row['state_or_province'], row['country'], row['choice1'], row['choice2'], row['choice3'], row['scholarship?'])
            participantsList.append(curParticipant)
            print(f'ID: {curParticipant.user_id} | Name: {curParticipant.name} | Birthday: {curParticipant.bday} | Zip/Postal: {curParticipant.zip_postal} | City: {curParticipant.city} | State/Province: {curParticipant.state_or_province} | Country: {curParticipant.country} | Choice1: {curParticipant.choice1}) | Choice2: {curParticipant.choice2} | Choice3: {curParticipant.choice3} | Scholarship: {curParticipant.scholarship}')

        print("Participants read from CSV and loaded")
        availableParticipants = participantsList

    except csv.Error as e:
        sys.exit(f'file {filename}, line {reader2.line_num}: {e}')

# Call functions to iterate through availableProjects that have space
while (availableProjects):
    for project in availableProjects:
        availableProjects.remove(project)
        print(f'project {project} removed')

print("availableProjects is empty")
