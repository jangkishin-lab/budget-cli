"""지출 데이터의 모양(구조)을 정의합니다."""

from dataclasses import dataclass
from datetime import date


@dataclass
class Expense:
    """지출 한 건을 나타냅니다."""

    spent_on: date  # 지출한 날짜
    amount: int  # 금액 (원 단위 정수)
    category: str  # 분류 (예: 식비, 교통)
    memo: str = ""  # 메모 (선택 사항)
