# Hong Kong childbirth policy scenarios

Run `python3 model.py` followed by `python3 figures.py` with Python 3 (standard library). The included monthly series comes from Hong Kong Census and Statistics Department table 115-01012A. See sources.bib.

The 2019–September 2023 baseline gives a historical forecast gap of 5,773 births during August 2024–July 2026. The 2027 bonus scenario adds 174 births under an assumed 25% transfer factor, a 50% bonus increment and a July 2027 start. These are descriptive and conditional estimates. The data do not identify causal effects. Net migration and deaths are held equal across scenarios.

The model writes births.csv and summary.json. figures.py generates SVGs for births and population flows. policy_sankeys.svg is the static two-panel essay figure.
