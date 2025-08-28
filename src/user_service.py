from src.database import Database

class UserService:
    def __init__(self, db: Database):
        self.db = db

    def register_user(self, user_id, name):
        if not self.db.get_user(user_id):
            self.db.add_user(user_id, name)
            return True
        return False

    def fetch_user(self, user_id):
        return self.db.get_user(user_id)
