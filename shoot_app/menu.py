import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, 
                             QVBoxLayout, QPushButton, QLabel, QStackedWidget)
from PyQt6.QtCore import Qt

from main import GameScreen  

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Shoot_app")
        self.resize(1000, 800)
        
        # conteiner for every widgeet(main widget)
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)

        self.menu_screen = self.make_menu_screen()
        self.game_screen = self.make_game_screen_wrapper()
        # stos
        self.stacked_widget.addWidget(self.menu_screen)  
        self.stacked_widget.addWidget(self.game_screen)  

    def make_menu_screen(self):
        widget = QWidget()
        vertical_view = QVBoxLayout(widget)
        vertical_view.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel("Shoot_game")
        title.setStyleSheet("font-size: 36px; font-weight: bold; margin-bottom: 25px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vertical_view.addWidget(title) 

        button_play = QPushButton("Play")
        button_add_player = QPushButton("Add player")
        button_stats = QPushButton("Stats")

        button_style = "font-size: 18px; padding: 12px; min-width: 220px;"
        for button in [button_play,button_add_player,button_stats]:
            button_play.setStyleSheet(button_style)
            vertical_view.addWidget(button)
        button_play.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))
        button_add_player.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(2))
        button_stats.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(3))


        return widget

    def make_game_screen_wrapper(self):
        wrapper_widget = QWidget()
        wrapper_layout = QVBoxLayout(wrapper_widget)
        
        self.gra = GameScreen()
        wrapper_layout.addWidget(self.gra, stretch=9)
        
        button_back = QPushButton("Powrót do Menu")
        button_back.setStyleSheet("font-size: 16px; padding: 10px; background-color: #34495E; color: white;")
        wrapper_layout.addWidget(button_back, stretch=1)
        
        button_back.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        
        return wrapper_widget
    
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())