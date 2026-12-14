# Python vs Excel Analysis

**Bottom line:** both give the same answers. Excel is quick for a one-off look; pandas is easier to repeat and review.

## Five questions
| Question | Excel | pandas |
|---|---|---|
| Total sales: ₹1,57,08,500 | `SUM` | `sum()` |
| Average order value: ₹42,686 | `AVERAGE` | `mean()` |
| Sales by city: Chennai highest | `SUMIFS` | `groupby` |
| Sales by month: August highest | `SUMIFS` | `groupby` |
| Top 5 customers | helper sheet, `LARGE`, `INDEX`/`MATCH` | `nlargest(5)` |

The 4th and 5th customers are tied, so their order differs between the two.

## Effort and reproducibility
| | Excel | pandas |
|---|---|---|
| Effort | Easy for totals; top 5 needs helper columns | A few lines of code |
| New data | Extend ranges and lists | Replace the CSV and run |
| Reviewing | Check cell by cell | Read one script |
| Sharing with non-coders | Easy | Harder |

## Files
`orders.csv` (simulated data), `analysis.xlsx`, `analysis.py`, `pandas_results.txt`. Run: `python analysis.py`

## Choices
The same CSV feeds both, so the comparison is fair. The workbook uses formulas, not typed results.

## What I would do differently next time
Time both approaches, and use an Excel Table or PivotTable so ranges grow automatically.
