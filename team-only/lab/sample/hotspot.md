# Our hotspot (sample answer)

**Project:** the starter

## Ranking

```text
 score  commits  complexity  file (most complex function)
   207        9          23  src/quote.py (quote)
    20        1          20  src/price_list.py (read_price_list)
     7        7           1  src/prices.py (-)
     2        1           2  src/receipt.py (receipt_line)
     1        1           1  src/__init__.py (-)
```

## Our choice

- **File and function:** `src/quote.py`, `quote`
- **Why this one:** every new kind of discount or fee changes it, and it is the hardest function to read.
- **One file we leave alone, and why:** `src/price_list.py`. It is almost as complex, but it runs once a year and has not changed since March.

## Debt card

| Question | Answer |
|---|---|
| Type of debt | Code debt (repeated branches) and test debt (five tests) |
| Did the team choose it? Was it sensible? | Probably not on purpose. Each commit added one more `if`, and nobody stepped back |
| What does it slow down? | Every price change means checking A4, A3 and three member types by hand |
| Repayment strategy | Pin behaviour, then refactor in small steps. A rewrite would lose the odd rules |
