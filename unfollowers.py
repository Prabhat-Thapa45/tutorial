file1 = 'values.txt'
file2 = 'values2.txt'
output_file = 'unique_names.txt'

# 1. Read values.txt and strip whitespace/newlines
with open(file1, 'r', encoding='utf-8') as f1:
    names_1 = set(line.strip() for line in f1 if line.strip())

# 2. Read values2.txt and strip whitespace/newlines
with open(file2, 'r', encoding='utf-8') as f2:
    names_2 = set(line.strip() for line in f2 if line.strip())

# 3. Find names in file1 that are NOT in file2
unique_to_file1 = names_1 - names_2

# 4. Save the results to a new file
with open(output_file, 'w', encoding='utf-8') as outfile:
    for name in sorted(unique_to_file1):  # Optional: sorted alphabetically
        outfile.write(name + '\n')

print(f"Done! Found {len(unique_to_file1)} unique names saved to {output_file}.")
