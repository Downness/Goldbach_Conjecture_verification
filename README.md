# Goldbach's Conjecture Verification

### Interactive Python Tool for Prime Number Analysis

A Python program for exploring **Goldbach's Conjecture**, verifying prime pairs, analyzing prime gaps, and visualizing mathematical patterns. The default test limit is **10 million**.

## 📖 About the Project

Goldbach's Conjecture states:

> Every even integer greater than 2 can be expressed as the sum of two prime numbers.

Examples:

```text
4  = 2 + 2
6  = 3 + 3
8  = 3 + 5
10 = 5 + 5
12 = 5 + 7
20 = 7 + 13
30 = 13 + 17
```

A universal proof remains unknown. This project investigates the conjecture through reproducible computation.

## ✨ Features

- Verify Goldbach representations for even integers.
- Find the closest prime pair and its minimum gap.
- Generate primes using an optimized odd-only sieve.
- Optionally print all primes or every closest Goldbach pair.
- Display Goldbach representations at million-number milestones.
- Generate statistical graphs and analyze representation counts.
- Read mathematical explanations within the interactive menu.
- Change the testing limit.

## 🧮 Mathematical Approach

For an even integer \(N\), let \(m=N/2\). Search symmetric candidates:

\[
p=m-d,\qquad q=m+d
\]

Their sum always satisfies:

\[
p+q=N
\]

The program searches increasing admissible distances \(d\) until both candidates are prime. The first successful pair has the smallest gap:

\[
g=q-p=2d
\]

### Example: N = 50

```text
25 + 25 = 50  (composite)
23 + 27 = 50  (composite)
21 + 29 = 50  (composite)
19 + 31 = 50  (both prime)
```

Thus \(50=19+31\), with minimum gap \(g=12\).

## ⚙️ Requirements

- Python 3.10 or newer
- Matplotlib (optional, required for graphs)

Install Matplotlib if needed:

```bash
pip install matplotlib
```

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/Downness/Goldbach_Conjecture_verification.git
cd Goldbach_Conjecture_verification
```

Run the program:

```bash
python goldbach.py
```

If your Python file has a different name, substitute its actual filename.

## 🖥️ Interactive Menu

```text
========== GOLDBACH PROGRAM ==========

Current maximum number: 10,000,000

1. Verify Goldbach (summary only)
2. Print all prime numbers
3. Print every closest Goldbach pair
4. Print Goldbach pairs every million
5. Print primes AND Goldbach pairs
6. Change maximum number
7. Mathematical statistics and graphs
8. Explain mathematical theory
9. Exit

Choose an option:
```

| Option | Description |
|---|---|
| 1 | Verify Goldbach representations through the limit |
| 2 | Print every prime number |
| 3 | Print the closest Goldbach pair for every even integer |
| 4 | Display pairs at million-number milestones |
| 5 | Print primes and Goldbach pairs |
| 6 | Change the testing limit |
| 7 | Generate statistics and graphs |
| 8 | Display mathematical explanations |
| 9 | Exit |

## 📊 Mathematical Statistics

### Goldbach Pair Counts

Count unordered prime pairs satisfying \(p+q=N\), with \(p\le q\).

For example, \(20=3+17=7+13\), so 20 has two unordered Goldbach representations.

### Minimum Prime Gaps

\[
g_{\min}(N)=\min_{\substack{p+q=N\\p,q\text{ prime}\\p\le q}}(q-p)
\]

This minimum is defined whenever a Goldbach pair exists.

### Graph Generation

Option 7 generates:

1. Goldbach prime-pair count graph.
2. Minimum Goldbach prime-gap graph.

Graphs are saved as `goldbach_statistics.png` in the working directory.

For reasonable performance, the graph option uses **up to 1,000 sampled even numbers**. The main verification option tests **every even integer** within the selected range.

## 🔬 Research Objectives

1. How does the minimum Goldbach gap change as even numbers increase?
2. How many Goldbach representations does each even number have?
3. Can prime gaps reveal patterns in Goldbach representations?
4. Can composite distributions help explain prime-pair existence?
5. Can mathematical functions provide useful bounds on minimum Goldbach gaps?

One experimental direction is investigating bounds such as:

\[
g_{\min}(N)\le C(\ln N)^k
\]

Such universal bounds remain hypotheses unless proved.

## ⚡ Performance

The odd-only Sieve of Eratosthenes stores primality information only for odd integers. For a limit of 10 million, the sieve uses approximately **5 MB** of storage.

Runtime depends on hardware and selected options. Printing millions of lines can substantially slow the program.

## ⚠️ Important Mathematical Disclaimer

**This program does not prove Goldbach's Conjecture.**

It verifies a finite range computationally. Finding prime pairs for every tested even integer provides supporting evidence, not a proof for all even integers.

## 🔮 Future Development

- Larger test ranges and faster pair counting.
- Prime-gap and composite-factorization statistics.
- More mathematical visualizations.
- Experimental prime-prediction models.
- Export results to CSV.

## 🤝 Contributions

Suggestions, mathematical observations, bug reports, and pull requests are welcome.

## 📜 License

No license has been specified yet. See the repository's license file if one is added.

## ⭐ Project Goal

Explore the mathematical structure of prime numbers and Goldbach representations through reproducible computational experiments.

**Understanding patterns is not the same as proving a conjecture, but careful experiments can identify mathematical questions worth investigating.**
