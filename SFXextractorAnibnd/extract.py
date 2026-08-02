import re

# Input and output file names
input_file = "input.txt"
output_file = "output.txt"

# Regex:
# Finds lines containing "FFX"
# Captures the first integer inside the parentheses
pattern = re.compile(r"FFX.*?\(\s*(\d+)\s*,")

# Use a set to keep only unique integers
found_numbers = set()

with open(input_file, "r", encoding="utf-8") as f:
    for line in f:
        match = pattern.search(line)
        if match:
            number = match.group(1)
            found_numbers.add(number)

# Sort numerically before saving (optional)
sorted_numbers = sorted(found_numbers, key=int)

# Save results
with open(output_file, "w", encoding="utf-8") as f:
    for number in sorted_numbers:
        f.write(number + "\n")

print(f"Found {len(sorted_numbers)} unique integers.")
print(f"Saved to {output_file}")