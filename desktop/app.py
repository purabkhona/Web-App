import sys
import requests
import pandas as pd
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton,
    QLabel, QFileDialog
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


API_URL = "http://127.0.0.1:8000/api/upload-csv/"


class ChartCanvas(FigureCanvas):
    def __init__(self):
        self.fig = Figure(figsize=(5, 4))
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chemical Equipment Parameter Visualizer (Desktop)")
        self.setGeometry(100, 100, 600, 600)

        layout = QVBoxLayout()

        self.label = QLabel("Upload a CSV file")
        layout.addWidget(self.label)

        self.upload_btn = QPushButton("Choose CSV File")
        self.upload_btn.clicked.connect(self.upload_csv)
        layout.addWidget(self.upload_btn)

        self.summary_label = QLabel("")
        layout.addWidget(self.summary_label)

        self.chart = ChartCanvas()
        layout.addWidget(self.chart)

        self.setLayout(layout)

    def upload_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select CSV File", "", "CSV Files (*.csv)"
        )

        if not file_path:
            return

        files = {'file': open(file_path, 'rb')}

        try:
            response = requests.post(API_URL, files=files)
            data = response.json()
            self.show_summary(data)
            self.show_chart(data["type_distribution"])
        except Exception as e:
            self.summary_label.setText("Upload failed")

    def show_summary(self, data):
        text = (
            f"Total Equipment: {data['total_equipment']}\n"
            f"Avg Flowrate: {data['average_flowrate']}\n"
            f"Avg Pressure: {data['average_pressure']}\n"
            f"Avg Temperature: {data['average_temperature']}"
        )
        self.summary_label.setText(text)

    def show_chart(self, distribution):
        self.chart.ax.clear()
        self.chart.ax.bar(distribution.keys(), distribution.values())
        self.chart.ax.set_title("Equipment Type Distribution")
        self.chart.draw()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = App()
    window.show()
    sys.exit(app.exec_())
