"""A reproducible rank-frequency counterexample. Run with Python 3."""
from collections import Counter
from math import log2
from random import Random


def conditional_entropy(pairs):
    joint = Counter(pairs)
    first = Counter(x for x, _ in pairs)
    return -sum(
        count / len(pairs) * log2(count / first[x])
        for (x, _), count in joint.items()
    )


def main():
    rng = Random(20261208)
    bits = rng.choices(range(2), k=20_000)
    # The two codewords have equal composition and opposite order.
    signal = [symbol for bit in bits for symbol in (bit, 1 - bit)]
    shuffled = signal.copy()
    rng.shuffle(shuffled)
    for name, sequence in [('ordered', signal), ('shuffled', shuffled)]:
        pairs = list(zip(sequence[::2], sequence[1::2]))
        decoded = [x for x, _ in pairs]
        accuracy = sum(actual == predicted for actual, predicted in zip(bits, decoded))
        print(
            f'{name}: counts={sorted(Counter(sequence).values(), reverse=True)}, '
            f'H(Y|X)={conditional_entropy(pairs):.6f} bits, '
            f'payload accuracy={accuracy / len(bits):.4%}'
        )


if __name__ == '__main__':
    main()
