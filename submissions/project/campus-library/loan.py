from dataclasses import dataclass

@dataclass(frozen=True)
class Loan:
    title: str
    member: str
    days: int
# a frozen dataclass Loan with title: str, member: str, days: int
