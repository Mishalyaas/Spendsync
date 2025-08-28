import random
import string

class Database:
    def __init__(self):
        self.users = {}         # email -> {name, email}
        self.groups = {}        # id -> {id, name, invite_code, members, expenses}
        self.settlements = {}   # group_id -> [{from, to, amount}]
        self.next_group_id = 1

    def generate_invite_code(self):
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

    def get_group_by_invite_code(self, code):
        for group in self.groups.values():
            if group['invite_code'] == code:
                return group
        return None

    def initialize(self):
        # Placeholder for any initialization logic if needed
        pass

db = Database()
