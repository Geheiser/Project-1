import csv

from PyQt6.QtWidgets import *
from VoteMenu import *
from CandidateMenu import *
from TotalMenu import *



class VoteMenu(Ui_VoteUI):
    def __init__(self):
        super(AppLogic, self).__init__()
        self.setupUi(self)

        #Connect buttons
        self.voteBox.clicked.connect(self.open_candidate_menu)
        self.totalsBox.clicked.connect(self.open_total_menu)

        #Vote counters
        self.john_votes = 0
        self.jane_votes = 0

    def open_candidate_menu(self):
        self.candidate_menu = CandidateMenu(self)
        self.candidate_menu.show()
        self.hide()

    def open_total_menu(self):
        self.total_menu = TotalMenu(self.john_votes, self.jane_votes)
        self.total_menu.show()
        self.hide()

class CandidateMenu(Ui_CandidateMenu):
    def __init__(self, vote_menu: VoteMenu):
        super().__init__()
        self.ui = Ui_CandidateMenu()
        self.ui.setupUi(self)
        self.vote_menu = vote_menu

        #Connect candidate menu buttons
        self.ui.vote1.clicked.connect(self.vote1)
        self.ui.vote2.clicked.connect(self.vote2)
        self.ui.castVoteButton.clicked.connect(self.castVoteButton)

        def vote1(self):
            self.vote_menu.john_votes += 1
            self.back_to_menu()

        def vote2(self):
            self.vote_menu.jane_votes += 1
            self.back_to_menu()

        def back_to_menu(self):
            self.vote_menu.show()
            self.close()

class TotalMenu(Ui_TotalsMenu):
    def __init__(self, john_votes: int, jane_votes: int):
        super().__init__()
        self.ui = Ui_TotalsMenu()
        self.ui.setupUi(self)

        total = john_votes + jane_votes

        #update labels
        self.ui.johnLabel.setText(f'John: {john_votes}')
        self.ui.janeLabel.setText(f'Jane: {jane_votes}')

        self.ui.mainMenuButton.clicked.connect(self.close)
