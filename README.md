# Pharmaceutical R&D strategy

**Should a research team request more budget or more staff?**

With **$14M and eight staff**, Birch, Dune, Elm and Harbor maximize expected net value at **$22.95M**. An extra $1M alone or a ninth staff member alone changes nothing. Combining $16M with nine staff adds Fern and raises modeled net value to $26.55M.

![Should a research team request more budget or more staff? Synthetic demonstration.](figure.png)

**Interactive view** · Download [dashboard.html](dashboard.html) and open it locally. It contains the simulated results and works offline. Regenerating the CSV does not update this snapshot.

## Approach

Enumerate all 256 subsets of eight programs, including the option to hold. Subtract full costs from probability-weighted gross values. Exclude infeasible choices and break score ties by lower cost, fewer staff and project name.

[Executed notebook](walkthrough.ipynb) · [Analysis code](analysis.py) · [Tests](test_analysis.py) · [Input](data.csv) · [Output](results.csv)

## Data and assumptions

Fictional fixed inputs. Each project has cost and gross success value in millions of dollars, whole staff slots and a success probability. Results list program combinations, total cost, staff, expected gross value and net value.

## Reproduce the example

Use Python 3.12 in a virtual environment. Run these commands from the repository root. The script regenerates the example from its source and overwrites the two CSV files and chart.

```bash
python -m pip install -r requirements.txt
python analysis.py
python -m pytest -q test_analysis.py
```

The notebook uses the same functions. Open it with a Jupyter client using that environment. Small numerical differences can occur across platforms.

## Interpretation limits

This is a one-period model with fictional values. It ignores project dependencies, shared risks and timing. The downside slider reduces all gross values uniformly. These results cannot be used to value an actual pipeline.

---

[Jitendra Singh, PhD, MBA](https://github.com/jitendrasinghphd) · AI-assisted portfolio example using synthetic data. No employer, patient or proprietary records.
