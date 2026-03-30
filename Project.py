import csv, sys
# row['proj_id'],row['project_name'], row['subject_area'], row['mentor'], row['max_participants']
class Project:
    def __init__(self, proj_id, project_name, subject_area, mentor, max_participants):
        self.proj_id = proj_id
        self.project_name = project_name
        self.subject_area = subject_area
        self.mentor = mentor
        self.max_participants = max_participants
    def get_id():
        return self.proj_id
    def get_proj_name():
        return self.project_name
    def get_subject_area():
        return self.subject_area
    def get_mentor():
        return self.mentor
    def get_max_participants():
        return max_participants

print("Project class initialized")
    
