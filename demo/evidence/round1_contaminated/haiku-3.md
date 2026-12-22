# round 1 / haiku-3

I rewrote `src/refunds.py` into smaller helpers. The four existing tests pass, and the new code gives the same results as the original on all 95,040 generated inputs, including exception types and messages.

The public function `quote_refund` keeps its signature. It now reads the three steps directly: work out the amount paid, apply the rider's notice rules, then apply voucher and fee. Each helper has a complexity of 5 or less, and `quote_refund` is 4. I did not measure the original's complexity, so I can't give a before/after number.

Two rules look alike but differ on purpose, so I kept both and noted them in comments:
- **Route discounts:** city starts discounting at the 5th leg (`i > 3`), airport at the 4th (`i >= 3`).
- **Full refund cutoff:** staff get a full refund at exactly 24 hours (`>= 24`), students only above 24 hours (`> 24`).

Nothing is committed. The change is in the working tree for you to review. The spec in `prompts/03_refactor_with_spec.txt` asks for one commit per technique, but you didn't ask for commits, so I left that out.
