from typing import Dict


class Candidate:
    """Represents a candidate in the voting system."""

    def __init__(self, name: str) -> None:
        self._name: str = name
        self._votes: int = 0

    def add_vote(self) -> None:
        """Increment vote count."""
        self._votes += 1

    def get_votes(self) -> int:
        """Return number of votes."""
        return self._votes

    def set_votes(self, votes: int) -> None:
        """Set votes directly."""
        self._votes = votes


class VotingSystem:
    """Handles voting logic."""

    def __init__(self) -> None:
        self._candidates: Dict[str, Candidate] = {
            "Bob": Candidate("Bob"),
            "Hanna": Candidate("Hanna"),
            "Jack": Candidate("Jack"),
        }

    def vote(self, name: str) -> None:
        """Add a vote to a candidate."""
        if name not in self._candidates:
            raise ValueError("Invalid candidate")
        self._candidates[name].add_vote()

    def get_results(self) -> Dict[str, int]:
        """Return all vote results."""
        return {name: c.get_votes() for name, c in self._candidates.items()}

    def load_results(self, data: Dict[str, int]) -> None:
        """Load vote data into system."""
        for name, votes in data.items():
            if name in self._candidates:
                self._candidates[name].set_votes(votes)