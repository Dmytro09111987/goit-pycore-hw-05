import re
from typing import Callable, Generator

def generate_numbers(text: str) -> Generator[float, None, None]:

    pattern = r"(?<![\w.])\d+\.\d+(?![\w]|\.\d)"
    for match in re.finditer(pattern, text):
        yield float(match.group())


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    numbers_generator = func(text)
    return sum(numbers_generator)


if __name__ == "__main__":
    text = "20.12 or 20.2and 12.28 . 333. and 2.9 or 0.2 and 2 or4.4 and 5.5."
    total_income = sum_profit(text, generate_numbers)
    print(f"Загальна сума: {total_income}")

# print