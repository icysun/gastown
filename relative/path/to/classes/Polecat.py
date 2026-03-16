class Polecat:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def is_specialist(self):
        return self.role != "member"
