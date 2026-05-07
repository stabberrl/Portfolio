import csv
import os
import sys

def clean_csv(input_path):
    # Check if the input file exists
    if not os.path.exists(input_path):
        print(f"Error: File '{input_path}' not found.")
        return
    
    # Determine output path (same folder as input)
    output_dir = os.path.dirname(input_path) or '.'
    output_path = os.path.join(output_dir, 'cleaned_output.csv')
    
    # Counters for summary
    duplicate_count = 0
    empty_cells_filled = 0
    total_data_rows = 0
    
    # Read and process the CSV file
    rows_to_write = []
    seen_rows = set()
    
    with open(input_path, 'r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        
        # Read the header row
        try:
            header = next(reader)
            # Trim whitespace from header fields
            header = [field.strip() for field in header]
        except StopIteration:
            print("Error: CSV file is empty.")
            return
        
        # Process each data row
        for row in reader:
            total_data_rows += 1
            
            # Trim whitespace from all fields in the row
            trimmed_row = [field.strip() if isinstance(field, str) else field for field in row]
            
            # Check for duplicate rows using tuple representation
            row_tuple = tuple(trimmed_row)
            if row_tuple in seen_rows:
                duplicate_count += 1
                continue
            seen_rows.add(row_tuple)
            
            # Fill empty cells with "N/A"
            filled_row = []
            for field in trimmed_row:
                if field == '':
                    filled_row.append('N/A')
                    empty_cells_filled += 1
                else:
                    filled_row.append(field)
            
            rows_to_write.append(filled_row)
    
    # Write the cleaned data to output file
    with open(output_path, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows_to_write)
    
    # Print summary of changes
    print("\n=== CSV Cleaning Summary ===")
    print(f"Input file: {input_path}")
    print(f"Output file: {output_path}")
    print(f"Total data rows read: {total_data_rows}")
    print(f"Duplicate rows removed: {duplicate_count}")
    print(f"Clean rows written: {len(rows_to_write)}")
    print(f"Empty cells filled with 'N/A': {empty_cells_filled}")
    print("============================\n")

if __name__ == "__main__":
    # Get CSV file path from command line argument or user input
    if len(sys.argv) > 1:
        input_path = sys.argv[1]
    else:
        input_path = input("Enter the path to the CSV file: ").strip()
    
    clean_csv(input_path)
