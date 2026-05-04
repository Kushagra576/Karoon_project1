from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel, QMessageBox, QLineEdit
)
from model import VotingSystem
from data_handler import save_votes, load_votes, load_ids, save_id


class VotingApp(QWidget):
    """Main GUI window."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Voting System")

        self.system = VotingSystem()
        load_votes(self.system)

        self.used_ids = load_ids()

        self.layout = QVBoxLayout()

        self.title_label = QLabel("Vote for a candidate:")
        self.layout.addWidget(self.title_label)

        # ID input
        self.id_label = QLabel("Enter your ID:")
        self.layout.addWidget(self.id_label)

        self.id_input = QLineEdit()
        self.layout.addWidget(self.id_input)

        # Status label
        self.status_label = QLabel("")
        self.layout.addWidget(self.status_label)

        # Candidate buttons
        for name in ["Bob", "Hanna", "Jack"]:
            button = QPushButton(name)
            button.clicked.connect(lambda checked, n=name: self.cast_vote(n))
            self.layout.addWidget(button)

        # Results button
        self.results_button = QPushButton("Show Results")
        self.results_button.clicked.connect(self.show_results)
        self.layout.addWidget(self.results_button)

        self.setLayout(self.layout)

    def cast_vote(self, name: str) -> None:
        """Handle voting with ID validation."""
        try:
            voter_id = self.id_input.text().strip()

            if not voter_id:
                self.status_label.setStyleSheet("color: red;")
                self.status_label.setText("❌ Please enter an ID")
                return

            if voter_id in self.used_ids:
                self.status_label.setStyleSheet("color: red;")
                self.status_label.setText("❌ This ID has already voted")
                return

            self.system.vote(name)

            self.used_ids.add(voter_id)
            save_id(voter_id)

            self.status_label.setStyleSheet("color: green;")
            self.status_label.setText(f"✔ Vote recorded for {name}")

            self.id_input.clear()

        except Exception as e:
            self.status_label.setStyleSheet("color: red;")
            self.status_label.setText(f"Error: {str(e)}")

    def show_results(self) -> None:
        """Display results."""
        try:
            results = self.system.get_results()
            total = sum(results.values())

            message = "\n".join([f"{k}: {v}" for k, v in results.items()])
            message += f"\nTotal: {total}"

            save_votes(self.system)

            QMessageBox.information(self, "Results", message)

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))