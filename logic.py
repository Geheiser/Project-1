import csv
import os

from PyQt6.QtWidgets import QMainWindow, QMessageBox
from VoteMenu import *
from CandidateMenu import *
from TotalMenu import *

CSV_FILE = "votes.csv"

class VoteMenu(Ui_VoteUI):
    def __init__(self):
        super().__init__()
        self.ui = Ui_VoteUI()
        self.ui.setupUi(self)


        #Connect buttons
        self.voteBox.clicked.connect(self.check_user_id)
        self.totalsBox.clicked.connect(self.open_total_menu)

        #Vote counters
        self.john_votes = 0
        self.jane_votes = 0

        #Track voters
        self.voted_ids = set()
        self.load_previous_votes()

    def load_previous_votes(self):
        if os.path.exists(CSV_FILE):
            with open(CSV_FILE, "r", newline='') as csvfile:
                reader = csv.reader(csvfile)
                for row in reader:
                    if len(row) >= 1:
                        self.voted_ids.add(row[0])

    def check_user_id(self):
        user_id = self.ui.uidBox.text().strip()

        #needs to be 6 characters
        if len(user_id) != 6:
            self.ui.messageLabel.setText("User ID must be 6 digits.")
            return
        #must be a number
        if not user_id.isdigit():
            self.ui.messageLabel.setText("User ID must be 6 digits.")
            return
        #can't have voted already
        if user_id in self.voted_ids:
            self.ui.messageLabel.setText("This User ID has already voted.")
            return
        #valid id = continue
        self.open_candidate_menu(user_id)


    def open_candidate_menu(self, user_id: str):
        self.candidate_menu = CandidateMenu(self, user_id)
        self.candidate_menu.show()
        self.hide()

    def open_total_menu(self):
        self.total_menu = TotalMenu(self.john_votes, self.jane_votes)
        self.total_menu.show()
        self.hide()

class CandidateMenu(Ui_CandidateMenu):
    def __init__(self, vote_menu: VoteMenu, user_id: str):
        super().__init__()
        self.ui = Ui_CandidateMenu()
        self.ui.setupUi(self)
        self.vote_menu = vote_menu
        self.user_id = user_id


        #Connect candidate menu buttons
        self.ui.vote1.clicked.connect(self.vote1)
        self.ui.vote2.clicked.connect(self.vote2)
        self.ui.castVoteButton.clicked.connect(self.castVoteButton)

        def write_vote(self, candidate):
            with open(CSV_FILE, "a", newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow([self.user_id, candidate])

            self.vote_menu.voted_ids.add(self.user_id)

        def vote1(self):
            self.vote_menu.john_votes += 1
            self.write_vote("John")
            self.back_to_menu()

        def vote2(self):
            self.vote_menu.jane_votes += 1
            self.write_vote("Jane")
            self.back_to_menu()

        def back_to_menu(self):
            self.vote_menu.show()
            self.close()

class TotalMenu(Ui_TotalsMenu):
    def __init__(self, john_votes: int, jane_votes: int):
        super().__init__()
        self.ui = Ui_TotalsMenu()
        self.ui.setupUi(self)

        #update labels
        self.ui.johnLabel.setText(f'John: {john_votes}')
        self.ui.janeLabel.setText(f'Jane: {jane_votes}')

        self.ui.mainMenuButton.clicked.connect(self.close)
