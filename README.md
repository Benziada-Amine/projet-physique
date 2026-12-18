# PhotonLab

Small Bash and Python project to read two-column spectroscopy data (`.txt`), group measurements into wavelength windows, save basic statistics, and plot a selected interval.

## Files

- `main.sh` - asks for the `.txt` file name and the step value, checks that the file exists, is readable and non-empty, then launches `intensity.py`.
- `intensity.py` - reads the file (skipping lines starting with `#` or `>`), groups points into windows using the step, writes the results and stats (count, min, max, average) to `Processed_data.txt`, and calls the plotting module.
- `search_plot.py` - asks for the wavelength bounds and plots the data with Matplotlib.

## Requirements

- Linux / Bash
- Python 3
- `matplotlib` (`pip install matplotlib`)

## Usage

Run the Bash script :

```bash
bash main.sh
```

It asks for :
1. The `.txt` data file name (Tab autocompletion works).
2. The step value (positive integer). If left empty, it defaults to `10`.

You can also run `intensity.py` directly :

```bash
python3 intensity.py data.txt 10
```

If you omit the step argument, `10` is used by default.

## Input format

Plain text file with two whitespace-separated numeric columns : wavelength (nm) and intensity (counts). Comment lines starting with `#` or `>` are ignored.

## Output

- `Processed_data.txt` containing the data split into wavelength windows with the number of points, minimum, maximum, and average intensity for each window.
- Two Matplotlib figures over the chosen wavelength range :
  - Figure 1 : Scatter plot of intensity vs wavelength.
  - Figure 2 : Color mesh plot of intensity vs wavelength.
