import sys
import sqlite3
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QTableWidget, QTableWidgetItem, QPushButton, QHeaderView)
from PyQt6.QtCore import Qt


class CoffeeApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Информация о кофе")
        self.setGeometry(100, 100, 800, 400)
        self.conn = sqlite3.connect(":memory:")
        self.create_database()
        self.insert_sample_data()
        self.setup_ui()
        self.load_data()

    def create_database(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE coffee (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                roast_degree TEXT NOT NULL,
                ground_or_beans TEXT NOT NULL,
                taste_description TEXT,
                price REAL NOT NULL,
                package_volume INTEGER NOT NULL
            )
        ''')
        self.conn.commit()

    def insert_sample_data(self):
        sample_data = [
            ("Эфиопский Иргачефф", "Светлая", "Молотый", "Цитрусовые нотки, цветочный аромат", 850.0, 250),
            ("Колумбия Супремо", "Средняя", "В зернах", "Карамель, орехи, шоколад", 950.0, 500),
            ("Бразилия Сантос", "Тёмная", "Молотый", "Шоколад, орехи, низкая кислотность", 780.0, 250),
            ("Кения АА", "Светлая", "В зернах", "Ягодные нотки, вино, цитрус", 1200.0, 300),
            ("Суматра Манделинг", "Тёмная", "Молотый", "Пряности, травы, полное тело", 1100.0, 400)
        ]
        cursor = self.conn.cursor()
        cursor.executemany('''
            INSERT INTO coffee (name, roast_degree, ground_or_beans, taste_description, price, package_volume)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', sample_data)
        self.conn.commit()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "Название сорта", "Степень обжарки",
            "Молотый/В зернах", "Описание вкуса", "Цена (руб)", "Объём упаковки (г)"
        ])
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Stretch) 
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)
        self.refresh_button = QPushButton("Обновить данные")
        self.refresh_button.clicked.connect(self.load_data)
        layout.addWidget(self.table)
        layout.addWidget(self.refresh_button)

    def load_data(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM coffee ORDER BY id")
        rows = cursor.fetchall()
        self.table.setRowCount(0)
        for row_number, row_data in enumerate(rows):
            self.table.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                item = QTableWidgetItem(str(data))
                if column_number in [0, 5, 6]: 
                    item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.table.setItem(row_number, column_number, item)

    def closeEvent(self, event):
        self.conn.close()
        event.accept()


def main():
    app = QApplication(sys.argv)
    window = CoffeeApp()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
