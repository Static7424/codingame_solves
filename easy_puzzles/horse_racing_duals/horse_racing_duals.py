"""Solve the CodinGame puzzle Horse-racing Duals."""


def horse_racing_duals(*, n: int, pis: list[int]) -> int:
    """Find the smallest difference in strength between any two of the n horses."""

    sorted_pis = sorted(pis)
    d = sorted_pis[1] - sorted_pis[0]

    for i in range(n - 1):
        d = min(d, sorted_pis[i + 1] - sorted_pis[i])

    return d


def main() -> int:
    n = int(input())
    pis = [int(input()) for _ in range(n)]
    print(horse_racing_duals(n=n, pis=pis))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
