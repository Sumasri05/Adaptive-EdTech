class Learner:
    def __init__(self, user_id, name, progress):  # Fix: __init__ not _init_
        self.user_id = user_id
        self.name = name
        self.progress = progress
