import os
import csv

# Get the current working directory as the input folder
input_folder = os.getcwd()
print(input_folder)
# Specify the output file where you want to save the combined data
output_file = 'combined_data.csv'

# Initialize an empty list to store all rows from all CSV files
combined_rows = []
counter = 0
print(counter)
# Loop through all CSV files in the input folder
for filename in os.listdir(input_folder):
    unique_rows = set()
    if filename.endswith('.csv'):
        file_path = os.path.join(input_folder, filename)
        with open(file_path, 'r', encoding='utf-8') as csv_file:
            csv_reader = csv.reader(csv_file)
            # Skip the header row in each file except the first one
            #if combined_rows:
            #    next(csv_reader)
            for row in csv_reader:
                # Convert row to a tuple for immutability and to be able to add it to a set
                row_tuple = tuple(row)
                # Check if the row is already in the set
                if row_tuple not in unique_rows:
                    counter += 1
                    unique_rows.add(row_tuple)
                    combined_rows.append(row)

# Write the combined data to the output file
with open(output_file, 'w', newline='', encoding='utf-8') as output_csv:
    csv_writer = csv.writer(output_csv)
    for row in combined_rows:
        csv_writer.writerow(row)

print(f'Combined data saved to {output_file}')
