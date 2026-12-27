from math import isqrt
from time import perf_counter


# ==========================================
# PRIME SIEVE
# ==========================================

def prime_sieve(limit):
    """
    Memory-efficient odd-only Sieve of Eratosthenes.

    Index i represents the odd number 2*i + 1.
    """

    size = (limit + 1) // 2

    primes = bytearray(b"\x01") * size

    # 1 is not prime.
    primes[0] = 0

    for p in range(3, isqrt(limit) + 1, 2):

        if primes[p // 2]:

            start = p * p // 2

            count = (size - 1 - start) // p + 1

            primes[start::p] = b"\x00" * count

    return primes


# ==========================================
# CHECK PRIMALITY
# ==========================================

def is_prime(n, primes):
    """
    Check whether n is prime using the sieve.
    """

    if n == 2:
        return True

    return (
        n >= 3
        and n % 2 == 1
        and n // 2 < len(primes)
        and bool(primes[n // 2])
    )


# ==========================================
# FIND CLOSEST GOLDBACH PAIR
# ==========================================

def closest_pair(n, primes):
    """
    Find the Goldbach pair with the smallest gap.

    n = p + q

    g = q - p

    Returns:
        (p, q, g)

    Returns None if no pair exists.
    """

    if n == 4:
        return 2, 2, 0

    m = n // 2

    # Choose distances that produce odd candidates.
    start = 0 if m % 2 else 1

    for d in range(start, m - 2, 2):

        p = m - d
        q = m + d

        if is_prime(p, primes) and is_prime(q, primes):

            return p, q, 2 * d

    return None


# ==========================================
# FIND ALL GOLDBACH PAIRS
# ==========================================

def all_pairs(n, primes):
    """
    Return every unordered Goldbach pair for n.

    Each pair satisfies:
        p <= q
        p + q = n
    """

    if n == 4:
        return [(2, 2)]

    m = n // 2

    start = 0 if m % 2 else 1

    pairs = []

    for d in range(start, m - 2, 2):

        p = m - d
        q = m + d

        if is_prime(p, primes) and is_prime(q, primes):

            pairs.append((p, q))

    return pairs


# ==========================================
# PRINT PRIME NUMBERS
# ==========================================

def print_primes(limit, primes):

    print("\n========== PRIME NUMBERS ==========")

    print(2)

    count = 1

    for n in range(3, limit + 1, 2):

        if is_prime(n, primes):

            print(n)

            count += 1

    print(f"\nTotal primes found: {count:,}")


# ==========================================
# VERIFY GOLDBACH
# ==========================================

def verify_goldbach(limit, primes, mode=0):
    """
    Modes:

    0 = Summary only
    1 = Print every closest Goldbach pair
    2 = Print Goldbach pairs every million
    """

    start_time = perf_counter()

    missing = []

    max_gap = -1
    max_number = None
    max_pair = None

    zero_gap_count = 0

    even_limit = limit - limit % 2

    print("\n========== GOLDBACH TEST ==========")

    for n in range(4, even_limit + 1, 2):

        result = closest_pair(n, primes)

        if result is None:

            missing.append(n)

            if mode == 1:
                print(f"{n:,}: NO PRIME PAIR FOUND")

            continue

        p, q, gap = result

        # Verify the result.
        assert p + q == n
        assert q - p == gap
        assert is_prime(p, primes)
        assert is_prime(q, primes)

        if gap == 0:
            zero_gap_count += 1

        if gap > max_gap:

            max_gap = gap
            max_number = n
            max_pair = (p, q)

        # Print every closest Goldbach pair.
        if mode == 1:

            print(
                f"{n:,} = {p:,} + {q:,} "
                f"| g = {gap:,}"
            )

        # Print pairs at million milestones.
        elif mode == 2 and n % 1_000_000 == 0:

            print(
                f"{n:,} = {p:,} + {q:,} "
                f"| g = {gap:,}"
            )

        # Progress reporting.
        if mode != 1 and n % 1_000_000 == 0:

            print(
                f"Progress: {n:,} checked",
                flush=True
            )

    elapsed = perf_counter() - start_time

    print("\n========== FINAL RESULTS ==========")

    tested = (even_limit - 4) // 2 + 1

    print(f"Even numbers tested: {tested:,}")

    print(f"Numbers without prime pairs: {len(missing):,}")

    print(f"Equal-prime pairs (g=0): {zero_gap_count:,}")

    print(f"Largest minimum gap: {max_gap:,}")

    print(f"Number with largest gap: {max_number:,}")

    print(f"Corresponding prime pair: {max_pair}")

    print(f"Execution time: {elapsed:.2f} seconds")

    if missing:

        print("\nPOTENTIAL COUNTEREXAMPLES:")

        for n in missing[:20]:
            print(n)

    else:

        print("\nSUCCESS: All tested numbers have Goldbach pairs!")

    print("\nFinite verification is not a universal proof.")


# ==========================================
# MATHEMATICAL STATISTICS AND GRAPHS
# ==========================================

def statistics_and_graphs(limit, primes):
    """
    Generate graphs showing:

    1. Goldbach prime-pair counts.
    2. Smallest Goldbach prime gaps.

    Uses up to 1,000 sampled even numbers.
    """

    try:
        import matplotlib.pyplot as plt

    except ImportError:

        print("\nMatplotlib is required for graphs.")

        print("Install it using:")
        print("pip install matplotlib")

        return

    even_limit = limit - limit % 2

    total = (even_limit - 4) // 2 + 1

    sample_count = min(1000, total)

    indices = sorted(
        set(
            (i * (total - 1)) // max(1, sample_count - 1)
            for i in range(sample_count)
        )
    )

    numbers = [4 + 2 * i for i in indices]

    counts = []
    gaps = []

    start_time = perf_counter()

    print("\n========== MATHEMATICAL STATISTICS ==========")

    print(
        f"Calculating statistics for "
        f"{len(numbers):,} sampled even numbers..."
    )

    for n in numbers:

        pairs = all_pairs(n, primes)

        counts.append(len(pairs))

        if pairs:

            p, q = pairs[0]

            gaps.append(q - p)

        else:

            gaps.append(None)

    valid = [
        (n, g)
        for n, g in zip(numbers, gaps)
        if g is not None
    ]

    print(f"\nNumbers sampled: {len(numbers):,}")

    print(
        f"Samples without prime pairs: "
        f"{sum(c == 0 for c in counts):,}"
    )

    print(
        f"Maximum sampled Goldbach pair count: "
        f"{max(counts):,}"
    )

    if valid:

        max_number, max_gap = max(
            valid,
            key=lambda item: item[1]
        )

        print(
            f"Largest sampled minimum gap: "
            f"{max_gap:,}"
        )

        print(
            f"Occurs at N = {max_number:,}"
        )

    elapsed = perf_counter() - start_time

    print(f"\nAnalysis time: {elapsed:.2f} seconds")

    # ==========================================
    # CREATE GRAPHS
    # ==========================================

    fig, axes = plt.subplots(
        2,
        1,
        figsize=(10, 8),
        layout="constrained"
    )

    # Graph 1: Goldbach pair counts.
    axes[0].scatter(
        numbers,
        counts,
        s=9
    )

    axes[0].set_title(
        "Goldbach Prime-Pair Counts"
    )

    axes[0].set_xlabel(
        "Even Number N"
    )

    axes[0].set_ylabel(
        "Number of Prime Pairs"
    )

    # Graph 2: Minimum Goldbach gaps.
    axes[1].scatter(
        [n for n, g in valid],
        [g for n, g in valid],
        s=9
    )

    axes[1].set_title(
        "Minimum Goldbach Prime Gaps"
    )

    axes[1].set_xlabel(
        "Even Number N"
    )

    axes[1].set_ylabel(
        "Minimum Gap g"
    )

    filename = "goldbach_statistics.png"

    fig.savefig(
        filename,
        dpi=160
    )

    plt.close(fig)

    print(
        f"\nGraphs saved as: {filename}"
    )


# ==========================================
# EXPLAIN MATHEMATICAL THEORY
# ==========================================

def show_theory():

    print("""
============================================================
                  MATHEMATICAL THEORY
============================================================

1. GOLDBACH'S CONJECTURE

Every even integer greater than 2 can be expressed as
the sum of two prime numbers.

Examples:

4  = 2 + 2
8  = 3 + 5
10 = 5 + 5
20 = 7 + 13
30 = 13 + 17

This conjecture remains unproved in general.


2. THE MIDPOINT METHOD

Let N be an even integer.

Calculate:

    m = N / 2

Then construct two numbers:

    p = m - d
    q = m + d

Their sum is:

    p + q = N

This is always true.

The challenge is finding a distance d for which
both p and q are prime.


3. THE PRIME GAP

Once two primes are found:

    g = q - p

Since:

    p = m - d
    q = m + d

we obtain:

    g = 2d

Therefore, minimizing d also minimizes g.


4. THE SIEVE OF ERATOSTHENES

The program first identifies prime numbers.

It removes multiples of smaller primes.

For example:

    9  = 3 * 3
    15 = 3 * 5
    21 = 3 * 7

These numbers are composite.

Numbers that survive the complete sieve are prime.


5. WHY WE SEARCH FROM THE MIDDLE

For an even number N, we start near N/2.

We move outward symmetrically:

    (m-d) + (m+d) = N

The first pair containing two primes has
the smallest possible difference.


6. GOLDBACH PAIR COUNTS

Some even numbers have several prime-pair
representations.

For example:

    20 = 3 + 17
    20 = 7 + 13

Therefore, 20 has two unordered Goldbach pairs.

Our graphs investigate how these counts change.


7. MATHEMATICAL LIMITATION

The program checks a finite number of even integers.

Finding prime pairs for every tested number provides
computational evidence.

It does not prove Goldbach's Conjecture for
every even integer.

============================================================
""")


# ==========================================
# USER INPUT
# ==========================================

def read_limit():

    while True:

        try:

            value = int(
                input("Enter maximum number (>= 4): ")
            )

            if value >= 4:
                return value

        except ValueError:
            pass

        print("Please enter an integer >= 4.")


# ==========================================
# INTERACTIVE MENU
# ==========================================

def main():

    limit = 10_000_000

    print("Building prime sieve...")

    primes = prime_sieve(limit)

    while True:

        print("\n" + "=" * 50)

        print("              GOLDBACH PROGRAM")

        print("=" * 50)

        print(f"\nCurrent maximum number: {limit:,}")

        print("\n1. Verify Goldbach (summary only)")

        print("2. Print all prime numbers")

        print("3. Print every closest Goldbach pair")

        print("4. Print Goldbach pairs every million")

        print("5. Print primes AND Goldbach pairs")

        print("6. Change maximum number")

        print("7. Mathematical statistics and graphs")

        print("8. Explain mathematical theory")

        print("9. Exit")

        option = input("\nChoose an option: ").strip()

        match option:

            case "1":

                verify_goldbach(
                    limit,
                    primes,
                    mode=0
                )

            case "2":

                print_primes(
                    limit,
                    primes
                )

            case "3":

                verify_goldbach(
                    limit,
                    primes,
                    mode=1
                )

            case "4":

                verify_goldbach(
                    limit,
                    primes,
                    mode=2
                )

            case "5":

                print_primes(
                    limit,
                    primes
                )

                verify_goldbach(
                    limit,
                    primes,
                    mode=1
                )

            case "6":

                new_limit = read_limit()

                print("\nRebuilding prime sieve...")

                primes = prime_sieve(new_limit)

                limit = new_limit

                print(
                    f"New maximum number: {limit:,}"
                )

            case "7":

                statistics_and_graphs(
                    limit,
                    primes
                )

            case "8":

                show_theory()

            case "9":

                print("\nExiting Goldbach program...")

                break

            case _:

                print(
                    "\nInvalid option. "
                    "Choose a number from 1 to 9."
                )


# ==========================================
# START PROGRAM
# ==========================================

if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):

        print("\nProgram terminated.")

    finally:

        try:
            input("Press Enter to exit...")

        except (KeyboardInterrupt, EOFError):
            pass