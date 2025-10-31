import os

# Open samp.txt, read contents, split into words and print them
with open('samp.txt', 'r') as samp_file:
    contents = samp_file.read()
    words = contents.split()
    print(words)
    # No need to explicitly close, with-statement handles it

# Check if My_File exists
if not os.path.exists('My_File'):
    # Create and write a brief introduction if it doesn't exist
    with open('My_File', 'w') as my_file:
        my_file.write("This is My_File. It contains a brief introduction.\nWelcome to the file created by this script.")
    # with-statement closes my_file automatically

# samp.txt already closed by with-statement above (no explicit close needed)