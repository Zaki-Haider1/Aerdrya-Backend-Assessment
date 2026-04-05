# --------------------------------------------------------------------------- #
# Number → words conversion (no external library needed)
# --------------------------------------------------------------------------- #
ONES = [
    "", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
    "seventeen", "eighteen", "nineteen",
]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


def number_to_words(n: int) -> str:
    """Convert a non-negative integer to its English word representation."""
    if n == 0:
        return "zero"
    if n < 0:
        return "negative " + number_to_words(-n)

    parts = []

    if n >= 1_000_000:
        parts.append(number_to_words(n // 1_000_000) + " million")
        n %= 1_000_000

    if n >= 1_000:
        parts.append(number_to_words(n // 1_000) + " thousand")
        n %= 1_000

    if n >= 100:
        parts.append(ONES[n // 100] + " hundred")
        n %= 100

    if n >= 20:
        tail = ("-" + ONES[n % 10]) if n % 10 else ""
        parts.append(TENS[n // 10] + tail)
    elif n > 0:
        parts.append(ONES[n])

    return " ".join(parts)
