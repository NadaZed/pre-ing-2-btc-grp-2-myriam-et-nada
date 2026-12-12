# ZEDDAM NADA ; ZERROUKI Myriam #
# Pré ing 2 BTC grp 2 #

# CY-Antibio-Tech

A Python program to read lab data from a CSV file, filter it, and make 3 CSV files and 3 graphs.


# Project structure #

- main.py : the main python script
- input/ : contains the input file (data.csv)
- output/ : generated CSV files
- images/ : generated graphs


# Requirements #

You need Python 3 and the matplotlib library installed on your computer. 


# How to run #

1. Put your data file in the 'input' folder and name it 'data.csv'.
2. Open a terminal in the project folder.
3. Run the script:
python main.py


# Results #

- output/fecal_data.csv : colon/fecal measures (mouse id, treatment, day, bacteria count)
- output/caecum_data.csv : caecum measures at day 0 (treatment, count)
- output/ileum_data.csv : ileum measures at day 0 (treatment, count)

The output files use `;` as a separator. 
The charts show log10 values of bacteria counts. Red is for Antibiotic, blue is for Placebo.


# Limits #

- The columns must be in the exact same order as the original file.
- Input file must be named `input/data.csv`.
- Folders `output` and `images` must already exist.
- Treatment names must be exactly "Antibiotic" and "Placebo".
- Fecal data must be labeled as "colon".
