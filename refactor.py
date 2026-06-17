import json

# Define your file paths
input_json_file = "/Users/prabhatthapa/Downloads/connections 3/followers_and_following/followers_1.json"
output_txt_file = 'values2.txt'

# 1. Load and parse the JSON file
with open(input_json_file, 'r', encoding='utf-8') as infile:
    data = json.load(infile)

# 2. Extract both 'value' and 'href' fields line by line
extracted_data = []
for entry in data:
    for string_item in entry.get('string_list_data', []):
        # Ensure both keys exist before extracting
        if 'value' in string_item and 'href' in string_item:
            username = string_item['value']
            link = string_item['href']
            extracted_data.append((username, link))

# 3. Save the results into a new text file
with open(output_txt_file, 'w', encoding='utf-8') as outfile:
    for username, link in extracted_data:
        # Separates the name and link with a comma
        outfile.write(f"{username}, {link}\n")

print(f"Successfully saved {len(extracted_data)} profiles to {output_txt_file}.")
