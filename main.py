from PyQt6.QtWidgets import QApplication
from logic import VoteMenu

def main():
    app = QApplication([])
    window = VoteMenu()
    window.show()
    app.exec_()

if __name__ == '__main__':
    main()