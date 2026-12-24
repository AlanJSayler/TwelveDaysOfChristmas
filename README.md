# The Mathematics of the Twelve Days of Christmas

These scripts explore four interpretations of the gift count in the traditional Christmas carol and generalize the pattern to $n$ days of Christmas and $k$ degrees of true love. The cumulative number of gifts is

$$G(n,k)=\binom{n+k-1}{k}.$$

## Requirements

Python 3 and Matplotlib. From the repository root:

```bash
python -m pip install -r requirements.txt
```

## Reproduce the figures

```bash
python scripts/01_christmas_pascal.py
python scripts/03_christmas_tetrahedral.py
```

The first script generates the four-interpretation table, Pascal's triangle, and a CSV of the underlying gift counts in `figures/`. The defaults are twelve days and degrees zero through six. The third script generates the tetrahedral layers diagram in the same directory, also defaulting to twelve days.

To vary the number of days and degrees, for example:

```bash
python scripts/01_christmas_pascal.py --days 20 --max-degree 8 --output-dir figures/n20_k8
```

Use `--format svg` or `--format pdf` for scalable figures. To vary the tetrahedral diagram, use `python scripts/03_christmas_tetrahedral.py --days 15`.

## Generate generalized lyrics

```bash
python scripts/02_christmas_lyrics.py --days 12 --degree 4
```

The script supports any positive number of days and degrees of two or greater. Use `--verse 3` to print only the third day's verse or `--digits` to express gift quantities as numerals. Days beyond twelve use generic gift names.

All counts are computed locally; no external datasets are needed.

## Sources

- John D. Cook, [Twelve Days of Christmas and tetrahedral numbers](https://www.johndcook.com/blog/2009/12/08/tetrahedral-numbers/) (2009), including Nemo's comment (2010) on Pascal's triangle and the zeroth-degree case.
- Dr. Drang, [The tetrahedral days of Christmas](https://leancrew.com/all-this/2024/11/the-tetrahedral-days-of-christmas/) (2024).
- Charles M. Schulz, [Peanuts, January 30, 1961](https://www.gocomics.com/peanuts/1961/01/30).
