# Cooling at risk: a temperature-based measure of the reversal risk of carbon dioxide removal

Yajing Yuan, Masoud Rostami, Haidi Yang, Bijan Fallah, Li-Yun Fu

Analysis code and derived results for the article of the same title. The scripts measure the reversal risk of carbon dioxide removal in units of avoided warming, cooling at risk (CoaR) and cooling expected shortfall (CoES), and build least-cost portfolios under a CoES budget.

## Contents

- `analysis/` — analysis code in Python 3.12 and R 4.6.1, numbered in the order the scripts run.
- `out/` — derived results, the summaries and arrays that the figure and table scripts read.
- `requirements.txt` and `R_packages.txt` — the Python and R dependencies.

## Inputs

The pilot-region analysis uses the hazard model, the dependence model and the derived arrays of the companion repository at https://github.com/yuan-yajing/CDR. The raw datasets are public, and each script records where it downloads them from. Two absolute paths appear throughout the scripts, `D:/download/CoaR` and `C:/Users/DELL/Desktop/MSD-data`; replace them with your local copies of this repository and of the companion repository.

## Running

Install the dependencies, set the two paths, and run the numbered scripts in `analysis/` in order. The figures and tables are redrawn from `out/` without rerunning the fits and simulations.
