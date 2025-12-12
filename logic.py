import csv
import os

from PyQt6.QtWidgets import QMainWindow, QMessageBox
from VoteMenu import *
from CandidateMenu import *
from TotalMenu import *

CSV_FILE = "votes.csv"

class VoteMenu(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_VoteUI()
        self.ui.setupUi(self)


        #Connect buttons
        self.ui.voteBox.clicked.connect(self.check_user_id)
        self.ui.totalsBox.clicked.connect(self.open_total_menu)

        #Vote counters
        self.john_votes = 0
        self.jane_votes = 0

        #Track voters
        self.voted_ids = set()
        self.load_previous_votes()

    def show_error(self, message: str):
        self.ui.messageLabel.setStyleSheet("color: red")
        self.ui.messageLabel.setText(message)

    def load_previous_votes(self):
        #Reset for sanities sake
        self.voted_ids.clear()
        self.john_votes = 0
        self.jane_votes = 0

        if not os.path.exists(CSV_FILE):
            return

        with open(CSV_FILE, "r", newline='') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                if len(row) < 2:
                    continue
                user_id = row[0].strip()
                candidate = row[1].strip()
                #Check IDs
                if user_id:
                    self.voted_ids.add(user_id)
                #Count votes from CSV
                if candidate == "John":
                    self.john_votes += 1
                elif candidate == "Jane":
                    self.jane_votes += 1

    def check_user_id(self):
        user_id = self.ui.uidBox.text().strip()

        #needs to be 6 characters
        if len(user_id) != 6:
            self.show_error("User ID must be 6 digits.")
            return
        #must be a number
        if not user_id.isdigit():
            self.show_error("User ID must be 6 digits.")
            return
        #can't have voted already
        if user_id in self.voted_ids:
            self.show_error("User ID has already voted.")
            return
        #valid id = continue
        self.open_candidate_menu(user_id)


    def open_candidate_menu(self, user_id: str):
        self.candidate_menu = CandidateMenu(self, user_id)
        self.candidate_menu.show()
        self.hide()

    def open_total_menu(self):
        self.total_menu = TotalMenu(self.john_votes, self.jane_votes, self)
        self.total_menu.show()
        self.hide()

class CandidateMenu(QMainWindow):
    def __init__(self, vote_menu, user_id: str):
        super().__init__()
        self.ui = Ui_CandidateMenu()
        self.ui.setupUi(self)

        self.vote_menu = vote_menu
        self.user_id = user_id
        self.selected_candidate = None


        #Connect candidate menu buttons
        self.ui.vote1.clicked.connect(lambda: self.select_candidate("John"))
        self.ui.vote2.clicked.connect(lambda: self.select_candidate("Jane"))

        self.ui.castVoteButton.clicked.connect(self.cast_vote)

    def select_candidate(self, candidate: str):
        self.selected_candidate = candidate

    def cast_vote(self):

            #update counters
        if self.selected_candidate == "John":
            self.vote_menu.john_votes += 1
        elif self.selected_candidate == "Jane":
            self.vote_menu.jane_votes += 1

            #Write to csv
        with open(CSV_FILE, "a", newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([self.user_id, self.selected_candidate])

        self.vote_menu.voted_ids.add(self.user_id)
        self.back_to_menu()

    def back_to_menu(self):
        self.vote_menu.show()
        self.close()

class TotalMenu(QMainWindow):
    def __init__(self, john_votes: int, jane_votes: int, vote_menu):
        super().__init__()
        self.ui = Ui_TotalsMenu()
        self.ui.setupUi(self)

        self.vote_menu = vote_menu

        #update labels
        self.ui.johnLabel.setText(f'John: {john_votes}')
        self.ui.janeLabel.setText(f'Jane: {jane_votes}')

        self.ui.mainMenuButton.clicked.connect(self.back_to_main)

    def back_to_main(self):
        self.vote_menu.show()
        self.close()
