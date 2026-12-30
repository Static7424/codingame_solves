
def main(n: int, pis: list) -> int:
    pis.sort()
    d = pis[1] - pis[0]

    for i, h in enumerate(pis):
        if (i == len(pis) - 1):
            continue
        else:
            d = min(d, pis[i + 1] - h)

    return d

# TO PRINT TO CONSOLE

# pis = []

# n = int(input())
# for i in range(n):
#     pis.append(int(input()))

# result = main(n, pis)
# print(result)
