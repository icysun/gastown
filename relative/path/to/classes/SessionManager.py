class SessionManager:
    def __init__(self):
        self.active_roles = {}

    def start_session(self, member):
        self.active_roles[member.name] = member.role

    def end_session(self, member):
        del self.active_roles[member.name]
