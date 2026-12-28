from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class User:
    """不可变用户领域模型（省内存、支持哈希、严格按类身份比较）。"""

    uid: int
    name: str
    role: str = "member"
    bad_value: int = "oops"
