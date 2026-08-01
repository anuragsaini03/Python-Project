def count(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        content = file.read()
    words = content.split()
    num_words = len(words)

    num_chars = len(content)

    num_lines = len(content.splitlines())
    return num_words, num_chars, num_lines

filename = input("Enter the filename: ")
w, c, l = count(filename)

print(f"\n--- File Statistics for '{filename}' ---")
print(f"Number of words: {w}")
print(f"Number of characters: {c}")
print(f"Number of lines: {l}")