from collections import Counter
from functools import cache
from itertools import combinations, permutations, product


def strict_triples(size, relation):
    return [
        (left, middle, right)
        for left, middle, right in permutations(range(size), 3)
        if (left, middle) in relation and (middle, right) in relation
    ]


def largest_subset(size, forbidden):
    masks = [sum(1 << vertex for vertex in vertices) for vertices in forbidden]
    best = 0
    witnesses = []
    for subset in range(1 << size):
        count = bin(subset).count("1")
        if count < best or any(subset & mask == mask for mask in masks):
            continue
        if count > best:
            best = count
            witnesses = []
        witnesses.append(subset)
    return best, witnesses


def sweep_minimum(size, triples):
    requirements = []
    for subset in range(1 << size):
        if any(
            (subset >> left & 1) and (subset >> right & 1)
            and not (subset >> middle & 1)
            for left, middle, right in triples
        ):
            continue
        requirements.extend(
            (outside, subset) for outside in range(size) if not (subset >> outside & 1)
        )
    covers = set()
    for order in permutations(range(size)):
        suffix = 0
        after = {}
        for vertex in reversed(order):
            after[vertex] = suffix
            suffix |= 1 << vertex
        covers.add(sum(
            1 << index for index, (outside, subset) in enumerate(requirements)
            if subset & after[outside] == subset
        ))
    maximal = [mask for mask in covers if not any(
        other != mask and other & mask == mask for other in covers
    )]
    options = [
        [mask for mask in maximal if mask >> index & 1]
        for index in range(len(requirements))
    ]
    order = sorted(range(len(requirements)), key=lambda index: len(options[index]))

    @cache
    def minimum(remaining):
        if not remaining:
            return 0
        first = next(index for index in order if remaining >> index & 1)
        return 1 + min(minimum(remaining & ~mask) for mask in options[first])

    return minimum((1 << len(requirements)) - 1)


def check_orders(size, relation, tagged_pairs):
    # Compare realizable subsets of tagged requirements with all product chains.
    possible = set()
    for order in permutations(range(size)):
        tags = 0
        for index, y in enumerate(order):
            if all((y, x) in relation for x in order[:index]):
                tags |= 1 << (2 * y)
            if all((x, y) in relation for x in order[:index]):
                tags |= 2 << (2 * y)
        sub = tags
        while sub:
            possible.add(sub)
            sub = (sub - 1) & tags
        possible.add(0)
    comparable = set(tagged_pairs)
    chains = {0}
    for y in range(2 * size):
        previous = sum(1 << x for x in range(y) if (x, y) in comparable)
        chains.update({s | (1 << y) for s in chains if s & previous == s})
    assert possible == chains, (size, relation)



def check_posets():
    tested = Counter()
    for size in range(6):
        pairs = list(combinations(range(size), 2))
        for selected in product((False, True), repeat=len(pairs)):
            relation = {pair for pair, keep in zip(pairs, selected) if keep}
            triples = strict_triples(size, relation)
            if any((left, right) not in relation for left, _, right in triples):
                continue
            widths, maxima = largest_subset(size, relation)
            theta, _ = largest_subset(size, triples)
            tagged_pairs = [
                (2 * left + lo, 2 * right + hi)
                for left, right in relation for lo, hi in ((0, 0), (0, 1), (1, 1))
            ] + [(2 * vertex, 2 * vertex + 1) for vertex in range(size)]
            tagged_width, _ = largest_subset(2 * size, tagged_pairs)
            check_orders(size, relation, tagged_pairs)
            actual = sweep_minimum(size, triples)
            assert actual == theta == tagged_width, (size, relation)
            if size >= 2:
                assert (actual == max(2, widths)) == (widths in (1, size))
                assert (actual == 2 * widths) == any(
                    left & right == 0 for left, right in combinations(maxima, 2)
                )
            tested[size] += 1
    return tested


if __name__ == '__main__':
    poset_counts = check_posets()
    print(f'Chain criterion, sweep identity and endpoints for {sum(poset_counts.values())} naturally labelled posets.')
    print(f'Counts by cardinality 0 through 5: {list(poset_counts.values())}.')

