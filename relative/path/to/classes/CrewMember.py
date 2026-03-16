class CrewMember:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def is_foreman(self):
        return self.role == "foreman"
