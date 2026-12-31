"""Solve the CodinGame puzzle ASCII Art."""


def ascii_art(*, height: int, provided_alphabet: list[str], text: str, width: int) -> list[str]:
    """Draw text with the provided ASCII art letters, where any other character becomes a question mark."""
    alphabet_length = 27

    alphabet = {}
    letter_mapping = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6, 'H': 7, 'I': 8, 'J': 9, 'K': 10, 'L': 11, 'M': 12,
                      'N': 13, 'O': 14, 'P': 15, 'Q': 16, 'R': 17, 'S': 18, 'T': 19, 'U': 20, 'V': 21, 'W': 22, 'X': 23, 'Y': 24, 'Z': 25, '?': 26}
    to_print = []

    for i in range(height):
        row = provided_alphabet[i]
        for j in range(alphabet_length):
            if (i == 0):
                alphabet[j] = []
            alphabet[j].append(row[j * width:(j * width) + width])

    for index, letter in enumerate(text):
        if (letter.isalpha()):
            digit_map = letter_mapping[letter.upper()]
        else:
            digit_map = letter_mapping['?']
        for sub_index, line in enumerate(alphabet[digit_map]):
            if (index == 0):
                to_print.append('')
            to_print[sub_index] += line

    return to_print


def main() -> int:
    width = int(input())
    height = int(input())
    text = input()
    provided_alphabet = [input() for _ in range(height)]
    for line in ascii_art(height=height, provided_alphabet=provided_alphabet, text=text, width=width):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
