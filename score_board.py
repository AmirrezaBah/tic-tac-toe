class ScoreBoard:
    def __init__(self):
        self.num_of_games = None
        self.num_of_wins = None
        self.win_rate  = None
        self.show_current_score()

    def show_current_score(self):

        with open('saved_progress.txt') as file_opened:
            read_lines = file_opened.readlines()
        self.num_of_games = read_lines[0]
        self.num_of_wins = read_lines[1]
        self.win_rate = round(int(self.num_of_wins) / int(self.num_of_games) * 100, 2)

        return self.num_of_games, self.num_of_wins, self.win_rate

