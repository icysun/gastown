class Dispatcher:
    def assign_role(self, member, role):
        member.role = role

    def dispatch(self, members):
        for member in members:
            if member.is_foreman():
                # Assign foreman-specific tasks
            else:
                # Assign regular tasks
