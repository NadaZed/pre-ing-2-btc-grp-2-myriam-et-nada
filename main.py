# ZEDDAM NADA ; ZERROUKI Myriam #
# Pré ing 2 BTC grp 2 #
# Projet CY-Antibio-Tech #


# Libraries
import math
import matplotlib.pyplot as plt


############################## CONSTANTS ##############################



# File paths 
INPUT_FILE = "input/data.csv"
FECAL_FILE = "output/fecal_data.csv"
CAECUM_FILE = "output/caecum_data.csv"
ILEUM_FILE = "output/ileum_data.csv"
FECAL_IMAGE = "images/fecal_graph.png"
CAECUM_IMAGE = "images/caecum_graph.png"
ILEUM_IMAGE = "images/ileum_graph.png"

# CSV column indices 
COL_MOUSE_ID = 1
COL_TREATMENT = 2
COL_EXPERIMENTAL_DAY = 5
COL_SAMPLE_SITE = 8
COL_COUNTS = 9

# Group names 
ANTIBIOTIC = "Antibiotic"
PLACEBO = "Placebo"

# Group colors 
ANTIBIOTIC_COLOR = "red"
PLACEBO_COLOR = "blue"

# Day of the caecum and ileum measures
SACRIFICE_DAY = 0

# Title of the y axis
Y_LABEL = "log10(live bacteria/wet g)"



############################## READ INPUT FILE ##############################



def read_csv_file(file_path):
    rows = []
    file_handle = open(file_path, 'r')

    line = file_handle.readline()

    separator = ','
    if ';' in line:
        separator = ';'
        
    while line != '':
        line = file_handle.readline()
        clean_line = line.replace('\n', '')
        
        # Skip empty lines
        if clean_line != '':
            columns = clean_line.split(separator)
            rows.append(columns)

    file_handle.close()
    return rows



############################## FILTER DATA ##############################


# Filter caecum or ileum rows on sacrifice day
def filter_site_data(rows, site):
    result = []
    for row in rows:
        day = int(row[COL_EXPERIMENTAL_DAY])
        if row[COL_SAMPLE_SITE].lower() == site and day == SACRIFICE_DAY:
            treatment = row[COL_TREATMENT]
            counts = float(row[COL_COUNTS].replace(',', '.'))
            result.append([treatment, counts])
    return result


# Filter fecal rows
def filter_fecal_data(rows):
    result = []
    for row in rows:
        if row[COL_SAMPLE_SITE].lower() == "colon":
            mouse_id = row[COL_MOUSE_ID]
            treatment = row[COL_TREATMENT]
            day = int(row[COL_EXPERIMENTAL_DAY])
            counts = float(row[COL_COUNTS].replace(',', '.'))
            result.append([mouse_id, treatment, day, counts])
    return result



############################## WRITE OUTPUT FILES ##############################


# Save site data to CSV
def write_site_file(file_path, site_rows):
    file_handle = open(file_path, 'w')
    file_handle.write("treatment;counts_live_bacteria\n")
    for row in site_rows:
        file_handle.write(f"{row[0]};{row[1]}\n")
    file_handle.close()


# Save fecal data to CSV
def write_fecal_file(file_path, fecal_rows):
    file_handle = open(file_path, 'w')
    file_handle.write("mouse_id;treatment;experimental_day;counts_live_bacteria\n")
    for row in fecal_rows:
        file_handle.write(f"{row[0]};{row[1]};{row[2]};{row[3]}\n")
    file_handle.close()



############################## OTHER FUNCTIONS ##############################


def compute_stats(values):
    smallest = values[0]
    biggest = values[0]
    total = 0
    for value in values:
        if value < smallest:
            smallest = value
        if value > biggest:
            biggest = value
        total = total + value
    mean = total / len(values)
    return (smallest, biggest, mean)

def get_days(fecal_rows):
    days = []
    for row in fecal_rows:
        insert_sorted(days, row[2])
    return days

def insert_sorted(values, new_value):
    if new_value in values:
        return None
    index = 0
    while index < len(values) and values[index] < new_value:
        index = index + 1
    values.insert(index, new_value)



############################## GRAPH 1 : FECAL BACTERIA ##############################


