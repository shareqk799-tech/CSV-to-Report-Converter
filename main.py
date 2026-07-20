"""
main.py
-------
CSV to Report Converter — GUI application (PyQt5)

Student : Shareq khan
Reg No  : Mtech-PY26013
Phase   : Phase 2 — Week 2 (Intermediate Python)
Topic   : File Handling + Functions
Task    : GUI that imports any CSV, lets the user pick columns, and
          generates a formatted summary report file.

Run with:
    pip install -r requirements.txt
    python main.py
"""

import os
import sys

from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QFileDialog,
    QMessageBox,
    QSplitter,
)
from PyQt5.QtCore import Qt

from core.csv_handler import load_csv, filter_columns, save_text_file
from core.report_generator import build_summary, format_report


class CsvReportConverter(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CSV to Report Converter — Shareq khan (Mtech-PY26013)")
        self.resize(950, 600)

        # State
        self.headers = []
        self.rows = []
        self.source_filename = ""
        self.last_report_text = ""

        self._build_ui()

    # ------------------------------------------------------------------
    # UI construction
    # ------------------------------------------------------------------
    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)

        # --- Top bar: load button + status label ---
        top_bar = QHBoxLayout()
        self.load_button = QPushButton("Load CSV File")
        self.load_button.clicked.connect(self.handle_load_csv)
        self.status_label = QLabel("No file loaded yet.")

        top_bar.addWidget(self.load_button)
        top_bar.addWidget(self.status_label, stretch=1)
        main_layout.addLayout(top_bar)

        # --- Splitter: left (columns + preview table) | right (report) ---
        splitter = QSplitter(Qt.Horizontal)

        # Left side
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)

        left_layout.addWidget(QLabel("Select columns to include in the report:"))
        self.column_list = QListWidget()
        left_layout.addWidget(self.column_list)

        self.generate_button = QPushButton("Generate Report")
        self.generate_button.clicked.connect(self.handle_generate_report)
        self.generate_button.setEnabled(False)
        left_layout.addWidget(self.generate_button)

        left_layout.addWidget(QLabel("Data preview (first 20 rows):"))
        self.preview_table = QTableWidget()
        left_layout.addWidget(self.preview_table, stretch=1)

        # Right side
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)

        right_layout.addWidget(QLabel("Generated report:"))
        self.report_view = QTextEdit()
        self.report_view.setReadOnly(True)
        self.report_view.setFontFamily("Courier New")
        right_layout.addWidget(self.report_view, stretch=1)

        self.save_button = QPushButton("Save Report As...")
        self.save_button.clicked.connect(self.handle_save_report)
        self.save_button.setEnabled(False)
        right_layout.addWidget(self.save_button)

        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setSizes([500, 450])

        main_layout.addWidget(splitter, stretch=1)

    # ------------------------------------------------------------------
    # Event handlers
    # ------------------------------------------------------------------
    def handle_load_csv(self):
        filepath, _ = QFileDialog.getOpenFileName(
            self, "Select a CSV file", "", "CSV Files (*.csv)"
        )
        if not filepath:
            return

        try:
            self.headers, self.rows = load_csv(filepath)
        except (FileNotFoundError, ValueError) as error:
            QMessageBox.critical(self, "Error loading file", str(error))
            return

        self.source_filename = os.path.basename(filepath)
        self.status_label.setText(
            f"Loaded '{self.source_filename}' — {len(self.rows)} rows, "
            f"{len(self.headers)} columns."
        )

        self._populate_column_list()
        self._populate_preview_table()

        self.generate_button.setEnabled(True)
        self.report_view.clear()
        self.save_button.setEnabled(False)

    def handle_generate_report(self):
        selected_columns = [
            self.column_list.item(i).text()
            for i in range(self.column_list.count())
            if self.column_list.item(i).checkState() == Qt.Checked
        ]

        if not selected_columns:
            QMessageBox.warning(
                self, "No columns selected", "Please check at least one column."
            )
            return

        filtered_rows = filter_columns(self.rows, selected_columns)
        summary = build_summary(filtered_rows, selected_columns)
        report_text = format_report(
            self.source_filename, len(self.rows), selected_columns, summary
        )

        self.last_report_text = report_text
        self.report_view.setPlainText(report_text)
        self.save_button.setEnabled(True)

    def handle_save_report(self):
        if not self.last_report_text:
            return

        default_name = os.path.splitext(self.source_filename)[0] + "_report.txt"
        filepath, _ = QFileDialog.getSaveFileName(
            self, "Save Report", default_name, "Text Files (*.txt)"
        )
        if not filepath:
            return

        try:
            save_text_file(self.last_report_text, filepath)
            QMessageBox.information(self, "Saved", f"Report saved to:\n{filepath}")
        except OSError as error:
            QMessageBox.critical(self, "Error saving file", str(error))

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def _populate_column_list(self):
        self.column_list.clear()
        for header in self.headers:
            item = QListWidgetItem(header)
            item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
            item.setCheckState(Qt.Unchecked)
            self.column_list.addItem(item)

    def _populate_preview_table(self):
        preview_rows = self.rows[:20]
        self.preview_table.setColumnCount(len(self.headers))
        self.preview_table.setHorizontalHeaderLabels(self.headers)
        self.preview_table.setRowCount(len(preview_rows))

        for row_index, row in enumerate(preview_rows):
            for col_index, header in enumerate(self.headers):
                value = str(row.get(header, ""))
                self.preview_table.setItem(row_index, col_index, QTableWidgetItem(value))

        self.preview_table.resizeColumnsToContents()


def main():
    app = QApplication(sys.argv)
    window = CsvReportConverter()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
