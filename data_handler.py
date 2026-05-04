import csv
from typing import Dict
from model import VotingSystem

FILE_NAME: str = "votes.csv"
IDS_FILE: str = "ids.txt"


def save_votes(system: VotingSystem) -> None:
    """Save votes to CSV."""
    try:
        results: Dict[str, int] = system.get_results()

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Candidate", "Votes"])

            for name, votes in results.items():
                writer.writerow([name, votes])

    except Exception as e:
        print(f"[ERROR] Saving votes failed: {e}")


def load_votes(system: VotingSystem) -> None:
    """Load votes from CSV."""
    try:
        data: Dict[str, int] = {}

        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            header = next(reader, None)

            if header != ["Candidate", "Votes"]:
                raise ValueError("Invalid CSV format")

            for row in reader:
                if len(row) != 2:
                    continue

                name, votes = row

                if votes.isdigit():
                    data[name] = int(votes)

        system.load_results(data)

    except FileNotFoundError:
        print("[INFO] No vote file found. Starting fresh.")

    except Exception as e:
        print(f"[ERROR] Loading votes failed: {e}")


def load_ids() -> set[str]:
    """Load used voter IDs."""
    ids: set[str] = set()

    try:
        with open(IDS_FILE, "r") as file:
            for line in file:
                ids.add(line.strip())

    except FileNotFoundError:
        pass

    return ids


def save_id(voter_id: str) -> None:
    """Save a voter ID."""
    try:
        with open(IDS_FILE, "a") as file:
            file.write(voter_id + "\n")

    except Exception as e:
        print(f"[ERROR] Saving ID failed: {e}")