# Create and save fecal graph
def draw_fecal_graph(fecal_rows, image_path):
    days = get_days(fecal_rows)
    figure, axes = plt.subplots()
    
    # Draw both groups
    draw_group_area(axes, fecal_rows, ANTIBIOTIC, days)
    draw_group_area(axes, fecal_rows, PLACEBO, days)
    
    # Format and save plot
    axes.set_title("Fecal live bacteria", fontsize=14)
    axes.set_xlabel("Washout day", fontsize=10)
    axes.set_ylabel(Y_LABEL, fontsize=10)
    axes.set_xticks(get_days(fecal_rows))
    axes.grid(linestyle='--')
    figure.legend(loc='right')
    figure.savefig(image_path)


# Draw min/max area and mean line for one group
def draw_group_area(axes, fecal_rows, treatment, days):
    if treatment == PLACEBO:
        color = PLACEBO_COLOR
    else:
        color = ANTIBIOTIC_COLOR


    # Compute daily stats in log10
    x_days = []
    min_values = []
    max_values = []
    mean_values = []
    for day in days:
        values = []
        for row in fecal_rows:
            if row[1] == treatment and row[2] == day:
                values.append(math.log10(row[3]))
        if len(values) > 0:
            (smallest, biggest, mean) = compute_stats(values)
            x_days.append(day)
            min_values.append(smallest)
            max_values.append(biggest)
            mean_values.append(mean)

    # Fill area between min and max
    axes.fill_between(x_days, min_values, max_values, color=color, alpha=0.2)

    # Plot mean curve
    axes.plot(x_days, mean_values, color=color, linewidth=1, linestyle='--',
          label=treatment) 



############################## GRAPH 2 & 3 : CAECUM & ILEUM ##############################


# Create and save box plot with sample points
def draw_box_graph(site_rows, title, image_path):
    # Values (in log10) of each group
    antibiotic_values = []
    placebo_values = []
    for row in site_rows:
        if row[0] == PLACEBO:
            placebo_values.append(math.log10(row[1]))
        else:
            antibiotic_values.append(math.log10(row[1]))

    figure, axes = plt.subplots()
    
    #Draw and style boxes
    boxes = axes.boxplot([placebo_values, antibiotic_values], 
                         patch_artist=True)
    boxes["boxes"][0].set_facecolor(PLACEBO_COLOR)
    boxes["boxes"][1].set_facecolor(ANTIBIOTIC_COLOR)
    boxes["medians"][0].set_color(PLACEBO_COLOR)
    boxes["medians"][1].set_color(ANTIBIOTIC_COLOR)

    # Set x-positions for points
    x_placebo = []
    for value in placebo_values:
        x_placebo.append(1)
    x_antibiotic = []
    for value in antibiotic_values:
        x_antibiotic.append(2)

    # Plot individual points
    axes.plot(x_antibiotic, antibiotic_values, 'o', color=ANTIBIOTIC_COLOR, 
              label="ABX")
    axes.plot(x_placebo, placebo_values, 'o', color=PLACEBO_COLOR, 
              label=PLACEBO)

    # Format and save plot
    axes.set_title(title, fontsize=16)
    axes.set_xlabel("Treatment", fontsize=14)
    axes.set_ylabel(Y_LABEL, fontsize=14)
    axes.set_xticks([1, 2], [PLACEBO, "ABX"])
    axes.grid(linestyle='--')
    figure.legend(loc='right')
    figure.savefig(image_path)



############################## MAIN PROGRAM ##############################


# Read the input file, write the 3 output files and draw the 3 graphs
def main():
    rows = read_csv_file(INPUT_FILE)

    # 1) Fecal data
    fecal_rows = filter_fecal_data(rows)
    write_fecal_file(FECAL_FILE, fecal_rows)
    draw_fecal_graph(fecal_rows, FECAL_IMAGE)

    # 2) Caecal data
    caecum_rows = filter_site_data(rows, "caecum")
    write_site_file(CAECUM_FILE, caecum_rows)
    draw_box_graph(caecum_rows, "Cecal live bacteria", CAECUM_IMAGE)

    # 3) Ileal data
    ileum_rows = filter_site_data(rows, "ileum")
    write_site_file(ILEUM_FILE, ileum_rows)
    draw_box_graph(ileum_rows, "Ileal live bacteria", ILEUM_IMAGE)
    
    print("Done: generated fecal, caecum, and ileum CSV files and 3 figures. Good luck ^^")

main()