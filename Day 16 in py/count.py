# Count the number of lines, words and characters in  file.

with open('write.txt', 'r') as file:
    content = file.read()
    lines = content.splitlines()
    num_lines = len(lines)
    num_words = len(content.split())
    num_characthers = len(content)
    print(f"Number of lines : {num_lines}")
    print(f"Number of word : {num_words}")
    print(f"Number of characthers : {num_characthers}")