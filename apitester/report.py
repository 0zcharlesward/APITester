from dataclasses import dataclass
from typing import List

@dataclass
class CaseResult:
    name: str
    ok: bool
    status: int | None = None
    error: str | None = None

def summarize(results: List[CaseResult]) -> bool:
    return all(r.ok for r in results)
