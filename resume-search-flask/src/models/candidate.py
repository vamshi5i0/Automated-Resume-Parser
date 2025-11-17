class Candidate:
    def __init__(self, name, email, phone, skills, education, experience):
        self.name = name
        self.email = email
        self.phone = phone
        self.skills = skills
        self.education = education
        self.experience = experience

    def __repr__(self):
        return f"Candidate(name={self.name}, email={self.email}, phone={self.phone}, skills={self.skills}, education={self.education}, experience={self.experience})"