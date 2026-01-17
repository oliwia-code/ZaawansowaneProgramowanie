class Tag:
    def __init__(self, user_id, movie_id, tag, timestamp):
        self.user_id = int(user_id)
        self.movie_id = int(movie_id)
        self.tag = tag
        self.timestamp = int(timestamp)
